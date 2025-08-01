tarefas = []

def adicionar_tarefas():
    nome_da_tarefa = input('qual o nome da tarefa que deseja adicionar a lista')
    descricao = input('digite a descricao da tarefa')
    prioridade = int(input('digite a prioridade dessa tarefa(1 -para maxima 2 - media e 3 - minima )'))
    categoria = input('digite a categoria que é essa tarefa')
    nova_tarefa = {'nome': nome_da_tarefa, 
                   'descricao': descricao,
                   'categoria': categoria,
                   'prioridade': prioridade,
                   'concluido': False}
    tarefas.append(nova_tarefa)

def listar_tarefas():
    for dicionario in tarefas:
        for chave,valor in dicionario.items():
            print(f'{chave} - {valor}')

def marcar_tarefas():
    listar_tarefas()
    concluido = int(input('digite se ja concluio alguma tarefa 1 para sim e 2 para nao'))
    if concluido == 1:
        tarefa_concluida = input('digite a tarefa em que concluio')
    for tarefa in tarefas:
        
        if tarefas['nome'] == tarefa_concluida:
            tarefas['concluido'] = True
            print('tarefa marcada como concluida')
        else:
            print('tarefa nao encontrada')
    else:
        tarefas['concluido'] = False
        print('tarefa nao concluida')
def exibir_tarefas():
    


    
















































