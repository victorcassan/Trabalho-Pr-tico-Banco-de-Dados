from UsuarioDAO import UsuarioDAO
from ConteudoDAO import ConteudoDAO
from AvaliacaoDAO import AvaliacaoDAO


class InterfaceGrafica:
    def __init__(self):
        self.usuario_dao = UsuarioDAO()
        self.conteudo_dao = ConteudoDAO()
        self.avaliacao_dao = AvaliacaoDAO()

    # Menu Principal
    def menu_principal(self):
        while True:
            print("==============================")
            print("Sistema de Cadastro")
            print("==============================")
            print("1 - Cadastro de Usuários")
            print("2 - Cadastro de Conteúdos")
            print("3 - Cadastro de Avaliações")
            print("0 - Sair")
            print("==============================")
            opcao = input("Digite uma opção: ").strip()
            if opcao == "1":
                self.menu_cadastro_usuario()
            elif opcao == "2":
                self.menu_cadastro_conteudo()
            elif opcao == "3":
                self.menu_cadastro_avaliacao()
            elif opcao == "0":
                print("Aplicação encerrada")
                break
            else:
                print("Opção inválida")

    # Menu Cadastro Usuário
    def menu_cadastro_usuario(self):
        while True:
            print("==============================")
            print("Cadastro de Usuários")
            print("==============================")
            print("1 - Listar Todos")
            print("2 - Buscar por Login")
            print("3 - Inserir")
            print("4 - Atualizar")
            print("5 - Remover")
            print("0 - Voltar")
            print("==============================")
            opcao = input("Digite uma opção: ").strip()
            if opcao == "1":
                self.listar_todos()
            elif opcao == "2":
                self.buscar()
            elif opcao == "3":
                self.inserir()
            elif opcao == "4":
                self.atualizar()
            elif opcao == "5":
                self.remover()
            elif opcao == "0":
                break
            else:
                print("Opção inválida")

    # Listar todos usuários
    def listar_todos(self):
        usuarios = self.usuario_dao.listar_todos()
        if not usuarios:
            print("Nenhum registro encontrado")
            return
        for u in usuarios:
            print(f"Login = {u.login} | Nome = {u.nome} | Email = {u.email}")

    # Buscar usuário pelo login
    def buscar(self):
        login = input("Digite o login: ").strip()
        u = self.usuario_dao.listar(login)
        if u:
            print(f"Login = {u.login} | Nome = {u.nome} | Email = {u.email}")
        else:
            print("Usuário não encontrado.")

    # Inserir usuário
    def inserir(self):
        login = input("Login: ").strip()
        nome = input("Nome: ").strip()
        email = input("Email: ").strip()
        senha = input("Senha: ").strip()
        sucesso = self.usuario_dao.inserir(login, nome, email, senha)
        print(
            "Registro inserido com sucesso"
            if sucesso
            else "Falha ao inserir registro"
        )

    # Atualizar usuário (identificado pelo login)
    def atualizar(self):
        login = input("Login do usuário a atualizar: ").strip()
        nome = input("Novo Nome: ").strip()
        email = input("Novo Email: ").strip()
        senha = input("Nova Senha: ").strip()
        sucesso = self.usuario_dao.atualizar(nome, email, senha, login)
        print(
            "Registro atualizado com sucesso"
            if sucesso
            else "Falha ao atualizar registro"
        )

    # Remover usuário pelo login
    def remover(self):
        login = input("Login do usuário a remover: ").strip()
        sucesso = self.usuario_dao.remover(login)
        print(
            "Registro removido com sucesso"
            if sucesso
            else "Falha ao remover registro"
        )

    # Menu Cadastro Conteúdo
    def menu_cadastro_conteudo(self):
        while True:
            print("==============================")
            print("Cadastro de Conteúdos")
            print("==============================")
            print("1 - Listar Todos")
            print("2 - Buscar por ID")
            print("3 - Inserir")
            print("4 - Atualizar")
            print("5 - Remover")
            print("0 - Voltar")
            print("==============================")
            opcao = input("Digite uma opção: ").strip()
            if opcao == "1":
                self.listar_conteudos()
            elif opcao == "2":
                self.buscar_conteudo()
            elif opcao == "3":
                self.inserir_conteudo()
            elif opcao == "4":
                self.atualizar_conteudo()
            elif opcao == "5":
                self.remover_conteudo()
            elif opcao == "0":
                break
            else:
                print("Opção inválida")

    # Listar todos conteúdos
    def listar_conteudos(self):
        conteudos = self.conteudo_dao.listar_todos()
        if not conteudos:
            print("Nenhum conteúdo encontrado")
            return
        for c in conteudos:
            print(
                f"ID = {c.id} | Título = {c.titulo} | "
                f"Data = {c.data_lancamento} | Elenco = {c.elenco}"
            )

    # Buscar conteúdo pelo ID
    def buscar_conteudo(self):
        try:
            id_conteudo = int(input("Digite o ID: ").strip())
            c = self.conteudo_dao.listar(id_conteudo)
            if c:
                print(
                    f"ID = {c.id} | Título = {c.titulo} | "
                    f"Data = {c.data_lancamento} | Elenco = {c.elenco}"
                )
            else:
                print("Conteúdo não encontrado.")
        except ValueError:
            print("ID inválido")

    # Inserir conteúdo
    def inserir_conteudo(self):
        titulo = input("Título: ").strip()
        if not titulo:
            print("Título é obrigatório.")
            return
        data_raw = input("Data de lançamento (AAAA-MM-DD, ou vazio): ").strip()
        elenco_raw = input("Elenco (ou vazio): ").strip()

        data_lancamento = data_raw if data_raw else None
        elenco = elenco_raw if elenco_raw else None

        sucesso = self.conteudo_dao.inserir(data_lancamento, titulo, elenco)
        print(
            "Conteúdo inserido com sucesso"
            if sucesso
            else "Falha ao inserir conteúdo"
        )

    # Atualizar conteúdo pelo ID
    def atualizar_conteudo(self):
        try:
            id_conteudo = int(input("ID do conteúdo a atualizar: ").strip())
            titulo = input("Novo Título: ").strip()
            if not titulo:
                print("Título é obrigatório.")
                return
            data_raw = input("Nova Data de lançamento (AAAA-MM-DD, ou vazio): ").strip()
            elenco_raw = input("Novo Elenco (ou vazio): ").strip()

            data_lancamento = data_raw if data_raw else None
            elenco = elenco_raw if elenco_raw else None

            sucesso = self.conteudo_dao.atualizar(
                data_lancamento, titulo, elenco, id_conteudo
            )
            print(
                "Conteúdo atualizado com sucesso"
                if sucesso
                else "Falha ao atualizar conteúdo"
            )
        except ValueError:
            print("ID inválido")

    # Remover conteúdo pelo ID
    def remover_conteudo(self):
        try:
            id_conteudo = int(input("ID do conteúdo a remover: ").strip())
            sucesso = self.conteudo_dao.remover(id_conteudo)
            print(
                "Conteúdo removido com sucesso"
                if sucesso
                else "Falha ao remover conteúdo"
            )
        except ValueError:
            print("ID inválido")

