# Westnorth: pt-BR for the three plural entries of Eastern Invasion (04b Ill Humors) that the
# upstream snapshot has as fuzzy, with the same text in both forms (gettext ignores fuzzy).
# gemini_translations.py does not export plural entries, so they are written here by hand.
# pt_BR plural rule: nplurals=2; plural=(n > 1) -> form 0 is "one", form 1 is "several".
T = {
    "To travel east, collect one more alswdan herb and pay Hahid al-Ali $gold_cost gold. <i>(challenging)</i>": [
        "Para viajar para o leste, colete mais uma erva alswdan e pague a Hahid al-Ali $gold_cost de ouro. <i>(desafiador)</i>",
        "Para viajar para o leste, colete $herbs_needed ervas alswdan e pague a Hahid al-Ali $gold_cost de ouro. <i>(desafiador)</i>",
    ],
    "I’ve found a sprig of alswdan and am now immune to the swamp’s poison! We only need one more (and $gold_cost gold) to travel east.": [
        "Encontrei um broto de alswdan e agora estou imune ao veneno do pântano! Só precisamos de mais um (e $gold_cost de ouro) para viajar para o leste.",
        "Encontrei um broto de alswdan e agora estou imune ao veneno do pântano! Precisaremos de mais $herbs_needed (e $gold_cost de ouro) para viajar para o leste.",
    ],
    "female^I’ve found a sprig of alswdan and am now immune to the swamp’s poison! We only need one more (and $gold_cost gold) to travel east.": [
        "Encontrei um broto de alswdan e agora estou imune ao veneno do pântano! Só precisamos de mais um (e $gold_cost de ouro) para viajar para o leste.",
        "Encontrei um broto de alswdan e agora estou imune ao veneno do pântano! Precisaremos de mais $herbs_needed (e $gold_cost de ouro) para viajar para o leste.",
    ],
}
