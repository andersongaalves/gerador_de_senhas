import random, string

from typing import List

from gerador_packages.validacoes import validar_inteiro_positivo, validar_tamanho_senha
from gerador_packages.historico import adicionar_ao_historico
from gerador_packages.utills import tratar_input


CARACTERES_ESPECIAIS = '!#$%&@'

def gerar_senha(qtd: int | None = 12, ) -> str:
    """
    Gera uma senha aleatória com letras, números e caracteres especiais.

    Args:
        qtd (int | None): Quantidade de caracteres (padrão 12). **Deve ser previamente validada.**

    Returns:
        str: Senha gerada.

    Raises:
        TypeError: Se 'qtd' não for int/None.
    
    Example:
        >>> gerar_senha(16):
        '&IZ4%4!&$4n8!%fy'
        
    """

    #TypeError
    if qtd is not None and not isinstance(qtd, int):
        raise TypeError(f'qtd deve ser int. Você passou {type(qtd).__name__}')
    
    senha = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(CARACTERES_ESPECIAIS)
        ]

    todos = string.ascii_letters + string.digits + CARACTERES_ESPECIAIS 
    senha += [random.choice(todos) for _ in range(qtd - 4)]
    
    random.shuffle(senha)

    return ''.join(senha)

def executar_menu_gerar_senha(historico: List[str]) -> bool | None:
    """
    Logica do menu de geração de senhas.
    
    Args:
        historico (list): Histórico de senhas geradas.
    
    Returns:
        bool | None: Retorna None se houver erro na validação.
    
    Raises:
        TypeError: Se 'historico' não for list.
    """

    #TypeError
    if not isinstance(historico, list):
        raise TypeError(f'historico deve ser list. Você passou {type(historico).__name__}')

    entrd_qtd = tratar_input(input('Tamanho da senha (Opcional): '))

    if entrd_qtd:
        int_qtd = validar_tamanho_senha(validar_inteiro_positivo(entrd_qtd))

        if not int_qtd:
            return None

        senha = gerar_senha(int_qtd)
    else:
        senha = gerar_senha()

    adicionar_ao_historico(historico, senha)
    print(senha)