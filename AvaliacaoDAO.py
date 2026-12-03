import os
os.environ["PGCLIENTENCODING"] = "WIN1252"

import psycopg2
from Avaliacao import Avaliacao


class AvaliacaoDAO:
    def conectar(self):
        conn = psycopg2.connect(
            user="postgres",
            password="paocombatata",
            host="localhost",
            port="5432",
            database="boysLove"
        )
        conn.set_client_encoding("WIN1252")
        return conn

    # Cria objeto Avaliacao a partir de (id, login_usuario, id_conteudo, nota)
    def criar_avaliacao(self, linha):
        return Avaliacao(
            id=linha[0],
            login_usuario=linha[1],
            id_conteudo=linha[2],
            nota=linha[3]
        )

    def listar_todas(self):
        resultado = []
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT id, login_usuario, id_conteudo, nota
                        FROM public.avaliacao
                        ORDER BY id
                        """
                    )
                    for linha in cursor.fetchall():
                        resultado.append(self.criar_avaliacao(linha))
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao listar avaliações (mensagem do banco): {texto}")
        except Exception as erro:
            print(f"Erro ao listar avaliações: {erro}")
        return resultado

    def listar(self, id):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        SELECT id, login_usuario, id_conteudo, nota
                        FROM public.avaliacao
                        WHERE id = %s
                        """,
                        (id,)
                    )
                    linha = cursor.fetchone()
                    if linha:
                        return self.criar_avaliacao(linha)
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao buscar avaliação (mensagem do banco): {texto}")
        except Exception as erro:
            print(f"Erro ao buscar avaliação: {erro}")
        return None

    # id é GENERATED ALWAYS, então não entra no INSERT
    def inserir(self, login_usuario, id_conteudo, nota):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO public.avaliacao (login_usuario, id_conteudo, nota)
                        VALUES (%s, %s, %s)
                        """,
                        (login_usuario, id_conteudo, nota)
                    )
                    return cursor.rowcount == 1
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao inserir avaliação (mensagem do banco): {texto}")
            return False
        except Exception as erro:
            print(f"Erro ao inserir avaliação: {erro}")
            return False

    def atualizar(self, login_usuario, id_conteudo, nota, id):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        UPDATE public.avaliacao
                        SET login_usuario = %s, id_conteudo = %s, nota = %s
                        WHERE id = %s
                        """,
                        (login_usuario, id_conteudo, nota, id)
                    )
                    return cursor.rowcount == 1
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao atualizar avaliação (mensagem do banco): {texto}")
            return False
        except Exception as erro:
            print(f"Erro ao atualizar avaliação: {erro}")
            return False

    def remover(self, id):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM public.avaliacao WHERE id = %s",
                        (id,)
                    )
                    return cursor.rowcount == 1
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao remover avaliação (mensagem do banco): {texto}")
            return False
        except Exception as erro:
            print(f"Erro ao remover avaliação: {erro}")
            return False