# Menu Cadastro Avaliação
    def menu_cadastro_avaliacao(self):
        while True:
            print("==============================")
            print("Cadastro de Avaliações")
            print("==============================")
            print("1 - Listar Todas")
            print("2 - Buscar por ID")
            print("3 - Inserir")
            print("4 - Atualizar")
            print("5 - Remover")
            print("0 - Voltar")
            print("==============================")
            opcao = input("Digite uma opção: ").strip()
            if opcao == "1":
                self.listar_avaliacoes()
            elif opcao == "2":
                self.buscar_avaliacao()
            elif opcao == "3":
                self.inserir_avaliacao()
            elif opcao == "4":
                self.atualizar_avaliacao()
            elif opcao == "5":
                self.remover_avaliacao()
            elif opcao == "0":
                break
            else:
                print("Opção inválida")

    # Listar todas avaliações
    def listar_avaliacoes(self):
        avaliacoes = self.avaliacao_dao.listar_todas()
        if not avaliacoes:
            print("Nenhuma avaliação encontrada")
            return
        for av in avaliacoes:
            print(
                f"ID = {av.id} | Usuário = {av.login_usuario} | "
                f"Conteúdo ID = {av.id_conteudo} | Nota = {av.nota}"
            )

    # Buscar avaliação pelo ID
    def buscar_avaliacao(self):
        try:
            id_avaliacao = int(input("Digite o ID: ").strip())
            av = self.avaliacao_dao.listar(id_avaliacao)
            if av:
                print(
                    f"ID = {av.id} | Usuário = {av.login_usuario} | "
                    f"Conteúdo ID = {av.id_conteudo} | Nota = {av.nota}"
                )
            else:
                print("Avaliação não encontrada.")
        except ValueError:
            print("ID inválido")

    # Inserir avaliação
    def inserir_avaliacao(self):
        try:
            login_usuario = input("Login do usuário: ").strip()
            id_conteudo = int(input("ID do conteúdo: ").strip())
            nota = int(input("Nota (1 a 5): ").strip())

            if not login_usuario:
                print("Login do usuário é obrigatório.")
                return
            if not (1 <= nota <= 5):
                print("A nota deve estar entre 1 e 5.")
                return

            sucesso = self.avaliacao_dao.inserir(login_usuario, id_conteudo, nota)
            print(
                "Avaliação inserida com sucesso"
                if sucesso
                else "Falha ao inserir avaliação"
            )
        except ValueError:
            print("ID do conteúdo e nota devem ser números inteiros.")

    # Atualizar avaliação pelo ID
    def atualizar_avaliacao(self):
        try:
            id_avaliacao = int(input("ID da avaliação a atualizar: ").strip())
            login_usuario = input("Login do usuário: ").strip()
            id_conteudo = int(input("ID do conteúdo: ").strip())
            nota = int(input("Nova nota (1 a 5): ").strip())

            if not login_usuario:
                print("Login do usuário é obrigatório.")
                return
            if not (1 <= nota <= 5):
                print("A nota deve estar entre 1 e 5.")
                return

            sucesso = self.avaliacao_dao.atualizar(
                login_usuario, id_conteudo, nota, id_avaliacao
            )
            print(
                "Avaliação atualizada com sucesso"
                if sucesso
                else "Falha ao atualizar avaliação"
            )
        except ValueError:
            print("Valores numéricos inválidos.")

    # Remover avaliação pelo ID
    def remover_avaliacao(self):
        try:
            id_avaliacao = int(input("ID da avaliação a remover: ").strip())
            sucesso = self.avaliacao_dao.remover(id_avaliacao)
            print(
                "Avaliação removida com sucesso"
                if sucesso
                else "Falha ao remover avaliação"
            )
        except ValueError:
            print("ID inválido")


if __name__ == "__main__":
    gui = InterfaceGrafica()
    gui.menu_principal()