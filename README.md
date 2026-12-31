# Read Pixel

Conta quantos pixels de cada cor existem em uma imagem e ajuda a encontrar textos escondidos nela.

## Como usar (sem instalar nada)

1. Nesta página do GitHub, abra o arquivo `index.html` e clique em **Download raw file** (ícone de seta para baixo).
2. Dê dois cliques no arquivo baixado. Ele abre no seu navegador.
3. Clique em um dos exemplos para testar (cada um esconde uma mensagem), ou em **Escolher imagem** para usar a sua (BMP, PNG, JPG…).

A contagem de cores aparece na hora. Para procurar um texto escondido:

1. Clique em uma cor da lista para ver só os pixels dela, ou em **Realçar diferenças mínimas**.
2. Quando o texto aparecer, clique em **Ler texto da imagem**.

Sua imagem não sai do seu computador. A internet só é usada para baixar o leitor de texto; a contagem e a visualização funcionam sem conexão. Use uma versão atual do Chrome, Edge, Firefox ou Safari.

### Dúvidas comuns

| Problema | O que fazer |
| --- | --- |
| "Nenhum texto encontrado" | Clique em outra cor ou em **Realçar diferenças mínimas** e leia de novo. |
| O texto saiu com erros | O reconhecimento não é perfeito. Imagens nítidas e com letras maiores funcionam melhor. |
| A leitura não começa | Verifique a internet: o leitor é baixado no primeiro uso. |
| Uma foto mostra milhares de cores | É normal em fotos e JPG. O botão **Baixar lista completa (CSV)** traz todas. |

## Versão em Python (opcional)

Faz a contagem e a leitura de texto pelo terminal. Requer Python 3 e, para ler textos, o [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki).

```bash
pip install -r requirements.txt
python main.py imagem.bmp
```

Sem informar a imagem, o programa abre uma janela para escolher o arquivo.

## Sobre o projeto

Nasceu como teste técnico de uma vaga de estágio: ler uma imagem BMP, contar os pixels de cada cor e descobrir a mensagem secreta.

- `index.html`: a interface completa, em HTML, CSS e JavaScript, com [Tesseract.js](https://github.com/naptha/tesseract.js) para o OCR.
- `main.py`: a versão em Python, com Pillow e pytesseract.
