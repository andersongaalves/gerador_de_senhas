from typing import List

def adicionar_ao_historico(historico: list, senha: str) -> None:
    """
    Adiciona uma senha ao histórico formatada com índice.

    Args:
        historico (list): Lista onde a senha será adicionada.
        senha (str): Senha a ser adicionada.

    Raises:
        TypeError: Se 'historico' não for list. Se 'senha' não for str. Se 'qtd' não for int/None.
        ValueError: Se 'senha' estiver vazia.
    """

    #TypeError
    if not isinstance(historico, list):
        raise TypeError(f'historico deve ser list. Você passou {type(historico).__name__}')
    if not isinstance(senha, str):
        raise TypeError(f'senha deve ser str. Você passou {type(senha).__name__}')

    #ValueError
    if not senha:
        raise ValueError('senha não pode estar vazia')

    i = len(historico) + 1

    historico.append(f'{i}. {senha}')

def exibir_historico(historico: List[str]) -> str:
    """
    Args:
        historico (list): Coleção com strings a ser exibidas.

    Returns:
        str | bool: Items da coleção formatados. False se historico estiver vazio

    Raises:
        TypeError: Se 'historico' não for list.

    Example:
        >>> exibir_historico(['@&se4562Ub', '%783T$3@1e'])
        '
        Senhas Geradas
        
        1. @&se4562Ub
        2. %783T$3@1e'
    """

    #Errors
    if not isinstance(historico, list):
        raise TypeError(f'historico deve ser list. Você passou {type(historico).__name__}')
    
    #Exibe o histórico se ele não estiver vazio.
    if historico:
        print(f"Senhas Geradas\n\n{'\n'.join(historico)}\n")

def executar_menu_limpar_historico(historico: List[str]) -> bool:

    if not historico:
        print('Histórico já está vázio')
        return False
    
    print('Você apagou o histórico!')
    historico.clear()
    return True