# plataforma_educacional.py

class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.cursos_matriculados = {}

    def inscrever_curso(self, curso):
        if curso.nome not in self.cursos_matriculados:
            self.cursos_matriculados[curso.nome] = 0  # progresso inicial
            print(f"{self.nome} foi inscrito no curso {curso.nome}.")
        else:
            print("Você já está inscrito nesse curso.")

    def mostrar_progresso(self):
        print(f"\nProgresso de {self.nome}:")
        for curso, progresso in self.cursos_matriculados.items():
            print(f"- {curso}: {progresso}%")


class Curso:
    def __init__(self, nome, descricao):
        self.nome = nome
        self.descricao = descricao


class PlataformaEducacional:
    def __init__(self):
        self.usuarios = {}
        self.cursos = [
            Curso("Python Básico", "Aprenda os fundamentos de Python."),
            Curso("Introdução à IA", "Entenda os conceitos básicos de Inteligência Artificial."),
            Curso("Lógica de Programação", "Construa seu raciocínio lógico com exercícios.")
        ]
        self.usuario_atual = None

    def cadastrar_usuario(self):
        nome = input("Nome: ")
        email = input("Email: ")
        senha = input("Senha: ")
        if email in self.usuarios:
            print("Usuário já cadastrado!")
        else:
            self.usuarios[email] = Usuario(nome, email, senha)
            print("Cadastro realizado com sucesso!")

    def login(self):
        email = input("Email: ")
        senha = input("Senha: ")
        usuario = self.usuarios.get(email)
        if usuario and usuario.senha == senha:
            self.usuario_atual = usuario
            print(f"Bem-vindo, {usuario.nome}!")
        else:
            print("Email ou senha inválidos.")

    def listar_cursos(self):
        print("\nCursos disponíveis:")
        for i, curso in enumerate(self.cursos, 1):
            print(f"{i}. {curso.nome} - {curso.descricao}")

    def inscrever_em_curso(self):
        self.listar_cursos()
        try:
            escolha = int(input("Digite o número do curso que deseja se inscrever: ")) - 1
            if 0 <= escolha < len(self.cursos):
                curso = self.cursos[escolha]
                self.usuario_atual.inscrever_curso(curso)
            else:
                print("Escolha inválida.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

    def menu_usuario(self):
        while True:
            print("\n1. Ver cursos disponíveis")
            print("2. Inscrever-se em um curso")
            print("3. Ver meu progresso")
            print("4. Sair")
            opcao = input("Escolha uma opção: ")
            if opcao == "1":
                self.listar_cursos()
            elif opcao == "2":
                self.inscrever_em_curso()
            elif opcao == "3":
                self.usuario_atual.mostrar_progresso()
            elif opcao == "4":
                print("Saindo...")
                self.usuario_atual = None
                break
            else:
                print("Opção inválida!")

    def run(self):
        while True:
            print("\n--- Plataforma Educacional ---")
            print("1. Cadastrar")
            print("2. Login")
            print("3. Sair")
            escolha = input("Escolha uma opção: ")
            if escolha == "1":
                self.cadastrar_usuario()
            elif escolha == "2":
                self.login()
                if self.usuario_atual:
                    self.menu_usuario()
            elif escolha == "3":
                print("Até logo!")
                break
            else:
                print("Opção inválida!")


# Executar o programa
if __name__ == "__main__":
    plataforma = PlataformaEducacional()
    plataforma.run()