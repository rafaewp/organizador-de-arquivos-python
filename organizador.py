# Organizador de arquivos
# Sabe aquela pasta de Downloads toda bagunçada? Este programa olha a extensão
# de cada arquivo e guarda ele na pasta certa: Imagens, Documentos, Músicas...
#
# Ele sempre mostra o que VAI fazer e pede confirmação antes de mover algo.

import shutil
from pathlib import Path

# Nome da pasta: extensões que vão para ela (pode mudar do seu jeito!)
CATEGORIAS = {
    'Imagens': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp'],
    'Documentos': ['.pdf', '.doc', '.docx', '.txt', '.md', '.odt'],
    'Planilhas': ['.xls', '.xlsx', '.csv', '.ods'],
    'Apresentacoes': ['.ppt', '.pptx', '.odp'],
    'Musicas': ['.mp3', '.wav', '.ogg', '.flac', '.m4a'],
    'Videos': ['.mp4', '.mkv', '.avi', '.mov', '.webm'],
    'Compactados': ['.zip', '.rar', '.7z', '.tar', '.gz'],
    'Programas': ['.exe', '.msi'],
    'Codigos': ['.py', '.c', '.h', '.java', '.js', '.html', '.css', '.ipynb'],
}

# Downloads que ainda não terminaram e arquivos do sistema: melhor não mexer
IGNORAR_EXTENSOES = ['.crdownload', '.part', '.tmp']
IGNORAR_NOMES = ['desktop.ini', 'thumbs.db']


def descobrir_categoria(arquivo):
    """Devolve o nome da pasta certa para o arquivo."""
    extensao = arquivo.suffix.lower()  # .JPG e .jpg são a mesma coisa
    for categoria, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return categoria
    return 'Outros'


def deve_ignorar(arquivo):
    return (
        not arquivo.is_file()
        or arquivo.name.startswith('.')
        or arquivo.name.lower() in IGNORAR_NOMES
        or arquivo.suffix.lower() in IGNORAR_EXTENSOES
        or arquivo.resolve() == Path(__file__).resolve()  # não move ele mesmo!
    )


def escolher_destino(pasta, nome):
    """Se já existir um arquivo com esse nome, usa foto (1).png, foto (2).png..."""
    destino = pasta / nome
    contador = 1
    while destino.exists():
        original = Path(nome)
        destino = pasta / f'{original.stem} ({contador}){original.suffix}'
        contador += 1
    return destino


def planejar(pasta):
    """Monta uma lista com (arquivo, categoria), sem mover nada ainda."""
    plano = []
    for arquivo in sorted(pasta.iterdir()):
        if not deve_ignorar(arquivo):
            plano.append((arquivo, descobrir_categoria(arquivo)))
    return plano


def organizar(pasta, plano):
    """Agora sim, move os arquivos. Devolve quantos foram movidos."""
    movidos = 0
    for arquivo, categoria in plano:
        pasta_destino = pasta / categoria
        try:
            pasta_destino.mkdir(exist_ok=True)
            destino = escolher_destino(pasta_destino, arquivo.name)
            shutil.move(str(arquivo), str(destino))
            movidos += 1
        except OSError as erro:  # por exemplo, um arquivo aberto em outro programa
            print(f'Não consegui mover {arquivo.name}: {erro}')
    return movidos


def main():
    print('=== ORGANIZADOR DE ARQUIVOS ===\n')

    caminho = input('Qual pasta você quer organizar? --> ').strip().strip('"')
    pasta = Path(caminho).expanduser()

    if caminho == '' or not pasta.is_dir():
        print('Não encontrei essa pasta. Confira o caminho e tente de novo!')
        return

    plano = planejar(pasta)
    if len(plano) == 0:
        print('Nada para organizar por aqui!')
        return

    print('\nOlha o que eu vou fazer:\n')
    for arquivo, categoria in plano:
        print(f'  {arquivo.name}  -->  {categoria}/')

    resposta = input(f'\nMover {len(plano)} arquivo(s)? (s/n) --> ').strip().lower()
    if resposta not in ['s', 'sim']:
        print('Tudo bem, não mexi em nada.')
        return

    movidos = organizar(pasta, plano)
    print(f'\nPronto! {movidos} arquivo(s) organizado(s).')


if __name__ == '__main__':
    main()
