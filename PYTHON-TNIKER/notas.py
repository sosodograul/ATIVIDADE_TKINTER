import tkinter as tk
from tkinter import messagebox

def vereficar_notas():
    nota_texto = entry_nota.get()#vai pegar a informação
    
    if nota_texto.replace(".", "", 1).isdigit():
        nota = float(nota_texto)
        
        if nota >= 7:
            resultado = "Aprovado"
        elif nota >= 5:
            resultado = "Média"
        elif nota == 10:
            resultado = "Parabéns, nota máxima!"
        elif nota == 9.1:
            resultado = "Quase perfeito!"
        elif nota == 9.2:
                resultado = "Quase perfeito!"
        elif nota == 9.3:
                resultado = "Quase perfeito!"
        elif nota == 9.4:
                resultado = "Quase perfeito!"
        elif nota == 9.5:
            resultado = "Quase perfeito!"
        elif nota == 9.6:
                resultado = "Quase perfeito!"
        elif nota == 9.7:
                resultado = "Quase perfeito!"
        elif nota == 9.8:
                resultado = "Quase perfeito!"
        elif nota == 9.9:
                resultado = "Quase perfeito!"
        elif nota <=4.9:
            resultado = "Reprovado com baixa nota."
        else:
            resultado = "Recuperação"
        
        messagebox.showinfo("Resultado", f"Situação {resultado}")
    else:
        messagebox.showerror("error", "Digite um número válido.")
        
root = tk.Tk()
root.title("Verificador de nota")
root.geometry("360x360")
root.configure(bg="#ffffff")

tk.Label(root, text="Digite a nota do aluno:",bg="#ffffff", fg="black",font=("Arial",11,"bold")).pack(pady=15)
entry_nota = tk.Entry(root)
entry_nota.pack(pady=5)

tk.Button(root, text="Verificar", command=vereficar_notas, bg="blue", fg="white",font=("Arial",7,"bold")).pack(pady=20)
root.mainloop()