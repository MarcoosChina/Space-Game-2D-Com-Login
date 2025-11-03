from tkinter import *
from tkinter import messagebox
from database import conectar_bd, obter_jogadores, inserir_jogador, deletar_jogador
from dotenv import load_dotenv
load_dotenv()

def menu():
    con = conectar_bd()
    # funções
    def limitar_tamanho(p):
        if len(p) > 12:
            return False
        return True

    def login():
        global pega_id, login_success
        usuario_log = str(usuario_login.get())
        senha_login = str(senha_log.get())
        validar = False

        if not (senha_login == '' or usuario_log == ''):
            jogadores = obter_jogadores(con)
            for i in jogadores:
                if usuario_log.lower() in i and senha_login in i:
                    print("sucesso")
                    pega_id = i[0]
                    validar = True
                    global login_success
                    login_success = True
                    master.destroy()
                    # Aqui, em vez de chamar main() diretamente, retorne para main.py gerenciar
                    return True
            if validar == False:
                messagebox.showwarning('Erro de Login', 'Usuario ou senha incorretos')
        else:
            messagebox.showwarning('Erro de Login','Caixa em branco, por gentileza preencha todos os dados para prosseguir.')
        return False

    def registrar():
        usuario_info = str(usuario_cad.get())
        senha_info1 = str(senha_cad.get())
        senha_info2 = str(senha_cad2.get())

        if senha_info1 == senha_info2 and not (senha_info1 == '' or senha_info2 == '' or usuario_info == ''):
            if inserir_jogador(con, usuario_info, senha_info1):
                messagebox.showinfo('Cadastro concluído', 'Cadastro concluído com sucesso')
                print("Cadastro bem-sucedido para:", usuario_info)
                ent_usuario1.delete(0, END)
                ent_senha1.delete(0, END)
                ent_senha2.delete(0, END)
                master1.destroy()
            else:
                messagebox.showerror('Erro de Cadastro', 'Erro ao cadastrar jogador')
                print("Erro no cadastro para:", usuario_info)
        else:
            messagebox.showerror('Erro de Cadastro', 'Verifique os dados informados e tente novamente')
            ent_usuario1.delete(0, END)
            ent_senha1.delete(0, END)
            ent_senha2.delete(0, END)

    def deletar():
        usuario_del = str(usuario_excluir.get())
        senha_del = str(senha_Del.get())
        validar = False

        if not (usuario_del == '' or senha_del == ''):
            jogadores = obter_jogadores(con)
            for i in jogadores:
                if usuario_del.lower() in i and senha_del in i:
                    validar = True
                    id_del = int(i[0])
            if validar == True:
                if deletar_jogador(con, id_del):
                    messagebox.showinfo('Sucesso', 'Conta deletada com sucesso')
                    master2.destroy()
                else:
                    messagebox.showwarning('Erro', 'Erro ao deletar conta')
            else:
                messagebox.showwarning('Erro', 'Usuario ou senha incorretos')
        else:
            messagebox.showwarning('Erro de Login','Caixa em branco, por gentileza preencha todos os dados para prosseguir.')

        ent_usuario2.delete(0, END)
        ent_senha3.delete(0, END)

    # telas (copie as funções excluirConta, tela_cadastro, tela_principal inteiras de main.py)

    def excluirConta():
        global master2
        master2 = Toplevel()
        master2.title('Deletar conta')
        master2.geometry('490x560+610+153')
        master2.resizable(width=False, height=False)
        img3 = PhotoImage(file='Imagens\\excluir.png')
        fundo3 = Label(master2, image=img3)
        fundo3.pack()

        # caixas de entrada
        global usuario_excluir, ent_usuario2, ent_senha3

        limitador = master2.register(func=limitar_tamanho)

        usuario_excluir = StringVar()
        ent_usuario2 = Entry(master2, validate='key', validatecommand=(limitador, '%P'), textvariable=usuario_excluir,bd=2, font=('Calibri', 15), justify=CENTER)
        ent_usuario2.place(width=392, height=45, x=49, y=150)

        ent_senha3 = Entry(master2, validate='key', validatecommand=(limitador, '%P'), textvariable=senha_Del, show='*',bd=2, font=('Calibri', 15), justify=CENTER)
        ent_senha3.place(width=392, height=45, x=49, y=256)

        # botão

        excluir = Button(master2, text='Excluir', bd=2, font=('Calibri', 15), justify=CENTER, command=deletar)
        excluir.place(width=141, height=47, x=175, y=361)

        master2.mainloop()

    def tela_cadastro():
        global master1
        master1 = Toplevel()
        master1.title('Tela de cadastro')
        master1.geometry('490x560+610+153')
        master1.resizable(width=False, height=False)
        img2 = PhotoImage(file='Imagens\\cadastro.png')
        fundo2 = Label(master1, image=img2)
        fundo2.pack()

        # caixas de entrada

        global usuario_cad, ent_usuario1, ent_senha1, ent_senha2

        limitador = master1.register(func=limitar_tamanho)

        usuario_cad = StringVar()
        ent_usuario1 = Entry(master1, validate='key', validatecommand=(limitador, '%P'), textvariable=usuario_cad, bd=2,font=('Calibri', 15), justify=CENTER)
        ent_usuario1.place(width=392, height=45, x=49, y=112)

        ent_senha1 = Entry(master1, validate='key', validatecommand=(limitador, '%P'), textvariable=senha_cad, show='*',bd=2, font=('Calibri', 15), justify=CENTER)
        ent_senha1.place(width=392, height=45, x=49, y=212)

        ent_senha2 = Entry(master1, validate='key', validatecommand=(limitador, '%P'), textvariable=senha_cad2,show='*', bd=2, font=('Calibri', 15), justify=CENTER)
        ent_senha2.place(width=392, height=45, x=49, y=315)

        # botão

        cadastrar = Button(master1, text='Cadastrar', bd=2, font=('Calibri', 15), justify=CENTER, command=registrar)
        cadastrar.place(width=141, height=47, x=175, y=405)

        master1.mainloop()

    def tela_principal():
        global master, img1
        master = Tk()
        master.title("Login")
        master.geometry('490x560+610+153')
        master.resizable(width=False, height=False)
        img1 = PhotoImage(file="Imagens\\fundo.png")
        fundo = Label(master, image=img1)
        fundo.pack()

        # senhas das 3 telas

        global senha_log, senha_cad, senha_cad2, senha_Del

        senha_log = StringVar()
        senha_cad = StringVar()
        senha_cad2 = StringVar()
        senha_Del = StringVar()

        # caixas de entrada

        limitador = master.register(func=limitar_tamanho)

        global usuario_login
        usuario_login = StringVar()
        ent_usuario = Entry(master, validate='key', validatecommand=(limitador, '%P'), textvariable=usuario_login, bd=2,font=('Calibri', 15), justify=CENTER)
        ent_usuario.place(width=392, height=45, x=49, y=128)

        ent_senha = Entry(master, validate='key', validatecommand=(limitador, '%P'), textvariable=senha_log, show='*', bd=2, font=('Calibri', 15), justify=CENTER)
        ent_senha.place(width=392, height=45, x=49, y=258)

        # botões

        entrar = Button(master, text='Entrar', bd=2, font=('Calibri', 15), justify=CENTER, command=login)
        entrar.place(width=141, height=47, x=66, y=362)

        entra_cadastro = Button(master, text='Cadastrar-se', bd=2, font=('Calibri', 15), justify=CENTER,command=tela_cadastro)
        entra_cadastro.place(width=141, height=47, x=278, y=362)

        entra_excluir = Button(master, text='Excluir Conta', bd=2, font=('Calibri', 15), justify=CENTER,command=excluirConta)
        entra_excluir.place(width=141, height=47, x=175, y=450)

        master.mainloop()

    tela_principal()
    con.close()
    return login_success  # Retorna se login foi bem-sucedido

login_success = False
global pega_id
pega_id = None

pont = 0

if __name__ == "__main__":
    menu()