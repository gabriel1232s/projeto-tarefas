
tarefas = []

def adicionar_tarefa():
    nome = input("Qual o nome da tarefa que deseja adicionar à lista? ")
    descricao = input("Digite a descrição da tarefa: ")
    prioridade = int(input("Digite a prioridade dessa tarefa (1 - máxima, 2 - média, 3 - mínima): "))
    categoria = input("Digite a categoria dessa tarefa: ")
    
    nova_tarefa = {
        'nome': nome,
        'descricao': descricao,
        'prioridade': prioridade,
        'categoria': categoria,
        'concluido': False
    }
    tarefas.append(nova_tarefa)
    print("✅ Tarefa adicionada com sucesso!\n")


def listar_tarefas():
    if not tarefas:
        print("📭 Nenhuma tarefa cadastrada.\n")
        return

    print("\n📋 Tarefas:")
    for idx, tarefa in enumerate(tarefas, start=1):
        status = "✅ Concluída" if tarefa['concluido'] else "⏳ Pendente"
        print(f"{idx}. {tarefa['nome']} - {tarefa['descricao']} | Prioridade: {tarefa['prioridade']} | Categoria: {tarefa['categoria']} | Status: {status}")
    print()


def marcar_tarefa_como_concluida():
    listar_tarefas()
    nome = input("Digite o nome exato da tarefa que foi concluída: ")

    for tarefa in tarefas:
        if tarefa['nome'].lower() == nome.lower():
            tarefa['concluido'] = True
            print("✅ Tarefa marcada como concluída!\n")
            return

    print("❌ Tarefa não encontrada.\n")


def exibir_tarefas_por_prioridade():
    prioridade = int(input("Digite a prioridade para filtrar (1 - máxima, 2 - média, 3 - mínima): "))
    encontradas = False
    print(f"\n📌 Tarefas com prioridade {prioridade}:")
    for tarefa in tarefas:
        if tarefa['prioridade'] == prioridade:
            encontradas = True
            status = "✅" if tarefa['concluido'] else "⏳"
            print(f"{status} {tarefa['nome']} - {tarefa['descricao']} ({tarefa['categoria']})")
    if not encontradas:
        print("Nenhuma tarefa encontrada com essa prioridade.")
    print()


def exibir_tarefas_por_categoria():
    categoria = input("Digite a categoria para filtrar: ").lower()
    encontradas = False
    print(f"\n📂 Tarefas da categoria '{categoria}':")
    for tarefa in tarefas:
        if tarefa['categoria'].lower() == categoria:
            encontradas = True
            status = "✅" if tarefa['concluido'] else "⏳"
            print(f"{status} {tarefa['nome']} - {tarefa['descricao']} (Prioridade {tarefa['prioridade']})")
    if not encontradas:
        print("Nenhuma tarefa encontrada nessa categoria.")
    print()


def menu():
    while True:
        print("==== MENU ====")
        print("1. Adicionar tarefa")
        print("2. Listar todas as tarefas")
        print("3. Marcar tarefa como concluída")
        print("4. Exibir tarefas por prioridade")
        print("5. Exibir tarefas por categoria")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            marcar_tarefa_como_concluida()
        elif opcao == "4":
            exibir_tarefas_por_prioridade()
        elif opcao == "5":
            exibir_tarefas_por_categoria()
        elif opcao == "0":
            print("👋 Encerrando o programa...")
            break
        else:
            print("❌ Opção inválida. Tente novamente.\n")


# Início do programa
menu()

    

    













