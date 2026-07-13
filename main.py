ARQUIVO = "tarefas.txt"


def carregar():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return [linha.strip() for linha in arquivo]
    except FileNotFoundError:
        return []


def salvar(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for tarefa in lista:
            arquivo.write(tarefa + "\n")


def listar(lista):
    if not lista:
        print("\nNenhuma tarefa cadastrada.")
        return

    print("\n=== TAREFAS ===")
    for i, tarefa in enumerate(lista, start=1):
        print(f"{i}. {tarefa}")


tarefas = carregar()

while True:

    print("\n==== MENU ====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Excluir tarefa")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Digite a tarefa: ")
        tarefas.append("[ ] " + nome)
        salvar(tarefas)

    elif opcao == "2":
        listar(tarefas)

    elif opcao == "3":
        listar(tarefas)

        try:
            numero = int(input("Número da tarefa: ")) - 1
            tarefas[numero] = tarefas[numero].replace("[ ]", "[X]")
            salvar(tarefas)
        except:
            print("Opção inválida.")

    elif opcao == "4":
        listar(tarefas)

        try:
            numero = int(input("Número da tarefa: ")) - 1
            tarefas.pop(numero)
            salvar(tarefas)
        except:
            print("Opção inválida.")

    elif opcao == "5":
        print("Programa encerrado.")
        break

    else:
        print("Escolha inválida.")