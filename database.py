import mysql.connector
import os

def conectar_bd():
    return mysql.connector.connect(
        host='localhost', database='sa', user='root', password=os.getenv('DATABASE_PASSWORD')
    )

def obter_jogadores(cursor):
    cursor.execute('SELECT * FROM jogadores')
    return cursor.fetchall()

def inserir_jogador(cursor, usuario, senha):
    cursor.execute('INSERT INTO jogadores (usuario, senha) VALUES (%s, %s)', (usuario.lower(), senha))

def deletar_jogador(cursor, id_del):
    cursor.execute("DELETE FROM jogadores WHERE id = %s", (id_del,))

def atualizar_pontuacao(cursor, id, pontuacao):
    cursor.execute("UPDATE jogadores SET pontuacao = %s WHERE id = %s", (pontuacao, id))