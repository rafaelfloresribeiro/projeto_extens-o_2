# Gerador de Cartões Anki - Letras

Programa simples que transforma letras de músicas em inglês em cartões Anki com tradução para português.

## Como usar

1. **Coloque o arquivo de letras** na pasta `input/` (formato `.txt`, uma linha por verso)
2. **Execute:** `./run.sh` (primeira vez configura automaticamente)
3. **Carregue o arquivo** clicando em "Abrir arquivo"
4. O programa traduz automaticamente cada linha para português
5. **Edite a prévia** se necessário (formato: `English|Portuguese`)
6. **Clique "Salvar"** e escolha onde guardar
7. **Importe no Anki** usando o separador de campo **pipe (`|`)**

## Requisitos

- Python 3.6+
- Conexão com internet (para tradução via Google Translate)

## Instalação

Nenhuma instalação necessária! Na primeira execução, o script configura automaticamente:

```bash
./run.sh
```

Pronto. Aguarde a mensagem "Ambiente pronto!" e o programa abrirá.

Próximas execuções:
```bash
./run.sh
```

## Estrutura

```
projeto_extens-o_2/
├── run.sh               # Execute para abrir o programa
├── requirements.txt     # Dependências (instaladas automaticamente)
├── src/                 # Código-fonte
│   ├── main.py          # Interface (tkinter)
│   ├── leitor.py        # Lê letras em inglês
│   ├── tradutor.py      # Traduz para português
│   └── exportador.py    # Exporta para Anki
├── input/               # Coloque suas letras aqui
└── output/              # Arquivos gerados (padrão)
```

## Formato de entrada

Arquivo `.txt` com uma linha por verso:

```
She's got a smile that it seems to me
Reminds me of childhood memories
Where everything was as fresh as the bright blue sky
```

## Formato de saída

Arquivo `.txt` com um cartão por linha, separado por `|`:

```
She's got a smile that it seems to me|Ela tem um sorriso que me parece
Reminds me of childhood memories|Me lembra memórias de infância
Where everything was as fresh as the bright blue sky|Onde tudo era tão fresco quanto o céu azul brilhante
```

## Importar no Anki

1. No Anki, vá em **Arquivo > Importar**
2. Selecione o arquivo `.txt` gerado
3. Configure o **Separador de campo** como `|` (pipe)
4. Clique em **Importar**

## Notas

- A tradução é automática via Google Translate (requer internet)
- Você pode editar as traduções na prévia antes de salvar
- Linhas vazias são ignoradas automaticamente
- Caracteres acentuados e CJK (chinês, japonês) são preservados
- Funciona em Windows, macOS e Linux (qualquer distribuição)
