# -*- coding: utf-8 -*-

# --- Oficina de Maquiagem Interativa ---
# Um jogo para ensinar funções em Python usando objetos de maquiagem
# Versão 2.1 - Mais Opções Criativas

import tkinter as tk
from tkinter import font, messagebox

class IntroScreen:
    """Tela inicial de boas-vindas e explicação do jogo."""
    def __init__(self, master, start_game_callback):
        self.master = master
        self.start_game_callback = start_game_callback
        self.master.title("Bem-vinda à Oficina de Maquiagem!")
        self.master.geometry("650x450")
        self.master.configure(bg="#fdf0f7")
        self.master.resizable(False, False)

        # Configuração de fontes
        font_title = font.Font(family="Brush Script MT", size=40, weight="bold")
        font_text = font.Font(family="Segoe UI", size=14)
        font_example = font.Font(family="Courier New", size=14, weight="bold")
        font_button = font.Font(family="Impact", size=16)

        # --- Widgets ---
        tk.Label(master, text="Oficina de Maquiagem", font=font_title, bg="#fdf0f7", fg="#d6336c").pack(pady=(40, 10))
        
        explanation = (
            "Hoje, você será uma programadora e maquiadora profissional!\n\n"
            "Em programação, usamos 'funções' para dar ordens e realizar ações.\n"
            "Cada comando que você digitar vai personalizar seu item de maquiagem."
        )
        tk.Label(master, text=explanation, font=font_text, bg="#fdf0f7", fg="#5c3b4f").pack(pady=10, padx=20)

        example_frame = tk.Frame(master, bg="#ffcce6", pady=10, relief="solid", borderwidth=1, highlightbackground="#d6336c")
        example_frame.pack(pady=20, padx=40, fill="x")
        
        tk.Label(example_frame, text="Exemplo de comando:", font=font_text, bg="#ffcce6", fg="#5c3b4f").pack()
        tk.Label(example_frame, text="cor(\"vermelho_vibrante\")", font=font_example, bg="#ffcce6", fg="#d6336c").pack()

        tk.Button(
            master, text="Começar a Criar!", 
            command=self.start, font=font_button, 
            bg="#d6336c", fg="white", 
            relief=tk.FLAT, padx=20, pady=10,
            activebackground="#b32a58", activeforeground="white"
        ).pack(pady=30)

    def start(self):
        """Fecha a janela de introdução e inicia o jogo principal."""
        self.master.destroy()
        self.start_game_callback()

