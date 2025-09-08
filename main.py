# -*- coding: utf-8 -*-

# --- Oficina de Tuning Interativa ---
# Um jogo para ensinar funções em Python personalizando carros
# Versão 4.4 - Correção da cor "transparent"

import tkinter as tk
from tkinter import font, messagebox

class IntroScreen:
    """Tela inicial que explica o conceito de função de forma simples."""
    def __init__(self, master, start_game_callback):
        self.master = master
        self.start_game_callback = start_game_callback
        self.master.title("Bem-vindo(a) à Oficina de Tuning!")
        self.master.geometry("650x450")
        self.master.configure(bg="#2c3e50") # Azul noite
        self.master.resizable(False, False)

        # Configuração de fontes
        font_title = font.Font(family="Impact", size=36)
        font_text = font.Font(family="Segoe UI", size=14)
        font_example = font.Font(family="Courier New", size=14, weight="bold")
        font_button = font.Font(family="Impact", size=16)

        # --- Widgets ---
        tk.Label(master, text="OFICINA DE TUNING", font=font_title, bg="#2c3e50", fg="#f39c12").pack(pady=(40, 10))
        
        explanation = (
            "Hoje, você é o(a) engenheiro(a) chefe da oficina!\n\n"
            "Em programação, 'funções' são como ferramentas especiais.\n"
            "Você usa uma função para dar uma ordem e mudar uma parte do carro."
        )
        tk.Label(master, text=explanation, font=font_text, bg="#2c3e50", fg="white").pack(pady=10, padx=20)

        example_frame = tk.Frame(master, bg="#34495e", pady=10, relief="solid", borderwidth=1)
        example_frame.pack(pady=20, padx=40, fill="x")
        
        tk.Label(example_frame, text="Exemplo de comando:", font=font_text, bg="#34495e", fg="white").pack()
        tk.Label(example_frame, text="pintar(\"vermelho_ferrari\")", font=font_example, bg="#34495e", fg="#f1c40f").pack()

        tk.Button(
            master, text="Começar a Tunar!", 
            command=self.start, font=font_button, 
            bg="#f39c12", fg="#2c3e50", 
            relief=tk.FLAT, padx=20, pady=10,
            activebackground="#e67e22", activeforeground="white"
        ).pack(pady=30)

    def start(self):
        self.master.destroy()
        self.start_game_callback()

