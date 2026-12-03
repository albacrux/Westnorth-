#!/usr/bin/env python3
# Westnorth: stress test of simultaneous units on screen (docs/westnorth/teste-estresse.md).
#
# Starts the game in a virtual 1600x720 screen (Xvfb, the Galaxy A06 in landscape) on the
# scenario westnorth_stress_same or westnorth_stress_mixed (data/test/scenarios/manual_tests),
# which fills the view with 10..300 units and runs four phases at each step (idle, repaint,
# scroll, anim). The engine, started with WESTNORTH_PERFLOG=1, writes one "WNPERF" line per
# second (frames drawn, render time, visible units, memory, CPU); this script pairs those lines
# with the scenario's "WNSTEP" markers and prints a table per phase.
#
# Usage: utils/westnorth/stress_test.py [-b ./wesnoth] [--scenario same|mixed]
#            [--zoom phone|desktop] [--old-art] [--out DIR] [--timeout SECONDS]
#   --zoom phone    WESTNORTH_ANDROID=1: Android GUI and the phone's first-run zoom (108, 1.5x)
#   --zoom desktop  the desktop default (zoom 72), about twice as many hexes on screen
#   --old-art       WESTNORTH_NO_REDIRECTS=1: the upstream sprites instead of the HD ones
# The virtual screen is software-rendered on the machine's CPU: compare the runs with each other
# (units x frame time), not with a phone's absolute numbers.
import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

PERF = re.compile(r"WNPERF t=([\d.]+) frames=(\d+) render_ms=([\d.]+)/([\d.]+)/([\d.]+) gap_ms=([\d.]+)/([\d.]+) "
                  r"units=(\d+) visible=(\d+) zoom=(\d+) rss_mb=(\d+) cpu_pct=(\d+)")
STEP = re.compile(r"WNSTEP (begin|end|placed) (?:phase=(\w+) )?n=(\d+)(?: ms=(\d+))?")


