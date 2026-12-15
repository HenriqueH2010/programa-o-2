#segundo código

def buscar_aluno(turma, matricula):
    for aluno in turma:
        if aluno["matricula"] == matricula:
            return aluno
    return None
    
    
def exibir_aluno(aluno):
    print(f" Matrícula: {aluno['matricula']}")
    print(f" Nome: {aluno['nome']}")
    print(f" Idade: {aluno['idade']}")
    print(f" Curso: {aluno['curso']}")
    print(f" Módulo: {aluno['modulo']}")
    print(f" Materia: {aluno['materia']}")


def cadastrar_aluno(turma):
        
    print()
    print(" Cadastrar Aluno ")
    
    matricula = input("Matrícula: ").strip()
    
    if buscar_aluno(turma, matricula) is not None:
        print("Essa matrícula já existe! ")
        return
    
    aluno = {
        "matricula": matricula,
        "nome": input("Digite o nome do aluno(a): ").strip(),
        "idade": int(input("Digite a idade do aluno(a): ")),
        "curso": input("Digite o curso do aluno(a): ").strip().upper(),
        "modulo": int(input("Digite o módulo do aluno(a): ")),
        "materia": input("Digite a matéria preferida do aluno(a): ").strip(),
    }

    turma.append(aluno)
    print("Aluno cadastrado!")


def consultar_aluno(turma):
    
    print()
    print(" Consultar Aluno ")

    matricula = input("Digite a matrícula: ").strip()
    aluno = buscar_aluno(turma, matricula)
    
    if aluno is None:
        print(f"Matrícula {matricula} não encontrada.")
    else:
        print("Aluno encontrado:")
        exibir_aluno(aluno)


def atualizar_aluno(turma):
    
    print()
    print(" Atualizar Aluno ")
    
    matricula = input("Digite a matrícula: ").strip()
    
    aluno = buscar_aluno(turma, matricula)
    if aluno is None:
        print(f"Matrícula {matricula} não encontrada.")
        return
    
    print("Dados atuais: ")
    exibir_aluno(aluno)
    
    print("Digite os novos dados: ")
    
    aluno["nome"] = input("Novo nome: ").strip()
    aluno["idade"] = int(input("Nova idade: "))
    aluno["curso"] = input("Novo curso: ").strip().upper()
    aluno["modulo"] = int(input("Novo módulo: "))
    aluno["materia"] = input("Nova matéria preferida: ").strip()

    print("Dados atualizados!")

 
def deletar_aluno(turma):
    
    print()
    print(" Deletar Aluno ")
    
    matricula = input("Digite a matrícula: ").strip()
    
    aluno = buscar_aluno(turma, matricula)
    if aluno is None:
        print(f"Matrícula {matricula} não encontrada.")
        return
    
    exibir_aluno(aluno)
    confirmacao = input("Confirma a exclusão? (Sim/Não): ").strip().upper()
    
    if confirmacao == "SIM":
        turma.remove(aluno)
        print("Aluno excluido.")
    
    else:
        print("Exclusão cancelada.")
        
    
def listar_aluno(turma):
    
    print()
    print(" Listar Alunos ")
    
    if not turma:
        print("A turma esta vazia.")
        return
    
    print("Ordenar por: ")
    print(" 1 - Nome")
    print(" 2 - Idade")
    print(" 3 - Módulo")
    
    opcao = input("Opção: ").strip()
    
    chaves = {"1": "nome", "2": "idade", "3": "modulo"}
    chave = chaves.get(opcao)
    
    if chave is None:
        print("Opção inválida.")
        return
    
    if chave == "nome":
        ordenada = sorted(turma, key=lambda a: a["nome"].lower())
    
    else:
        ordenada = sorted(turma, key=lambda a: a[chave])
    
    print(f"{len(ordenada)} aluno, ordenados por {chave}:")
    for aluno in ordenada:
        exibir_aluno(aluno)
    
    
def resumo_aluno(turma):
    
    print()
    print(" Resumo dos Alunos ")
    
    if not turma:
        print("A turma esta vazia.")
        return
    
    media = sum(a["idade"] for a in turma) / len(turma)
    
    mais_novo = min(turma, key=lambda a: a["idade"])
    
    mais_velho = max(turma, key=lambda a: a["idade"])
    
    por_modulo = {m: 0 for m in range(1, 9)}
    for aluno in turma:
        por_modulo[aluno["modulo"]] += 1
        
    print(f"Total de alunos: {len(turma)}")
    print(f"Média de idade: {media:.1f} anos")
    print(f"Mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")
    print("Alunos por módulo:")
    
    for modulo, quantidade in por_modulo.items():
        print(f"  Módulo {modulo}: {quantidade}")
    
    

print(" Jorge ")

def menu():

    print()
    print(" MENU ")
    
    print("1 | Cadastrar ")
    print("2 | Consultar ")
    print("3 | Atualizar ")
    print("4 | Deletar ")
    print("5 | Listar ")
    print("6 | Resumir ")
    print("0 | Sair")
    
    
def main():
    
    turma = []
    acoes = {
        "1": cadastrar_aluno,
        "2": consultar_aluno,
        "3": atualizar_aluno,
        "4": deletar_aluno,
        "5": listar_aluno, 
        "6": resumo_aluno,
    }
    
    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            print("Programa encerrado.")
            break
        
        acao = acoes.get(opcao)
       
        if acao is None:
            print("Opção inválida.")
            
        else:
            acao(turma)
            
            
if _name_ == "_main_":
    main()