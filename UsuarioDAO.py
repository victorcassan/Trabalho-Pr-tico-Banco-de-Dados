import psycopg2
from Usuario import Usuario  # Ajuste o nome do módulo/classe se precisar


class UsuarioDAO:
    # Conectar-se ao banco de dados
    def conectar(self):
        conn = psycopg2.connect(
            user="postgres",
            password="paocombatata",
            host="localhost",
            port="5432",
            database="boysLove",
            client_encoding="UTF8",
            options="-c lc_messages=en_US.UTF-8"
    )
        return conn

    # Criar um objeto Usuario a partir da linha retornada (login, nome, email, senha)
    def criar_usuario(self, linha):
        u = Usuario()
        u.login = linha[0]
        u.nome = linha[1]
        u.email = linha[2]
        u.senha = linha[3]
        return u

    # Lista todos os usuários
    def listar_todos(self):
        resultado = []
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT login, nome, email, senha FROM public.usuario")
                    for linha in cursor.fetchall():
                        resultado.append(self.criar_usuario(linha))
        except Exception as erro:
            print(f"Erro ao listar usuários: {erro}")
        return resultado

    # Busca um usuário pelo login (chave primária)
    def listar(self, login):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "SELECT login, nome, email, senha FROM public.usuario WHERE login = %s",
                        (login,)
                    )
                    linha = cursor.fetchone()
                    if linha:
                        return self.criar_usuario(linha)
        except Exception as erro:
            print(f"Erro ao buscar usuário: {erro}")
        return None

    # Insere um novo usuário (email é obrigatório e único)
    def inserir(self, login, nome, email, senha):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO public.usuario (login, nome, email, senha) VALUES (%s, %s, %s, %s)",
                        (login, nome, email, senha)
                    )
                    return cursor.rowcount == 1
        except Exception as erro:
            print(f"Erro ao inserir usuário: {erro}")
            return False

    # Atualiza nome, email e senha de um usuário existente pelo login
    def atualizar(self, nome, email, senha, login):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "UPDATE public.usuario SET nome = %s, email = %s, senha = %s WHERE login = %s",
                        (nome, email, senha, login)
                    )
                    return cursor.rowcount == 1
        except Exception as erro:
            print(f"Erro ao atualizar usuário: {erro}")
            return False

    # Remove um usuário pelo login
    def remover(self, login):
        try:
            with self.conectar() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM public.usuario WHERE login = %s",
                        (login,)
                    )
                    return cursor.rowcount == 1
        except Exception as erro:
            print(f"Erro ao remover usuário: {erro}")
            return False