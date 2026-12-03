import os
os.environ["PGCLIENTENCODING"] = "WIN1252"

import psycopg2
from Conteudo import Conteudo

class ConteudoDAO:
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

    # Cria objeto Conteudo a partir de (id, data_lancamento, titulo, elenco)
    def criar_conteudo(self, linha):
        return Conteudo(
            id=linha[0],
            data_lancamento=linha[1],
            titulo=linha[2],
            elenco=linha[3]
        )

    def listar_todos(self):
        resultado = []
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "SELECT id, data_lancamento, titulo, elenco FROM public.conteudo ORDER BY id"
                    )
                    for linha in cursor.fetchall():
                        resultado.append(self.criar_conteudo(linha))
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao listar conteúdos (mensagem do banco): {texto}")
        except Exception as erro:
            print(f"Erro ao listar conteúdos: {erro}")
        return resultado

    def listar(self, id):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "SELECT id, data_lancamento, titulo, elenco FROM public.conteudo WHERE id = %s",
                        (id,)
                    )
                    linha = cursor.fetchone()
                    if linha:
                        return self.criar_conteudo(linha)
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao buscar conteúdo (mensagem do banco): {texto}")
        except Exception as erro:
            print(f"Erro ao buscar conteúdo: {erro}")
        return None

    # id é GENERATED ALWAYS, então não entra no INSERT
    def inserir(self, data_lancamento, titulo, elenco):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO public.conteudo (data_lancamento, titulo, elenco)
                        VALUES (%s, %s, %s)
                        """,
                        (data_lancamento, titulo, elenco)
                    )
                    return cursor.rowcount == 1
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao inserir conteúdo (mensagem do banco): {texto}")
            return False
        except Exception as erro:
            print(f"Erro ao inserir conteúdo: {erro}")
            return False

    def atualizar(self, data_lancamento, titulo, elenco, id):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        UPDATE public.conteudo
                        SET data_lancamento = %s, titulo = %s, elenco = %s
                        WHERE id = %s
                        """,
                        (data_lancamento, titulo, elenco, id)
                    )
                    return cursor.rowcount == 1
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao atualizar conteúdo (mensagem do banco): {texto}")
            return False
        except Exception as erro:
            print(f"Erro ao atualizar conteúdo: {erro}")
            return False

    def remover(self, id):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM public.conteudo WHERE id = %s",
                        (id,)
                    )
                    return cursor.rowcount == 1
        except UnicodeDecodeError as erro:
            texto = erro.object.decode("cp1252", errors="replace")
            print(f"Erro ao remover conteúdo (mensagem do banco): {texto}")
            return False
        except Exception as erro:
            print(f"Erro ao remover conteúdo: {erro}")
            return False