class MakeupWorkshop:
    """Tela principal do jogo, onde a personalização acontece."""
    def __init__(self, master):
        self.master = master
        self.master.title("Oficina de Maquiagem - Crie sua Marca")
        self.master.geometry("1100x750")
        self.master.configure(bg="#ffe6f2")

        # --- Estado do Jogo ---
        self.current_item = None
        self.item_properties = {}

        # --- Banco de Dados de Itens e Propriedades ---
        # Mais opções para customização!
        self.items_db = {
            "batom": {
                "cor": {"vermelho_vibrante": "#e63946", "rosa_delicado": "#ff99cc", "nude_classico": "#c9a999", "vinho_intenso": "#800020"},
                "textura": {"matte": "Matte", "cremoso": "Cremoso", "cintilante": "Cintilante"}
            },
            "base": {
                "cor": {"clarissima": "#fff5ee", "clara": "#fde4d6", "media": "#e5c1b4", "escura": "#d1a076", "retinta": "#a1662f"},
                "acabamento": {"natural": "Natural", "glow": "Glow"}
            },
            "sombra": {
                "cor": {"dourado_brilhante": "#ffd700", "rosa_romantico": "#ffb3de", "marrom_esfumado": "#8b5e3c", "azul_noite": "#003366"},
                "brilho": {"cintilante": True, "sem_brilho": False}
            },
            "esmalte": {
                "cor": {"roxo_galatico": "#9b59b6", "rosa_chiclete": "#ff75b5", "vermelho_fatal": "#c0392b", "preto_rock": "#222222"},
                "extra": {"glitter": True, "sem_glitter": False}
            },
            "blush": {
                "cor": {"pessego_saudavel": "#ffc8a8", "rosa_boneca": "#fec5e5", "bronze_verao": "#d2a679"},
                "tipo": {"compacto": "Compacto", "cremoso": "Cremoso"}
            }
        }

        # --- Configuração de Fontes ---
        self.font_title = font.Font(family="Impact", size=24)
        self.font_guide_title = font.Font(family="Segoe UI", size=16, weight="bold")
        self.font_guide = font.Font(family="Courier New", size=13)
        self.font_feedback = font.Font(family="Segoe UI", size=14, slant="italic")
        self.font_button = font.Font(family="Impact", size=14)

        self._setup_layout()
        self._create_widgets()
        self.show_item_selection()

    def _setup_layout(self):
        """Cria os frames principais da interface."""
        # Frame da esquerda para a visualização do item
        self.canvas_frame = tk.Frame(self.master, bg="#ffe6f2", padx=20, pady=20)
        self.canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Frame da direita para os controles e informações
        self.controls_frame = tk.Frame(self.master, bg="#ffcce6", padx=30, pady=30, width=400)
        self.controls_frame.pack(side=tk.RIGHT, fill=tk.Y)
        self.controls_frame.pack_propagate(False)

    def _create_widgets(self):
        """Cria todos os widgets da interface, inicialmente ocultos se necessário."""
        # --- Canvas para desenhar ---
        self.canvas = tk.Canvas(self.canvas_frame, width=650, height=650, bg="white", highlightthickness=1, highlightbackground="#d6336c")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # --- Frame de Seleção de Item (tela inicial dos controles) ---
        self.item_selection_frame = tk.Frame(self.controls_frame, bg="#ffcce6")
        tk.Label(self.item_selection_frame, text="Escolha o Item:", font=self.font_title, bg="#ffcce6", fg="#d6336c").pack(pady=10, anchor="w")
        for item in self.items_db.keys():
            btn = tk.Button(self.item_selection_frame, text=item.title(), command=lambda i=item: self.select_item(i), 
                            font=self.font_button, bg="#d6336c", fg="white", relief=tk.FLAT, height=2)
            btn.pack(pady=8, fill="x")

        # --- Frame de Comando (quando um item está selecionado) ---
        self.command_frame = tk.Frame(self.controls_frame, bg="#ffcce6")
        
        self.item_title_label = tk.Label(self.command_frame, text="", font=self.font_title, bg="#ffcce6", fg="#d6336c")
        self.item_title_label.pack(pady=10, anchor="w")

        self.guide_label = tk.Label(self.command_frame, text="", font=self.font_guide_title, bg="#ffcce6", fg="#5c3b4f", justify=tk.LEFT, wraplength=340)
        self.guide_label.pack(pady=(20, 5), anchor="w")

        self.command_entry_label = tk.Label(self.command_frame, text="Digite o comando aqui:", font=self.font_guide, bg="#ffcce6", fg="#5c3b4f")
        self.command_entry_label.pack(pady=(10, 0), anchor="w")
        self.command_entry = tk.Entry(self.command_frame, font=self.font_guide, bg="#fff", fg="#d6336c", insertbackground="#d6336c", width=35)
        self.command_entry.bind("<Return>", self.process_command)
        self.command_entry.pack(pady=5, fill="x", ipady=5)
        
        self.apply_button = tk.Button(self.command_frame, text="Aplicar Função", command=self.process_command, font=self.font_button, bg="#27ae60", fg="white", relief=tk.FLAT)
        self.apply_button.pack(pady=10, fill="x", ipady=5)

        self.feedback_label = tk.Label(self.command_frame, text="", font=self.font_feedback, bg="#ffcce6", wraplength=350, justify=tk.LEFT)
        self.feedback_label.pack(pady=15, anchor="w")

        back_button = tk.Button(self.command_frame, text="< Voltar e Escolher Outro Item", command=self.show_item_selection, font=self.font_button, bg="#7f8c8d", fg="white", relief=tk.FLAT)
        back_button.pack(side=tk.BOTTOM, fill="x", ipady=5, pady=(20, 0))


    def show_item_selection(self):
        """Mostra a tela de seleção de itens e esconde a de comandos."""
        self.command_frame.pack_forget()
        self.item_selection_frame.pack(fill="both", expand=True)
        self.current_item = None
        self.canvas.delete("all")
        self.canvas.create_text(325, 325, text="Selecione um item à direita para começar a criar!", font=("Segoe UI", 16), fill="grey")

    def select_item(self, item):
        """Seleciona um item para personalizar, definindo propriedades padrão."""
        self.current_item = item
        self.item_properties = {}
        # Define as propriedades iniciais (primeira opção de cada)
        for prop, options in self.items_db[item].items():
            self.item_properties[prop] = list(options.keys())[0]

        # Atualiza a interface
        self.item_selection_frame.pack_forget()
        self.command_frame.pack(fill="both", expand=True)
        self.item_title_label.config(text=f"Personalizando: {item.title()}")
        self._update_guide()
        self.feedback_label.config(text=f"Dica: Use as funções listadas abaixo para customizar seu {item}.", fg="#34495e")
        self.draw_current_item()
    
    def _update_guide(self):
        """Atualiza o guia de comandos disponíveis para o item selecionado."""
        if not self.current_item:
            return
        
        guide_text = "Funções Disponíveis:\n\n"
        item_data = self.items_db[self.current_item]
        for prop, options in item_data.items():
            guide_text += f"- {prop}(\"opcao\")\n"
            guide_text += "  Opções: "
            opts = [f'"{opt}"' for opt in options.keys()]
            guide_text += ", ".join(opts) + "\n\n"
            
        self.guide_label.config(text=guide_text)

    def draw_current_item(self):
        """Desenha o item selecionado no canvas com suas propriedades atuais."""
        self.canvas.delete("all")
        if not self.current_item:
            return

        # Chama a função de desenho específica para cada item
        draw_function = getattr(self, f"_draw_{self.current_item}", self._draw_default)
        draw_function()

    # --- Funções de Desenho Específicas ---

    def _draw_batom(self):
        color = self.items_db["batom"]["cor"][self.item_properties["cor"]]
        # Base do batom (prata)
        self.canvas.create_rectangle(300, 300, 400, 500, fill="#bdc3c7", outline="black", width=2)
        # Anel dourado
        self.canvas.create_rectangle(290, 280, 410, 300, fill="#f1c40f", outline="black", width=2)
        # Tubo do batom
        self.canvas.create_polygon(310, 280, 390, 280, 370, 150, 330, 150, fill=color, outline="black", width=2)
        self.canvas.create_text(350, 550, text=f'Batom {self.item_properties["textura"].title()}', font=("Segoe UI", 16))

    def _draw_base(self):
        color = self.items_db["base"]["cor"][self.item_properties["cor"]]
        # Corpo da embalagem
        self.canvas.create_rectangle(275, 200, 425, 500, fill=color, outline="black", width=2)
        # Tampa
        self.canvas.create_rectangle(300, 150, 400, 200, fill="#34495e", outline="black", width=2)
        # Pump
        self.canvas.create_rectangle(340, 120, 360, 150, fill="#34495e", outline="black", width=2)
        self.canvas.create_text(350, 550, text=f'Base com Acabamento {self.item_properties["acabamento"].title()}', font=("Segoe UI", 16))

    def _draw_sombra(self):
        color = self.items_db["sombra"]["cor"][self.item_properties["cor"]]
        # Paleta
        self.canvas.create_rectangle(200, 250, 500, 400, fill="#2c3e50", outline="black", width=2)
        # Sombra principal
        self.canvas.create_oval(225, 275, 475, 375, fill=color, outline="white")
        if self.items_db["sombra"]["brilho"][self.item_properties["brilho"]]:
            # Adiciona "brilhos" se cintilante
            for i in range(15):
                self.canvas.create_text(250 + i*15, 325, text="*", fill="white", font=("Arial", 20))
        self.canvas.create_text(350, 450, text=f'Sombra de Olho', font=("Segoe UI", 16))

    def _draw_esmalte(self):
        color = self.items_db["esmalte"]["cor"][self.item_properties["cor"]]
        # Tampa
        self.canvas.create_rectangle(325, 150, 375, 250, fill="#1c1c1c", outline="black", width=2)
        # Corpo do vidro
        self.canvas.create_polygon(300, 250, 400, 250, 425, 450, 275, 450, fill=color, outline="black", width=2)
        if self.items_db["esmalte"]["extra"][self.item_properties["extra"]]:
            # Adiciona "glitter"
            self.canvas.create_text(350, 350, text="✨", font=("Arial", 60), fill="white")
        self.canvas.create_text(350, 500, text=f'Esmalte', font=("Segoe UI", 16))

    def _draw_blush(self):
        color = self.items_db["blush"]["cor"][self.item_properties["cor"]]
        # Compacto (a embalagem) - parte de baixo
        self.canvas.create_oval(225, 275, 525, 475, fill="#f0aabf", outline="black", width=2)
        # Blush em pó
        self.canvas.create_oval(250, 300, 500, 450, fill=color, outline="#d6336c", width=1)
        # Tampa do compacto com espelho
        self.canvas.create_oval(200, 150, 500, 350, fill="#f0aabf", outline="black", width=2)
        # Espelho
        self.canvas.create_oval(220, 170, 480, 330, fill="#e0fbfc", outline="grey", width=2)
        self.canvas.create_text(375, 525, text=f'Blush {self.item_properties["tipo"].title()}', font=("Segoe UI", 16))

    def _draw_default(self):
        self.canvas.create_text(350, 350, text="Item desconhecido", font=("Arial", 16))

    def process_command(self, event=None):
        """Processa o comando digitado pelo usuário."""
        command = self.command_entry.get().strip()
        if not self.current_item:
            messagebox.showwarning("Atenção", "Selecione primeiro um item para personalizar.")
            return

        try:
            # Tenta separar a função do parâmetro
            func, param = command.lower().replace(")", "").split("(", 1)
            param = param.replace('"', '').replace("'", "")

            # Verifica se a função (propriedade) é válida para o item atual
            if func in self.items_db[self.current_item]:
                # Verifica se o parâmetro (opção) é válido para a propriedade
                if param in self.items_db[self.current_item][func]:
                    self.item_properties[func] = param
                    self.feedback_label.config(text=f"✅ Propriedade '{func}' atualizada para '{param}' com sucesso!", fg="#27ae60")
                    self.draw_current_item()
                else:
                    self.feedback_label.config(text=f"❌ Opção inválida! '{param}' não é uma opção para '{func}'.", fg="#c0392b")
            else:
                self.feedback_label.config(text=f"❌ Função inválida! '{func}' não existe para {self.current_item}.", fg="#c0392b")

        except ValueError:
            self.feedback_label.config(text="❌ Erro de sintaxe! O comando deve ser no formato: funcao(\"opcao\")", fg="#c0392b")
        
        # Limpa o campo de entrada após o comando
        self.command_entry.delete(0, tk.END)

def start_game():
    """Cria a janela principal do jogo."""
    root = tk.Tk()
    app = MakeupWorkshop(root)
    root.mainloop()

def main():
    """Inicia o programa pela tela de introdução."""
    intro_root = tk.Tk()
    intro_app = IntroScreen(intro_root, start_game)
    intro_root.mainloop()

if __name__ == "__main__":
    main()

