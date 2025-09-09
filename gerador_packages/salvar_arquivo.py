from typing import List
from gerador_packages.utills import tratar_input

def salvar_senhas_em_arquivo(historico: List[str], nome: str) -> None:
    """
    Salva o histórico de senhas em um arquivo.
    """
    if not nome:
        nome = 'Senhas Geradas'
    else:
        nome = nome.title()
    try:
        with open(f'{nome}.txt', 'x', encoding='utf-8') as arquivo_historico:
            arquivo_historico.write('SENHAS GERADAS'.center(80, '=') + '\n\n')

            for linha in historico:
                arquivo_historico.write(linha + '\n')

    except FileExistsError:
        with open(f'{nome}.txt', 'w', encoding='utf-8') as arquivo_historico:
            arquivo_historico.write('SENHAS GERADAS'.center(80, '=') + '\n\n')
            for linha in historico:
                arquivo_historico.write(linha + '\n')

def executar_menu_salvar_senhas(historico: list) -> bool:
    """Lógica do menu de salvar senhas em arquivo."""
    #Se histórico estiver vazio.
    if not historico:
        print('Não há histórico pra salvar.')
        return None

    entrd_nome = tratar_input(input('Nomeie o arquivo (max. 30 caracteres): '))

    #Se a quantidade de caracteres máximos em entrd_nome for excedidos.
    if len(entrd_nome) > 30:
        print('Nome excede a quantidade máxima de caracteres.')
        return None

    salvar_senhas_em_arquivo(historico, entrd_nome)
    print('Você salvou o histórico de senhas.')
    return True