def start_xvfb(display):
    proc = subprocess.Popen(["Xvfb", display, "-screen", "0", "1600x720x24", "-nolisten", "tcp", "+extension", "GLX", "+render"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)
    return proc


def read_status(pid, key):
    try:
        with open(f"/proc/{pid}/status") as f:
            for line in f:
                if line.startswith(key):
                    return int(line.split()[1]) // 1024
    except OSError:
        pass
    return 0


def cpu_ticks(pid):
    """Process CPU time (user+system) in seconds, from /proc/<pid>/stat."""
    try:
        with open(f"/proc/{pid}/stat") as f:
            fields = f.read().rsplit(")", 1)[1].split()
        return (int(fields[11]) + int(fields[12])) / os.sysconf("SC_CLK_TCK")
    except (OSError, IndexError):
        return 0.0


def run(args):
    out = os.path.abspath(args.out)
    os.makedirs(out, exist_ok=True)
    display = f":{args.display}"
    userdata = tempfile.mkdtemp(prefix="wn-stress-")
    runtime = tempfile.mkdtemp(prefix="wn-xdg-")
    os.chmod(runtime, 0o700)
    os.makedirs(os.path.join(userdata, "logs"), exist_ok=True)
    with open(os.path.join(userdata, "preferences"), "w") as f:
        f.write('locale="en_US"\nfullscreen=no\nmaximized=no\nxresolution=1600\nyresolution=720\n'
                'sound=no\nmusic=no\nturbo=no\nshow_tip_of_day=no\ngui2_theme="modern"\ntheme="Westnorth"\n')
    env = dict(os.environ, DISPLAY=display, XDG_RUNTIME_DIR=runtime, WESTNORTH_PERFLOG="1",
               SDL_VIDEODRIVER="x11")
    env.pop("WESTNORTH_ANDROID", None)
    if args.zoom == "phone":
        env["WESTNORTH_ANDROID"] = "1"
    if args.old_art:
        env["WESTNORTH_NO_REDIRECTS"] = "1"
    scenario = f"westnorth_stress_idle_{args.idle_id}" if args.idle is not None else f"westnorth_stress_{args.scenario}"
    xvfb = start_xvfb(display)
    log_path = os.path.join(out, "game.log")
    peak_rss = 0
    try:
        with open(log_path, "w") as log:
            game = subprocess.Popen(["stdbuf", "-oL", "-eL", args.binary, "--nobanner", "--no-log-to-file",
                                     "--userdata-dir", userdata, "-r", "1600x720", "--windowed", "--nosound",
                                     "--nomusic", "-t", scenario],
                                    env=env, stdout=log, stderr=subprocess.STDOUT)
            t0 = time.time()
            done = False
            marker = "WNSTRESS ready" if args.idle is not None else "WNSTRESS done"
            while time.time() - t0 < args.timeout and game.poll() is None:
                time.sleep(2)
                peak_rss = max(peak_rss, read_status(game.pid, "VmRSS"))
                with open(log_path) as f:
                    if marker in f.read():
                        done = True
                        break
            if done and args.idle is not None:
                # the scenario's objectives popup is modal and makes the engine redraw every frame:
                # close it (Return) like a player would, then let the image loading settle
                for _ in range(3):
                    subprocess.run(["xdotool", "key", "Return"], env=env, stdout=subprocess.DEVNULL,
                                   stderr=subprocess.DEVNULL)
                    time.sleep(1)
                time.sleep(3)
                cpu0, w0 = cpu_ticks(game.pid), time.time()
                time.sleep(20)
                cpu1, w1 = cpu_ticks(game.pid), time.time()
                with open(os.path.join(out, "idle.json"), "w") as f:
                    json.dump(dict(cpu_pct=100.0 * (cpu1 - cpu0) / (w1 - w0), rss_mb=read_status(game.pid, "VmRSS"),
                                   seconds=w1 - w0), f)
            hwm = read_status(game.pid, "VmHWM")
            game.send_signal(signal.SIGTERM)
            try:
                game.wait(10)
            except subprocess.TimeoutExpired:
                game.kill()
    finally:
        xvfb.terminate()
        shutil.rmtree(userdata, ignore_errors=True)
        shutil.rmtree(runtime, ignore_errors=True)
    if not done:
        print("WARNING: the scenario did not finish (timeout or crash); the table is partial", file=sys.stderr)
    return log_path, hwm, done


def summarize(log_path):
    """Pair WNPERF lines with the phase active when they were written."""
    phase, n = None, 0
    prev_t = {}
    rows = {}   # (n, phase) -> list of dicts
    placed = {}
    for line in open(log_path, errors="replace"):
        m = STEP.search(line)
        if m:
            kind, ph, num, ms = m.group(1), m.group(2), int(m.group(3)), m.group(4)
            if kind == "begin":
                phase, n = ph, num
            elif kind == "end":
                phase = None
            else:
                placed[num] = int(ms)
            continue
        m = PERF.search(line)
        if m and phase:
            t = float(m.group(1))
            window = t - prev_t.get("t", t - 1.0)
            prev_t["t"] = t
            rows.setdefault((n, phase), []).append(dict(
                window=max(window, 0.2), frames=int(m.group(2)), avg=float(m.group(3)), p95=float(m.group(4)),
                max=float(m.group(5)), gap_avg=float(m.group(6)), gap_max=float(m.group(7)), units=int(m.group(8)),
                visible=int(m.group(9)), zoom=int(m.group(10)), rss=int(m.group(11)), cpu=int(m.group(12))))
        elif m:
            prev_t["t"] = float(m.group(1))
    return rows, placed


def table(rows, placed):
    lines = ["| Unidades (total/visíveis) | Fase | Quadros/s | Render médio (ms) | Render p95 (ms) | Render máx (ms) "
             "| Intervalo máx (ms) | CPU % | RAM (MB) |", "|---|---|---|---|---|---|---|---|---|"]
    summary = []
    for (n, phase) in sorted(rows, key=lambda k: (k[0], ["idle", "repaint", "scroll", "anim"].index(k[1]))):
        r = rows[(n, phase)]
        w = sum(x["window"] for x in r)
        fr = sum(x["frames"] for x in r)
        avg = sum(x["avg"] * x["frames"] for x in r) / max(fr, 1)
        item = dict(n=n, phase=phase, units=r[-1]["units"], visible=max(x["visible"] for x in r), zoom=r[-1]["zoom"],
                    fps=fr / w, avg=avg, p95=max(x["p95"] for x in r), max=max(x["max"] for x in r),
                    gap_max=max(x["gap_max"] for x in r), cpu=sum(x["cpu"] for x in r) / len(r),
                    rss=max(x["rss"] for x in r), placed_ms=placed.get(n))
        summary.append(item)
        lines.append(f"| {item['units']}/{item['visible']} | {phase} | {item['fps']:.1f} | {avg:.1f} | {item['p95']:.1f} "
                     f"| {item['max']:.1f} | {item['gap_max']:.0f} | {item['cpu']:.0f} | {item['rss']} |")
    return "\n".join(lines), summary


def idle_report(log_path):
    """Real idle: the frames the engine still draws and the CPU it burns while nothing happens."""
    frames, windows, units, vis, avg, p95 = 0, 0, 0, 0, [], []
    after = False
    for line in open(log_path, errors="replace"):
        if "WNSTRESS ready" in line:
            after = True
            continue
        m = PERF.search(line)
        if m and after:
            windows += 1
            if windows <= 5:    # the first seconds still load images
                continue
            frames += int(m.group(2))
            avg.append(float(m.group(3)))
            p95.append(float(m.group(4)))
            units, vis = int(m.group(8)), int(m.group(9))
    n = max(windows - 5, 0)
    idle = json.load(open(os.path.join(os.path.dirname(os.path.abspath(log_path)), "idle.json")))
    return dict(frames_per_s=(frames / n) if n else 0.0, render_ms_avg=(sum(avg) / n) if n else 0.0,
                render_ms_p95=max(p95) if p95 else 0.0, cpu_pct=round(idle["cpu_pct"], 1), rss_mb=idle["rss_mb"],
                units=units, visible=vis)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-b", "--binary", default="./wesnoth")
    ap.add_argument("--scenario", choices=["same", "mixed"], default="mixed")
    ap.add_argument("--zoom", choices=["phone", "desktop"], default="phone")
    ap.add_argument("--old-art", action="store_true")
    ap.add_argument("--out", default="stress-out")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--display", type=int, default=91)
    ap.add_argument("--idle", type=int, metavar="N",
                    help="instead of the sweep: N units placed, then the game waits for input for 20 s while "
                         "CPU, frames and memory are sampled (real idle, no script loop)")
    ap.add_argument("--summarize-only", metavar="GAME_LOG", help="only print the table of an existing log")
    args = ap.parse_args()
    args.idle_id = args.idle if args.idle is None or args.scenario == "mixed" else f"same_{args.idle}"
    if args.summarize_only:
        log_path, hwm, done = args.summarize_only, 0, True
    else:
        log_path, hwm, done = run(args)
    if args.idle is not None:
        r = idle_report(log_path)
        print(json.dumps(r))
        with open(os.path.join(os.path.dirname(os.path.abspath(log_path)), "summary.json"), "w") as f:
            json.dump(dict(args=vars(args), finished=done, idle=r), f, indent=1)
        return 0 if done else 1
    rows, placed = summarize(log_path)
    text, summary = table(rows, placed)
    print(text)
    print(f"\nmemória de pico (VmHWM): {hwm} MB; tempo para colocar as unidades (ms, por passo): {placed}")
    with open(os.path.join(os.path.dirname(os.path.abspath(log_path)), "summary.json"), "w") as f:
        json.dump(dict(args=vars(args), finished=done, peak_rss_mb=hwm, placed_ms=placed, rows=summary), f, indent=1)
    return 0 if done else 1


if __name__ == "__main__":
    sys.exit(main())
