import tkinter as tk
from tkinter import messagebox

# Janela

root = tk.Tk()
root.title("Tic Tac Toe")
root.configure(bg="#1C1C1C")
root.geometry("435x600")
root.resizable(False, False)

# Jogador inicial
jgdr = "X"

# Placar
placar = {"X": 0, "O": 0}

l_x = tk.Label(root, text=f"X: {placar['X']}", font=("Arial", 14), bg="#1C1C1C", fg="#F5F5F5")
l_o = tk.Label(root, text=f"O: {placar['O']}", font=("Arial", 14), bg="#1C1C1C", fg= "#F5F5F5")

l_x.grid(row=0, column=0, columnspan=1, pady=10)
l_o.grid(row=0, column=1, columnspan=1, pady=10)

# Atualiza o placar
def atu_placar():
    l_x.config(text=f"X: {placar ['X']}")
    l_o.config(text=f"O: {placar ['O']}")

# Reinicia i tabuleiro após o final do jogo
def rei_tab():
    for l in bts:
        for btn in l:
            btn["text"] = ""

# Verifica o tabuleiro cheio
def tab_che():
    return all(bts[i][j]["text"] != "" for i in range(3) for j in range(3))  

# Creditos
def cre():
    messagebox.showinfo("Creditos", "Obrigado por jogar meu jogo Tic Tac Toe \nAutor: Mateus Mota")
# Botões
bts = [[None for _ in range(3)] for _ in range(3)]

def jgar(i, j):
    global jgdr
    if bts[i][j]["text"] == "":
        if jgdr == "X":
            bts[i][j]["text"] = "X"
            bts[i][j]["fg"] = "#0000FF"
        else:
            bts[i][j]["text"] = "O"
            bts[i][j]["fg"] = "#FF0000"
        if ver_ven(jgdr):
            messagebox.showinfo("Fim de jogo", f"Jogador {jgdr} Ganhou!")
            placar[jgdr] += 1
            atu_placar()
            rei_tab()
        elif tab_che():
            messagebox.showinfo("Fim de jogo", "Empate!")
            rei_tab()
        jgdr = "O" if jgdr == "X" else "X"

for i in range(3):
    for j in range(3):
        bts[i][j] = tk.Button(root, text="", font =("Arial", 32), width=5, height=2, command=lambda i=i, j=j: jgar(i,j), bg = "#363636")
        bts[i][j].grid(row=i+1, column=j, padx=5, pady=5)

# Zerar placar

def zer_placar():
    placar["X"] = 0
    placar["O"] = 0
    atu_placar()

# Verificar vencedor (Linhas)
def ver_ven(jgdr):

    for i in range(3):  
        if all(bts[i][j]["text"] ==  jgdr for j in range(3)):
            return True
# Colunas
    for j in range (3):
        if all(bts[i][j]["text"] == jgdr for i in range(3)):
            return True

# Diagonais

    if all(bts[i][i]["text"] == jgdr for i in range(3)):
        return True
    if all(bts[i][2-i]["text"] == jgdr for i in range(3)):
        return True
    return False

# Controles

btn_rei = tk.Button(root, text="Reiniciar", font=("Arial", 12), command=rei_tab, bg="#363636",fg="#F5F5F5")
btn_zer = tk.Button(root, text="Zerar placar", font=("Arial", 12), command=zer_placar, bg="#363636", fg="#F5F5F5")
btn_cre = tk.Button(root, text= "Creditos", font=("Arial", 12), command=cre, bg="#363636", fg="#F5F5F5")

btn_rei.grid(row=4, column=0, pady=10)
btn_zer.grid(row=4, column=1, pady=10)
btn_cre.grid(row=4, column=2, pady=10)

root.mainloop()