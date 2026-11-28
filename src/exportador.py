def exportar_arquivo(caminho, pares):
    if not pares:
        return {'sucesso': False, 'erro': 'Nenhum par para exportar'}
    
    try:
        with open(caminho, 'w', encoding='utf-8') as f:
            for frente, verso in pares:
                linha = f"{frente}|{verso}\n"
                f.write(linha)
        
        return {'sucesso': True, 'quantidade': len(pares)}
    
    except Exception as e:
        return {'sucesso': False, 'erro': str(e)}
