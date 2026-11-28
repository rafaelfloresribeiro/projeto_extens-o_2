def ler_arquivo(caminho):
    linhas = []
    
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            conteudo = f.readlines()
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")
    except Exception as e:
        raise Exception(f"Erro ao ler arquivo: {e}")
    
    for linha in conteudo:
        linha = linha.rstrip('\n\r')
        if linha.strip():
            linhas.append(linha.strip())
    
    return linhas
