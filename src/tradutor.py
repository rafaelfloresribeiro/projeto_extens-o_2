from googletrans import Translator


def traduzir_linhas(linhas_en):
    translator = Translator()
    pares = []
    
    for linha in linhas_en:
        linha = linha.strip()
        if not linha:
            continue
        
        try:
            resultado = translator.translate(linha, 'pt', 'en')
            traducao = resultado.text
            pares.append((linha, traducao))
        except Exception:
            pares.append((linha, linha))
    
    return pares
