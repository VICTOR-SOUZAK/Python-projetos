def cadastrar():
    nome = input("Nome: ").strip()
    idade = input("Idade: ").strip()
    email = input("Email: ").strip()

    if not nome or not idade or not email:
        print("Erro: preencha tudo direito.")
        return

    if not idade.isdigit():
        print("Erro: idade tem que ser número.")
        return

    with open("cadastros.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"Nome: {nome} | Idade: {idade} | Email: {email}\n")

    print("Cadastro realizado com sucesso.")


def listar():
    try:
        with open("cadastros.txt", "r", encoding="utf-8") as arquivo:
            print("\n--- CADASTROS ---")
            print(arquivo.read())
    except FileNotFoundError:
        print("Nenhum cadastro encontrado.")


while True:
    print("\n1 - Cadastrar")
    print("2 - Listar cadastros")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        print("Saindo...")
        break
    else:
        print("Opção inválida.")
