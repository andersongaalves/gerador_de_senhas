import random

def mensagem_de_erro(nome_msg: str) -> None:
    """
    Retorna uma mensagem de erro de acordo com o argumento passado.

    Args:
        nome_msg (str): Nome da mensagem a ser exibida.
    
    Raises:
        TypeError: Se 'nome_msg' não for str.
        ValueError: Se 'nome_msg' estiver vazia.

    Example:
        >>> exibir_mensagem_de_erro('não positivo')
        Digite apenas números positivos
        '...'
    """

    if not isinstance(nome_msg, str):
        raise TypeError(f'nome_msg deve ser str. Você passou {type(nome_msg).__name__}')
    if not nome_msg:
        raise ValueError(f'nome_msg não pode estar vazio')

    mensagens = {
        'não inteiro': 'Digite apenas números inteiros', 
        'não número': 'Digite apenas números',
        'negativo': 'Digite apenas números positivos',
        'apenas dois dígitos': 'Só é permitido números de até 2 digitos',
        'senha curta': 'Senha muito curta',
        'senha grande': 'Só geramos senhas de até 40 caracteres',
        'valores absurdos': random.choice(['Senha muito grande, não acha?', 'Tá zuando?', 'Hahaha, muito engraçado'])
                }

    return mensagens[nome_msg]

def validar_inteiro_positivo(entrada: str) -> int | None:
    """
    Verifica se a entrada é um número inteiro positivo.

    Args:
        entrada (str): Entrada do usuário.

    Returns:
        int | None: Retorna o valor convertido ou None se houver erro.
    """
    if entrada.startswith('-'):
        print(mensagem_de_erro('negativo'))
        return None
    if '.' in entrada or ',' in entrada:
        print(mensagem_de_erro('não inteiro'))
        return None
    if not entrada.isdigit():
        print(mensagem_de_erro('não número'))
        return None
        
    return int(entrada)

def validar_tamanho_senha(qtd: int) -> int | None:
    """
    Valida o tamanho da senha.

    Args:
        qtd (int): Quantidade de caracteres da senha.

    Returns:
        int | None: Retorna a quantidade válida ou None se houver erro.

    """
    if qtd is False or qtd is None:
        return None
    if qtd < 4:
        print(mensagem_de_erro('senha curta'))
        return None
    if 40 < qtd < 100:
        print(mensagem_de_erro('senha grande'))
        return None
    if qtd > 100:
        print(mensagem_de_erro('valores absurdos'))
        return None
    
    return qtd