# 🗂️ Organizador de Arquivos em Python

Sabe aquela pasta de Downloads toda bagunçada? Esta automação olha a extensão de cada arquivo e guarda ele na pasta certa. Não precisa instalar nada!

```
=== ORGANIZADOR DE ARQUIVOS ===

Qual pasta você quer organizar? --> C:\Users\voce\Downloads

Olha o que eu vou fazer:

  exercicio.py  -->  Codigos/
  foto_praia.JPG  -->  Imagens/
  misterio.abc  -->  Outros/
  musica.mp3  -->  Musicas/
  notas.xlsx  -->  Planilhas/
  trabalho.pdf  -->  Documentos/

Mover 6 arquivo(s)? (s/n) --> s

Pronto! 6 arquivo(s) organizado(s).
```

## Como rodar

```
python organizador.py
```

Dica: na primeira vez, teste com uma pasta de mentira e alguns arquivos sem importância.

## Cuidados que ele toma

- **Mostra tudo antes** e só move se você confirmar
- **Nunca substitui um arquivo:** se já existir `foto.png`, o novo vira `foto (1).png`
- Não mexe em subpastas, arquivos ocultos (com `.` no começo) nem downloads pela metade

⚠️ Ele ainda não tem botão de desfazer. E não use em pastas de programas ou de projetos, porque eles podem parar de funcionar se os arquivos mudarem de lugar.

## Como mudar as categorias

É só editar o dicionário no começo do `organizador.py`:

```python
CATEGORIAS = {
    'Imagens': ['.jpg', '.png'],
    'Fontes': ['.ttf', '.otf'],  # categoria nova!
}
```

**Conceitos usados:** dicionários, funções, `pathlib` para lidar com caminhos, `shutil` para mover arquivos e `try/except`.

## Desafios para continuar

- [ ] Opção de desfazer a última organização
- [ ] Separar também por mês e ano
- [ ] Rodar sozinho uma vez por semana
