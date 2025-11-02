import mysql.connector
import os

def conectar_bd():
    try:
        con = mysql.connector.connect(
            host='localhost', database='sa', user='root', password=os.getenv('DATABASE_PASSWORD')
        )
        return con
    except mysql.connector.Error as err:
        print(f"Erro ao conectar ao BD: {err}")
        return None

def obter_jogadores(con):
    cursor = None
    try:
        cursor = con.cursor()
        cursor.execute('SELECT * FROM jogadores')
        return cursor.fetchall()
    except mysql.connector.Error as err:
        print(f"Erro ao obter jogadores: {err}")
        return []
    finally:
        if cursor:
            cursor.close()

def inserir_jogador(con, usuario, senha):
    try:
        cursor = con.cursor()
        cursor.execute('INSERT INTO jogadores (usuario, senha) VALUES (%s, %s)', (usuario.lower(), senha))
        con.commit()
        return True
    except mysql.connector.Error as err:
        print(f"Erro ao inserir jogador: {err}")
        return False
    finally:
        cursor.close()

def deletar_jogador(con, id_del):
    try:
        cursor = con.cursor()
        cursor.execute("DELETE FROM jogadores WHERE id = %s", (id_del,))
        con.commit()
        return True
    except mysql.connector.Error as err:
        print(f"Erro ao deletar jogador: {err}")
        return False
    finally:
        cursor.close()

def atualizar_pontuacao(con, id, pontuacao):
    try:
        cursor = con.cursor()
        cursor.execute("UPDATE jogadores SET pontuacao = %s WHERE id = %s", (pontuacao, id))
        con.commit()
        return True
    except mysql.connector.Error as err:
        print(f"Erro ao atualizar pontuação: {err}")
        return False
    finally:
        cursor.close()

def inicializar_pontuacoes_nulas(con):
    try:
        cursor = con.cursor()
        cursor.execute('UPDATE jogadores SET pontuacao = 0 WHERE pontuacao IS NULL')
        con.commit()
        return True
    except mysql.connector.Error as err:
        print(f"Erro ao inicializar pontuações: {err}")
        return False
    finally:
        cursor.close()