from gerador_packages.utills import animar_pontos, selecionar_menu, limpar_terminal
from gerador_packages.gerador import executar_menu_gerar_senha
from gerador_packages.salvar_arquivo import executar_menu_salvar_senhas
from gerador_packages.historico import exibir_historico, executar_menu_limpar_historico
from gerador_packages.settings import MENU_PRINCIPAL, TITULO_PRINCIPAL, historico

def exibir_menu(menu: str, titulo: str) -> None:
    """
    Limpar o terminal, exibe um menu com seu titulo e o historico de senhas geradas.

    Args:
        menu (str): menu que será exibido.
        titulo (str): título do menu em questão.

    Raises:
        TypeError: Se 'menu' ou 'titulo' não forem str.
        ValueError: Se 'menu' ou 'titulo' estiverem vazios.
    """

    #TypeErrors
    if not isinstance(menu, str):
        raise TypeError(f"menu deve ser uma str. Você passou {type(menu).__name__}")
    if not isinstance(titulo, str):
        raise TypeError(f"titulo deve ser uma str. Você passou {type(titulo).__name__}")
    
    #ValueErrors
    if not menu:
        raise ValueError('menu não pode estar vazio')
    if not titulo:
        raise ValueError('titulo não pode estar vazio')
    
    limpar_terminal()
    print(titulo)

    exibir_historico(historico)
    print(menu)

def menu_principal():
    """Exibe o menu principal e gerencia as seleções do usuário."""
    while True:

        exibir_menu(MENU_PRINCIPAL, TITULO_PRINCIPAL)
        selecao = selecionar_menu()
        print() #Quebra de linha

        match selecao:
            case '0':
                executar_menu_salvar_senhas(historico)
            case '1':
                executar_menu_gerar_senha(historico)
            case '2':
                executar_menu_limpar_historico(historico)
            case '3':
                print('Até a próxima')
                break
            case _:
                print('Digite uma opção válida')

        animar_pontos(2)