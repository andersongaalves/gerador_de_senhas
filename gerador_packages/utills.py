from typing import Optional
import os
import time

def tratar_input(entrada: str) -> str:
    """
    Trata um input do usuário retirando espaços desnecessários e deixando tudo minúsculo.

    Args:
        entrada (str): Texto enviado pelo usuario.
    
    Returns:
        str: entrada formatada.

    Raises:
        TypeError: Se 'entrada' não for str.
    
    Example:
        >>> tratar_input(' Matheus ')
        'matheus'
    """
    if not isinstance(entrada, str):
        raise TypeError(f'entrada deve ser str. Você passou {type(entrada).__name__}')
    
    return entrada.strip().lower()

def animar_pontos(duracao: float | int | None = 1.5, 
                    pontos: Optional[int] | None = 3
                    ) -> None:
    """
    Exibe uma animação de pontos que simula um carregamento.

    Args:
        duracao (float | int | None, opcional): Duração da animação.
        pontos (int | None, opcional): Quantidade de pontos a serem exibidos.

    Raises:
        TypeError: Se 'duracao' não for float/int ou 'pontos' não for int.
        ZeroDivisionError: Se 'duracao' for 0.

    Example:
        >>> animacao_pontos(1, 5)
        '.....'
    """

    #Errors
    if duracao is not None and not isinstance(duracao, (float, int)):
        raise TypeError(f'duracao deve ser float ou int. Você passou {type(duracao).__name__}')
    if duracao == 0:
        raise ZeroDivisionError('duracao não pode ser zero')
    if pontos is not None and not isinstance(pontos, int):
        raise TypeError(f'pontos deve ser int. Você passou {type(pontos).__name__}')
    
    for _ in range(pontos):
        print('.', end='', flush=True)
        time.sleep(duracao / pontos)

def limpar_terminal():
    """
    Limpa o terminal.
    """

    os.system('cls' if os.name == 'nt' else 'clear')

def selecionar_menu():
    """Pede para o usuário selecionar uma opção do menu."""

    return tratar_input(input('Selecione uma opção: '))
