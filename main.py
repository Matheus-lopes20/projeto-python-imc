import tkinter as tk
from tkinter import messagebox

# Função para calcular o IMC
def calcular_imc():
    try:
        peso = float(entry_peso.get())
        altura = float(entry_altura.get())

        if altura <= 0 or peso <= 0:
            messagebox.showerror("Erro", "Digite valores positivos!")
            return

        imc = peso / (altura ** 2)

        # Interpretação do IMC
        if imc < 18.5:
            classificacao = "Abaixo do peso"
        elif 18.5 <= imc < 24.9:
            classificacao = "Peso normal"
        elif 25 <= imc < 29.9:
            classificacao = "Sobrepeso"
        elif 30 <= imc < 34.9:
            classificacao = "Obesidade grau I"
        elif 35 <= imc < 39.9:
            classificacao = "Obesidade grau II"
        else:
            classificacao = "Obesidade grau III (mórbida)"

        # Exibir resultado
        label_resultado.config(
            text=f"IMC: {imc:.2f}\nClassificação: {classificacao}",
            fg="blue"
        )

    except ValueError:
        messagebox.showerror("Erro", "Digite valores numéricos válidos!")

# Janela principal
janela = tk.Tk()
janela.title("Calculadora de IMC")
janela.geometry("300x300")
janela.resizable(False, False)

# Título
label_titulo = tk.Label(janela, text="Calculadora de IMC", font=("Arial", 16, "bold"))
label_titulo.pack(pady=10)

# Campo Peso
frame_peso = tk.Frame(janela)
frame_peso.pack(pady=5)
tk.Label(frame_peso, text="Peso (kg):", font=("Arial", 12)).pack(side=tk.LEFT)
entry_peso = tk.Entry(frame_peso, width=10, font=("Arial", 12))
entry_peso.pack(side=tk.LEFT, padx=5)

# Campo Altura
frame_altura = tk.Frame(janela)
frame_altura.pack(pady=5)
tk.Label(frame_altura, text="Altura (m):", font=("Arial", 12)).pack(side=tk.LEFT)
entry_altura = tk.Entry(frame_altura, width=10, font=("Arial", 12))
entry_altura.pack(side=tk.LEFT, padx=5)

# Botão Calcular
btn_calcular = tk.Button(
    janela,
    text="Calcular IMC",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    command=calcular_imc
)
btn_calcular.pack(pady=15)

# Resultado
label_resultado = tk.Label(janela, text="", font=("Arial", 12))
label_resultado.pack(pady=10)

# Rodapé
label_footer = tk.Label(
    janela,
    text="Desenvolvido em Python (Tkinter)",
    font=("Arial", 8),
    fg="gray"
)
label_footer.pack(side=tk.BOTTOM, pady=5)

# Iniciar a aplicação
janela.mainloop()
