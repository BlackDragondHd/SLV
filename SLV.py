class Livro:
    def __init__(self, titulo, autor, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.quantidade = quantidade

    def emprestar(self):
        if self.quantidade > 0:
            self.quantidade -= 1
            return True
        return False

    def devolver(self):
        self.quantidade += 1


class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.livros_emprestados = []
        self.limite = 0

    def pode_emprestar(self):
        return len(self.livros_emprestados) < self.limite


class Aluno(Usuario):
    def __init__(self, nome):
        super().__init__(nome)
        self.limite = 3


class Funcionario(Usuario):
    def __init__(self, nome):
        super().__init__(nome)
        self.limite = 5


class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = []

    # Cadastro de livro
    def cadastrar_livro(self, titulo, autor, quantidade):
        livro = Livro(titulo, autor, quantidade)
        self.livros.append(livro)
        print("Livro cadastrado com sucesso!")

    # Cadastro de usuário
    def cadastrar_usuario(self, tipo, nome):
        if tipo.lower() == "aluno":
            usuario = Aluno(nome)
        elif tipo.lower() == "funcionario":
            usuario = Funcionario(nome)
        else:
            print("Tipo de usuário inválido!")
            return

        self.usuarios.append(usuario)
        print("Usuário cadastrado com sucesso!")

    # Buscar livro
    def buscar_livro(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                return livro
        return None

    # Buscar usuário
    def buscar_usuario(self, nome):
        for usuario in self.usuarios:
            if usuario.nome.lower() == nome.lower():
                return usuario
        return None

    # Empréstimo
    def emprestar_livro(self, nome_usuario, titulo_livro):
        usuario = self.buscar_usuario(nome_usuario)
        livro = self.buscar_livro(titulo_livro)

        if not usuario:
            print("Usuário não encontrado.")
            return

        if not livro:
            print("Livro não encontrado.")
            return

        if not usuario.pode_emprestar():
            print("Limite de empréstimos atingido.")
            return

        if livro.emprestar():
            usuario.livros_emprestados.append(livro)
            print("Empréstimo realizado com sucesso!")
        else:
            print("Não há exemplares disponíveis.")

    # Devolução
    def devolver_livro(self, nome_usuario, titulo_livro):
        usuario = self.buscar_usuario(nome_usuario)

        if not usuario:
            print("Usuário não encontrado.")
            return

        for livro in usuario.livros_emprestados:
            if livro.titulo.lower() == titulo_livro.lower():
                livro.devolver()
                usuario.livros_emprestados.remove(livro)
                print("Livro devolvido com sucesso!")
                return

        print("Este usuário não possui este livro.")

    # Listar disponíveis
    def listar_livros_disponiveis(self):
        print("\n=== LIVROS DISPONÍVEIS ===")
        encontrou = False

        for livro in self.livros:
            if livro.quantidade > 0:
                print(f"{livro.titulo} - {livro.autor} | Exemplares: {livro.quantidade}")
                encontrou = True

        if not encontrou:
            print("Nenhum livro disponível.")

    # Listar emprestados
    def listar_livros_emprestados(self):
        print("\n=== LIVROS EMPRESTADOS ===")
        encontrou = False

        for usuario in self.usuarios:
            if usuario.livros_emprestados:
                print(f"\n{usuario.nome}:")
                for livro in usuario.livros_emprestados:
                    print(f"- {livro.titulo}")
                encontrou = True

        if not encontrou:
            print("Nenhum livro emprestado.")


# ---------------- MENU ---------------- #

biblioteca = Biblioteca()

while True:
    print("\n====== BIBLIOTECA ======")
    print("1 - Cadastrar Livro")
    print("2 - Cadastrar Usuário")
    print("3 - Realizar Empréstimo")
    print("4 - Registrar Devolução")
    print("5 - Listar Livros Disponíveis")
    print("6 - Listar Livros Emprestados")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        titulo = input("Título: ")
        autor = input("Autor: ")
        quantidade = int(input("Quantidade: "))
        biblioteca.cadastrar_livro(titulo, autor, quantidade)

    elif opcao == "2":
        tipo = input("Tipo (Aluno/Funcionario): ")
        nome = input("Nome: ")
        biblioteca.cadastrar_usuario(tipo, nome)

    elif opcao == "3":
        usuario = input("Nome do usuário: ")
        livro = input("Título do livro: ")
        biblioteca.emprestar_livro(usuario, livro)

    elif opcao == "4":
        usuario = input("Nome do usuário: ")
        livro = input("Título do livro: ")
        biblioteca.devolver_livro(usuario, livro)

    elif opcao == "5":
        biblioteca.listar_livros_disponiveis()

    elif opcao == "6":
        biblioteca.listar_livros_emprestados()

    elif opcao == "0":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")
