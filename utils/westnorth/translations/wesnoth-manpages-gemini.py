# Westnorth: pt-BR for domain "wesnoth-manpages", written by Gemini and validated by
# utils/westnorth/gemini_translations.py import. Entries equal to the msgid are intentional
# (chants, man-page markup).
T = {
'B<--addon-info>':
    'B<--addon-info>',
'Shows a button on the add-ons manager to query the add-ons server for various information.':
    'Exibe um botão no gerenciador de complementos para consultar o servidor de complementos em busca de várias informações.',
'Adds the option to show a clock for testing the drawing timer. Also adds the option for showing the GUI Test Dialog.':
    'Adiciona a opção de exibir um relógio para testar o temporizador de desenho. Também adiciona a opção de exibir a caixa de diálogo de teste da interface gráfica (GUI).',
'Overrides the loaded core with the one whose id is specified.':
    'Substitui o núcleo carregado por aquele cujo id for especificado.',
"Overrides the data directory with the one specified. The data directory is the one that contains subdirectories 'data', 'fonts', 'images' and others.":
    "Substitui o diretório de dados pelo especificado. O diretório de dados é aquele que contém os subdiretórios 'data', 'fonts', 'images' e outros.",
'sets the severity level of the log domains. The wildcard B<*> may be used to match a subset of domains, e.g. gui/* or conf* or * (the latter matches all domains).  Available levels: B<error>,\\ B<warning>,\\ B<info>,\\ B<debug>,\\ B<none>.  By default, the B<warning> level is used for most domains, but B<deprecation> defaults to B<none> unless combined with the B<-d> option.  This option can be specified multiple times.':
    'define o nível de severidade dos domínios de log. O curinga B<*> pode ser usado para corresponder a um subconjunto de domínios, por exemplo, gui/* ou conf* ou * (este último corresponde a todos os domínios).  Níveis disponíveis: B<error>,\\ B<warning>,\\ B<info>,\\ B<debug>,\\ B<none>.  Por padrão, o nível B<warning> é usado para a maioria dos domínios, mas B<deprecation> assume B<none> como padrão, a menos que combinado com a opção B<-d>.  Esta opção pode ser especificada múltiplas vezes.',
'B<--log-strict>I<\\ level>':
    'B<--log-strict>I<\\ level>',
'sets the strict I<level> of the logger. Any messages sent to log domains of this I<level> or more severe will cause the unit test to fail regardless of the victory result. Only relevant when used with B<-u>.':
    'define o I<level> estrito do registrador de log. Quaisquer mensagens enviadas para domínios de log deste I<level> ou mais severas farão o teste unitário falhar independentemente do resultado de vitória. Relevante apenas quando usado com B<-u>.',
'prevents redirecting logged output to a file. The environment variable WESNOTH_NO_LOG_FILE can also be set as an alternative. Log files are created in the logs directory under the userdata folder.':
    'impede o redirecionamento da saída de log para um arquivo. A variável de ambiente WESNOTH_NO_LOG_FILE também pode ser definida como alternativa. Os arquivos de log são criados no diretório logs dentro da pasta userdata.',
'B<--no-log-sanitize>':
    'B<--no-log-sanitize>',
"disables the anonymization that's normally applied when logging, for example replacing usernames with USER.":
    'desativa a anonimização normalmente aplicada ao registrar logs, como por exemplo substituir nomes de usuário por USER.',
'load a I<script> which defines a Wesnoth plugin. Lua file should return a function which will be run as a coroutine and periodically woken up with updates.':
    'carrega um I<script> que define um plugin do Wesnoth. O arquivo Lua deve retornar uma função que será executada como corrotina e despertada periodicamente com atualizações.',
'B<--preprocess-string>I<\\ source-string>':
    'B<--preprocess-string>I<\\ source-string>',
'preprocesses a given string and writes the output to stdout.':
    'pré-processa uma string fornecida e escreve a saída na saída padrão (stdout).',
'comma separated list of defines to be used by the B<--preprocess> or B<--preprocess-string> command. If B<SKIP_CORE> is in the define list the "data/core" directory won\'t be preprocessed.':
    'lista separada por vírgulas de definições a serem usadas pelo comando B<--preprocess> ou B<--preprocess-string>. Se B<SKIP_CORE> estiver na lista de definições, o diretório "data/core" não será pré-processado.',
'used only by the B<--preprocess> or B<--preprocess-string> command. Specifies a file that contains B<[preproc_define]>s to be included before preprocessing.':
    'usado apenas pelo comando B<--preprocess> ou B<--preprocess-string>. Especifica um arquivo que contém B<[preproc_define]>s a serem incluídos antes do pré-processamento.',
"used only by the B<--preprocess> command (But not by the B<--preprocess-string> command). Will output all preprocessed macros in the target file. If the file is not specified the output will be file '_MACROS_.cfg' in the target directory of preprocess's command. The output file can be passed to B<--preprocess-input-macros>.  This switch should be typed before the B<--preprocess> command.":
    "usado apenas pelo comando B<--preprocess> (mas não pelo comando B<--preprocess-string>). Grava todas as macros pré-processadas no arquivo de destino. Se o arquivo não for especificado, a saída será o arquivo '_MACROS_.cfg' no diretório de destino do comando preprocess. O arquivo de saída pode ser passado para B<--preprocess-input-macros>.  Esta opção deve ser digitada antes do comando B<--preprocess>.",
'B<-S,\\ --use-schema>I<\\ path>':
    'B<-S,\\ --use-schema>I<\\ path>',
'sets the WML schema for use with B<-V,\\ --validate>.':
    'define o esquema WML para uso com B<-V,\\ --validate>.',
'B<--validate-schema>I<\\ path>':
    'B<--validate-schema>I<\\ path>',
'Names/nicks that are not accepted by the server. B<*> and B<?> from wildcard patterns are supported. See B<glob>(7)  for more details.  Default values (used if nothing is specified) are: B<*admin*,*admln*,*moderator*,*server*,ai,ai?,computer,human,network,player>.':
    'Nomes/apelidos que não são aceitos pelo servidor. B<*> e B<?> de padrões curinga são suportados. Consulte B<glob>(7)  para mais detalhes.  Os valores padrão (usados se nada for especificado) são: B<*admin*,*admln*,*moderator*,*server*,ai,ai?,computer,human,network,player>.',
'B<db_game_content_info_table>':
    'B<db_game_content_info_table>',
'The name of the table in which wesnothd will save its own data about game content (scenario/era/modifications) used in a game.':
    'O nome da tabela na qual o wesnothd salvará seus próprios dados sobre o conteúdo do jogo (cenário/era/modificações) usado em uma partida.',
'B<db_tournament_query>':
    'B<db_tournament_query>',
'The SQL query to find tournaments to announce on login. Should return tournament B<title>, B<status> and B<url>.':
    'A consulta SQL para encontrar torneios a serem anunciados no login. Deve retornar B<title>, B<status> e B<url> do torneio.',
'B<forum_admin_group>':
    'B<forum_admin_group>',
'The ID of one of the forum groups to be considered as having admin authority on the add-ons server.':
    'O ID de um dos grupos do fórum a ser considerado como tendo autoridade de administrador no servidor de complementos.',
'B<site_admin_group>':
    'B<site_admin_group>',
'B<-D,\\ --diff>I<\\ left-file>B<\\ >I<right-file>':
    'B<-D,\\ --diff>I<\\ left-file>B<\\ >I<right-file>',
'B<-P,\\ --patch>I<\\ base-file>B<\\ >I<patch-file>':
    'B<-P,\\ --patch>I<\\ base-file>B<\\ >I<patch-file>',
'Copyright \\(co 2003-2025 David White E<lt>davidnwhite@verizon.netE<gt>':
    'Copyright \\(co 2003-2025 David White E<lt>davidnwhite@verizon.netE<gt>',
'B<wesnothd> [\\|B<-dvw>\\|] [\\|B<-c> I<path>\\|] [\\|B<-p> I<port>\\|]':
    'B<wesnothd> [\\|B<-dvw>\\|] [\\|B<-c> I<path>\\|] [\\|B<-p> I<port>\\|]',
}