class CarTuningWorkshop:
    """Tela principal do jogo, onde a personalização dos carros acontece."""
    def __init__(self, master):
        self.master = master
        self.master.title("Oficina de Tuning - Crie seu Carro dos Sonhos")
        self.master.geometry("1100x750")
        self.master.configure(bg="#34495e")

        # --- Estado do Jogo ---
        self.current_car = None
        self.car_properties = {}

        # --- Banco de Dados de Carros e Propriedades ---
        self.cars_db = {
            "caminhonete": {
                "cor": {"verde_militar": "#556B2F", "preto_robusto": "#2c3e50", "vermelho_terra": "#b9463a", "cinza_pedra": "#8395a7"},
                "rodas": {"off_road": "Off-Road", "cromadas": "Cromadas"},
                "suspensao": {"normal": 0, "levantada": -30},
                "acessorio": {"sem_acessorio": "Nenhum", "rack_teto": "Rack"}
            },
            "esportivo": {
                "cor": {"vermelho_ferrari": "#e74c3c", "amarelo_lamborghini": "#f1c40f", "preto_fosco": "#2c3e50", "branco_perola": "#ecf0f1"},
                "rodas": {"esportivas": "Esportivas", "fibra_carbono": "Carbono"},
                "aerofolio": {"sem_aerofolio": "Nenhum", "de_corrida": "Corrida"},
                "led": {"sem_led": "", "neon_vermelho": "#e74c3c"} # CORRIGIDO AQUI
            },
            "fusca": {
                "cor": {"azul_classico": "#3498db", "amarelo_vintage": "#f1c40f", "branco_gelo": "#ecf0f1", "verde_abacate": "#82b440"},
                "rodas": {"classicas": "Clássicas", "calota_cromada": "Cromada"},
                "farol": {"normal": "Normal", "com_cilios": "Com Cílios"},
                "adesivo": {"sem_adesivo": "Nenhum", "flower_power": "Flores"}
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
        self.show_car_selection()

    def _setup_layout(self):
        """Cria os frames principais da interface."""
        self.canvas_frame = tk.Frame(self.master, bg="#34495e", padx=20, pady=20)
        self.canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.controls_frame = tk.Frame(self.master, bg="#2c3e50", padx=30, pady=30, width=400)
        self.controls_frame.pack(side=tk.RIGHT, fill=tk.Y)
        self.controls_frame.pack_propagate(False)

    def _create_widgets(self):
        """Cria todos os widgets da interface."""
        self.canvas = tk.Canvas(self.canvas_frame, width=650, height=650, bg="#5d6d7e", highlightthickness=1, highlightbackground="#f39c12")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # --- Frame de Seleção de Carro ---
        self.car_selection_frame = tk.Frame(self.controls_frame, bg="#2c3e50")
        tk.Label(self.car_selection_frame, text="Escolha o Modelo:", font=self.font_title, bg="#2c3e50", fg="#f39c12").pack(pady=10, anchor="w")
        for car in self.cars_db.keys():
            btn = tk.Button(self.car_selection_frame, text=car.title(), command=lambda c=car: self.select_car(c), 
                            font=self.font_button, bg="#f39c12", fg="#2c3e50", relief=tk.FLAT, height=2)
            btn.pack(pady=8, fill="x")

        # --- Frame de Comando ---
        self.command_frame = tk.Frame(self.controls_frame, bg="#2c3e50")
        self.item_title_label = tk.Label(self.command_frame, text="", font=self.font_title, bg="#2c3e50", fg="#f39c12")
        self.item_title_label.pack(pady=10, anchor="w")
        self.guide_label = tk.Label(self.command_frame, text="", font=self.font_guide_title, bg="#2c3e50", fg="white", justify=tk.LEFT, wraplength=340)
        self.guide_label.pack(pady=(20, 5), anchor="w")
        self.command_entry_label = tk.Label(self.command_frame, text="Digite o comando aqui:", font=self.font_guide, bg="#2c3e50", fg="white")
        self.command_entry_label.pack(pady=(10, 0), anchor="w")
        self.command_entry = tk.Entry(self.command_frame, font=self.font_guide, bg="#34495e", fg="#f1c40f", insertbackground="#f1c40f", width=35, relief=tk.FLAT)
        self.command_entry.bind("<Return>", self.process_command)
        self.command_entry.pack(pady=5, fill="x", ipady=5)
        self.apply_button = tk.Button(self.command_frame, text="Executar Comando", command=self.process_command, font=self.font_button, bg="#27ae60", fg="white", relief=tk.FLAT)
        self.apply_button.pack(pady=10, fill="x", ipady=5)
        self.feedback_label = tk.Label(self.command_frame, text="", font=self.font_feedback, bg="#2c3e50", wraplength=350, justify=tk.LEFT)
        self.feedback_label.pack(pady=15, anchor="w")
        back_button = tk.Button(self.command_frame, text="< Voltar para a Garagem", command=self.show_car_selection, font=self.font_button, bg="#7f8c8d", fg="white", relief=tk.FLAT)
        back_button.pack(side=tk.BOTTOM, fill="x", ipady=5, pady=(20, 0))

    def show_car_selection(self):
        """Mostra a tela de seleção de carros."""
        self.command_frame.pack_forget()
        self.car_selection_frame.pack(fill="both", expand=True)
        self.current_car = None
        self.canvas.delete("all")
        self.canvas.create_text(350, 350, text="Escolha um carro na garagem para começar a tunar!", font=("Segoe UI", 16), fill="white")

    def select_car(self, car):
        """Seleciona um carro para personalizar."""
        self.current_car = car
        self.car_properties = {}
        for prop, options in self.cars_db[car].items():
            self.car_properties[prop] = list(options.keys())[0]

        self.car_selection_frame.pack_forget()
        self.command_frame.pack(fill="both", expand=True)
        self.item_title_label.config(text=f"Tunando: {car.title()}")
        self._update_guide()
        self.feedback_label.config(text=f"Use as funções para customizar seu {car}.", fg="#bdc3c7")
        self.draw_current_car()
    
    def _update_guide(self):
        """Atualiza o guia de comandos para o carro selecionado."""
        if not self.current_car: return
        guide_text = "Ferramentas Disponíveis:\n\n"
        item_data = self.cars_db[self.current_car]
        for prop, options in item_data.items():
            guide_text += f"- {prop}(\"opcao\")\n"
            opts_list = [f'"{opt}"' for opt in options.keys()]
            guide_text += "  Opções: " + ", ".join(opts_list)
            guide_text += "\n\n"
        self.guide_label.config(text=guide_text)

    def draw_current_car(self):
        """Chama a função de desenho para o carro atual."""
        self.canvas.delete("all")
        if not self.current_car: return
        draw_function = getattr(self, f"_draw_{self.current_car}", self._draw_default)
        draw_function()

    # --- Funções de Desenho Específicas ---

    def _draw_caminhonete(self):
        y_offset = self.cars_db["caminhonete"]["suspensao"][self.car_properties["suspensao"]]
        color = self.cars_db["caminhonete"]["cor"][self.car_properties["cor"]]
        
        # Carroceria
        self.canvas.create_rectangle(100, 300+y_offset, 580, 400+y_offset, fill=color, outline="black", width=2)
        self.canvas.create_polygon(250, 300+y_offset, 250, 220+y_offset, 400, 220+y_offset, 420, 300+y_offset, fill=color, outline="black", width=2)
        # Vidro
        self.canvas.create_rectangle(260, 230+y_offset, 390, 295+y_offset, fill="#aed6f1", outline="black")
        
        # Rodas (Pneus) - maiores para a caminhonete
        self.canvas.create_oval(150, 380+y_offset, 270, 500+y_offset, fill="#2c3e50", outline="black", width=3)
        self.canvas.create_oval(450, 380+y_offset, 570, 500+y_offset, fill="#2c3e50", outline="black", width=3)

        # Rodas (Aros)
        roda_style = self.car_properties.get("rodas")
        if roda_style == "off_road":
            self.canvas.create_oval(165, 395+y_offset, 255, 485+y_offset, fill="#7f8c8d", outline="black")
            self.canvas.create_oval(465, 395+y_offset, 555, 485+y_offset, fill="#7f8c8d", outline="black")
        elif roda_style == "cromadas":
            self.canvas.create_oval(165, 395+y_offset, 255, 485+y_offset, fill="#ecf0f1", outline="black")
            self.canvas.create_oval(465, 395+y_offset, 555, 485+y_offset, fill="#ecf0f1", outline="black")

        # Acessório
        if self.car_properties.get("acessorio") == "rack_teto":
            self.canvas.create_rectangle(260, 210+y_offset, 390, 218+y_offset, fill="black")
            self.canvas.create_rectangle(270, 200+y_offset, 280, 210+y_offset, fill="black")
            self.canvas.create_rectangle(370, 200+y_offset, 380, 210+y_offset, fill="black")


    def _draw_esportivo(self):
        y_offset = 30 # Esportivo é rebaixado por padrão
        color = self.cars_db["esportivo"]["cor"][self.car_properties["cor"]]
        led_color = self.cars_db["esportivo"]["led"][self.car_properties["led"]]

        # LED
        self.canvas.create_rectangle(120, 420 + y_offset, 580, 430 + y_offset, fill=led_color, outline="")
        
        # Carroceria
        # Corpo principal (retângulo)
        self.canvas.create_rectangle(110, 340+y_offset, 590, 400+y_offset, fill=color, outline="black", width=2)
        # Cabine (polígono)
        self.canvas.create_polygon(250, 340+y_offset, 280, 280+y_offset, 520, 280+y_offset, 550, 340+y_offset, fill=color, outline="black", width=2)
        
        # Vidro (CORRIGIDO)
        self.canvas.create_polygon(270, 335+y_offset, 290, 285+y_offset, 510, 285+y_offset, 530, 335+y_offset, fill="#aed6f1", outline="black")
        
        # Rodas (Pneus)
        self.canvas.create_oval(180, 380+y_offset, 280, 480+y_offset, fill="#2c3e50", outline="black", width=3)
        self.canvas.create_oval(450, 380+y_offset, 550, 480+y_offset, fill="#2c3e50", outline="black", width=3)
        
        # Rodas (Aros)
        roda_style = self.car_properties.get("rodas")
        if roda_style == "esportivas":
            self.canvas.create_oval(190, 390+y_offset, 270, 470+y_offset, fill="#7f8c8d", outline="")
            self.canvas.create_oval(460, 390+y_offset, 540, 470+y_offset, fill="#7f8c8d", outline="")
        elif roda_style == "fibra_carbono":
            self.canvas.create_oval(190, 390+y_offset, 270, 470+y_offset, fill="#4a4a4a", outline="black")
            self.canvas.create_oval(460, 390+y_offset, 540, 470+y_offset, fill="#4a4a4a", outline="black")
        
        # Aerofólio
        if self.car_properties.get("aerofolio") == "de_corrida":
            self.canvas.create_rectangle(590, 270+y_offset, 610, 340+y_offset, fill="#2c3e50", outline="black")
            self.canvas.create_rectangle(580, 270+y_offset, 620, 280+y_offset, fill="#2c3e50", outline="black")


    def _draw_fusca(self):
        y_offset = 0
        color = self.cars_db["fusca"]["cor"][self.car_properties["cor"]]

        # Carroceria
        self.canvas.create_oval(100, 250+y_offset, 600, 450+y_offset, fill=color, outline="black", width=2)
        self.canvas.create_oval(200, 200+y_offset, 500, 380+y_offset, fill=color, outline="black", width=2)
        # Janela
        self.canvas.create_oval(250, 230+y_offset, 450, 350+y_offset, fill="#aed6f1", outline="black")

        # Rodas (Pneus)
        self.canvas.create_oval(150, 380+y_offset, 270, 500+y_offset, fill="#2c3e50", outline="black", width=3)
        self.canvas.create_oval(430, 380+y_offset, 550, 500+y_offset, fill="#2c3e50", outline="black", width=3)

        # Rodas (Aros)
        roda_style = self.car_properties.get("rodas")
        if roda_style == "classicas":
            self.canvas.create_oval(180, 410+y_offset, 240, 470+y_offset, fill="#ecf0f1", outline="black")
            self.canvas.create_oval(460, 410+y_offset, 520, 470+y_offset, fill="#ecf0f1", outline="black")
        elif roda_style == "calota_cromada":
            self.canvas.create_oval(165, 395+y_offset, 255, 485+y_offset, fill="#bdc3c7", outline="")
            self.canvas.create_oval(445, 395+y_offset, 535, 485+y_offset, fill="#bdc3c7", outline="")

        # Farol
        self.canvas.create_oval(120, 320+y_offset, 180, 380+y_offset, fill="white", outline="black")
        if self.car_properties.get("farol") == "com_cilios":
            self.canvas.create_arc(110, 290+y_offset, 190, 370+y_offset, start=45, extent=90, style=tk.ARC, width=2)
        
        # Adesivo
        if self.car_properties.get("adesivo") == "flower_power":
            self.canvas.create_text(350, 350, text="🌸", font=("Arial", 40), fill="pink")

    def _draw_default(self):
        self.canvas.create_text(350, 350, text="Modelo não encontrado", font=("Arial", 16), fill="white")

    def process_command(self, event=None):
        """Processa o comando digitado pelo usuário."""
        command = self.command_entry.get().strip()
        if not self.current_car:
            messagebox.showwarning("Atenção", "Escolha um carro na garagem primeiro.")
            return

        try:
            func, param = command.lower().replace(")", "").split("(", 1)
            param = param.replace('"', '').replace("'", "")

            if func in self.cars_db[self.current_car]:
                if param in self.cars_db[self.current_car][func]:
                    self.car_properties[func] = param
                    self.feedback_label.config(text=f"⚙️ Modificação '{func}' aplicada com sucesso!", fg="#2ecc71")
                    self.draw_current_car()
                else:
                    self.feedback_label.config(text=f"❌ Opção inválida! '{param}' não existe para '{func}'.", fg="#e74c3c")
            else:
                self.feedback_label.config(text=f"❌ Ferramenta inválida! '{func}' não existe para este carro.", fg="#e74c3c")

        except ValueError:
            self.feedback_label.config(text="❌ Erro de sintaxe! Use: funcao(\"opcao\")", fg="#e74c3c")
        
        self.command_entry.delete(0, tk.END)

def start_game():
    root = tk.Tk()
    app = CarTuningWorkshop(root)
    root.mainloop()

def main():
    intro_root = tk.Tk()
    intro_app = IntroScreen(intro_root, start_game)
    intro_root.mainloop()

if __name__ == "__main__":
    main()

