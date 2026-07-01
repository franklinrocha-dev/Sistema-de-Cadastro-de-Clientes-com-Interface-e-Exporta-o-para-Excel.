# 1 - Importar bibliotecas necessárias
# 2 - Criar banco de dados e tabela
# 3 - Criar cadastro de clientes
# 4 - Deletar nomes do campo após serem inseridos
# 5 - Exportar clientes para o Excel
# 6 - Criar o título da janela
# 7 - Criar etiquetas
# 8 - Criar widgets (campos de textos)
# 9 - Criar os botões cadastrar e botão exportar

import tkinter as tk
import sqlite3
import pandas as pd

# Caminho do banco (verifique se este arquivo existe na pasta)
db_path = 'C:/Users/frank/OneDrive/Desktop/python 2026/Banco_de_dados/banco_clientess.db'

# --- FUNÇÕES ---

def cadastrar_cliente():
    conexao = sqlite3.connect(db_path)
    c = conexao.cursor()
    
    c.execute(
        "INSERT INTO clientes VALUES(:nome, :sobrenome, :email, :telefone)",
        {
            'nome': entry_nome.get(),
            'sobrenome': entry_sobrenome.get(),
            'email': entry_email.get(),
            'telefone': entry_telefone.get()
        }
    )
    
    conexao.commit()
    conexao.close()
    
    # Limpar campos
    entry_nome.delete(0, 'end')
    entry_sobrenome.delete(0, 'end')
    entry_email.delete(0, 'end')
    entry_telefone.delete(0, 'end')

def exporta_clientes():
    conexao = sqlite3.connect(db_path)
    
    # Lendo o banco usando pandas (mais simples para exportar para Excel)
    query = "SELECT *, oid FROM clientes"
    df = pd.read_sql_query(query, conexao)
    
    # Exportando
    df.to_excel('banco_clientes.xlsx', index=False)
    
    conexao.close()
    print("Exportação concluída com sucesso!")

# --- INTERFACE GRÁFICA ---

janela = tk.Tk()
janela.title('Ferramenta de cadastro de clientes')

# Etiquetas
tk.Label(janela, text='Nome', width=30).grid(row=0, column=0, padx=10, pady=10)
tk.Label(janela, text='Sobrenome', width=30).grid(row=1, column=0, padx=10, pady=10)
tk.Label(janela, text='E-mail', width=30).grid(row=2, column=0, padx=10, pady=10)
tk.Label(janela, text='Telefone', width=30).grid(row=3, column=0, padx=10, pady=10)

# Campos de texto
entry_nome = tk.Entry(janela, width=30)
entry_nome.grid(row=0, column=1, padx=10, pady=10)

entry_sobrenome = tk.Entry(janela, width=30)
entry_sobrenome.grid(row=1, column=1, padx=10, pady=10)

entry_email = tk.Entry(janela, width=30)
entry_email.grid(row=2, column=1, padx=10, pady=10)

entry_telefone = tk.Entry(janela, width=30)
entry_telefone.grid(row=3, column=1, padx=10, pady=10)

# Botões
tk.Button(janela, text='Cadastrar clientes', command=cadastrar_cliente).grid(row=4, column=0, padx=10, pady=10, columnspan=2, ipadx=80)
tk.Button(janela, text='Exportar Base de clientes', command=exporta_clientes).grid(row=5, column=0, padx=10, pady=10, columnspan=2, ipadx=80)

janela.mainloop()