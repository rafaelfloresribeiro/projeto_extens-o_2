import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import os
from leitor import ler_arquivo
from tradutor import traduzir_linhas
from exportador import exportar_arquivo


class AnkiGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gerador de Cartões Anki - Letras")
        self.root.geometry("700x600")
        
        self.pares = []
        self.arquivo_atual = None
        
        frame_botoes = tk.Frame(root)
        frame_botoes.pack(pady=10, padx=10, fill=tk.X)
        
        self.btn_abrir = tk.Button(frame_botoes, text="Abrir arquivo", command=self.abrir_arquivo)
        self.btn_abrir.pack(side=tk.LEFT, padx=5)
        
        self.btn_salvar = tk.Button(frame_botoes, text="Salvar", command=self.salvar_arquivo, state=tk.DISABLED)
        self.btn_salvar.pack(side=tk.LEFT, padx=5)
        
        self.label_arquivo = tk.Label(frame_botoes, text="Nenhum arquivo aberto", fg="gray")
        self.label_arquivo.pack(side=tk.LEFT, padx=10)
        
        frame_info = tk.Frame(root)
        frame_info.pack(pady=5, padx=10, fill=tk.X)
        
        self.label_info = tk.Label(frame_info, text="", fg="blue")
        self.label_info.pack(side=tk.LEFT)
        
        tk.Label(root, text="Prévia dos cartões (edite conforme necessário):", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=5, padx=10)
        
        self.text_previa = scrolledtext.ScrolledText(root, height=20, wrap=tk.WORD)
        self.text_previa.pack(fill=tk.BOTH, expand=True, pady=5, padx=10)
    
    def abrir_arquivo(self):
        input_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'input')
        
        caminho = filedialog.askopenfilename(
            title="Selecione um arquivo .txt com letras",
            initialdir=input_dir,
            filetypes=[("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")]
        )
        
        if not caminho:
            return
        
        try:
            linhas = ler_arquivo(caminho)
            self.arquivo_atual = caminho
            
            self.label_info.config(text="Traduzindo...", fg="orange")
            self.root.update()
            
            self.pares = traduzir_linhas(linhas)
            
            nome_arquivo = os.path.basename(caminho)
            self.label_arquivo.config(text=f"Arquivo: {nome_arquivo}", fg="green")
            
            self.label_info.config(
                text=f"{len(self.pares)} linhas carregadas e traduzidas",
                fg="blue"
            )
            
            self.btn_salvar.config(state=tk.NORMAL if self.pares else tk.DISABLED)
            
            self.show_previa()
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao processar arquivo:\n{e}")
            self.label_info.config(text="Erro ao carregar arquivo", fg="red")
    
    def show_previa(self):
        self.text_previa.config(state=tk.NORMAL)
        self.text_previa.delete(1.0, tk.END)
        
        if not self.pares:
            self.text_previa.insert(tk.END, "Nenhum cartão para exibir.")
            return
        
        for original, traducao in self.pares:
            self.text_previa.insert(tk.END, f"{original}|{traducao}\n")
    
    def salvar_arquivo(self):
        conteudo_editado = self.text_previa.get(1.0, tk.END).strip()
        
        if not conteudo_editado:
            messagebox.showwarning("Aviso", "Nenhum cartão para salvar.")
            return
        
        linhas_editadas = conteudo_editado.split('\n')
        pares_editados = []
        erros = []
        
        for idx, linha in enumerate(linhas_editadas, start=1):
            linha = linha.strip()
            
            if not linha:
                continue
            
            if '|' not in linha:
                erros.append({
                    'linha': idx,
                    'conteudo': linha
                })
                continue
            
            partes = linha.split('|', 1)
            frente = partes[0].strip()
            verso = partes[1].strip()
            
            if not frente or not verso:
                erros.append({
                    'linha': idx,
                    'conteudo': linha
                })
                continue
            
            pares_editados.append((frente, verso))
        
        if erros:
            msg = f"Encontrados {len(erros)} erro(s) no texto editado.\nUse o formato: English|Portuguese\n\n"
            for erro in erros[:5]:
                msg += f"Linha {erro['linha']}: {erro['conteudo']}\n"
            if len(erros) > 5:
                msg += f"... e mais {len(erros) - 5}"
            messagebox.showwarning("Erros encontrados", msg)
            return
        
        if not pares_editados:
            messagebox.showwarning("Aviso", "Nenhum cartão válido para salvar.")
            return
        
        output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'output')
        
        caminho_saida = filedialog.asksaveasfilename(
            title="Salvar arquivo para Anki",
            initialdir=output_dir,
            defaultextension=".txt",
            filetypes=[("Arquivos de texto", "*.txt")]
        )
        
        if not caminho_saida:
            return
        
        resultado = exportar_arquivo(caminho_saida, pares_editados)
        
        if resultado['sucesso']:
            qtd = resultado['quantidade']
            messagebox.showinfo(
                "Sucesso",
                f"{qtd} cartão(ns) gerado(s) com sucesso!\n\n"
                f"Salvo em: {caminho_saida}"
            )
        else:
            messagebox.showerror("Erro", f"Erro ao salvar:\n{resultado['erro']}")


if __name__ == "__main__":
    root = tk.Tk()
    app = AnkiGeneratorApp(root)
    root.mainloop()
