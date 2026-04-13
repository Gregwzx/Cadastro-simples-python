usuario = {}

def cadastro():
    print("\n=== CADASTRO ===")
    email = input("Digite seu email: ")
    senha = input("Digite sua senha: ")

    usuario["email"] = email
    usuario["senha"] = senha

    print("Cadastro realizado com sucesso!\n")


def login():
    print("\n=== LOGIN ===")

    tentativas = 0

    while tentativas < 3:
        email = input("Digite seu email: ")
        senha = input("Digite sua senha: ")

        if email == usuario.get("email") and senha == usuario.get("senha"):
            print("\nLogin realizado com sucesso!")
            return
        else:
            tentativas += 1
            print(f"Email ou senha incorretos. Tentativas: {tentativas}/3\n")

    print("Acesso bloqueado. Muitas tentativas.\n")


def menu():
    while True:
        print("=== MENU ===")
        print("1 - Cadastrar")
        print("2 - Login")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastro()
        elif opcao == "2":
            if not usuario:
                print("Nenhum usuário cadastrado!\n")
            else:
                login()
        elif opcao == "3":
            print("Saindo...")
            break
        else:
            print("Opção inválida!\n")


menu()
