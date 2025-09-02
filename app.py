from MODELOS.aluno import Aluno
from MODELOS.arvore import Arvore

def menu():
    
    print(20 * "=-")
    print("|     SISTEMA DE CADASTRO DE ALUNOS!   |")
    print(20 * "=-")

    print("\n\n********* DIGITE A SUA OPÇÃO **********")    
    print("0- SAIR DO SISTEMA")
    print("1- ADICIONAR ALUNO")
    print("2- LISTAR ALUNOS")
    print("3- BUSCAR ALUNO")

    opcao = int(input("DIGITE SUA OPÇÃO:"))

    return opcao

def add_infoalunos(raiz):
    
    
    print("COLOQUE AS INFORMAÇÕES DO ALUNO:")

    nome = input("COLOQUE O NOME DO ALUNO: ")

   
    while True:
        try:
            idade = int(input("COLOQUE A IDADE DO ALUNO: "))
            if idade <= 0:
                raise ValueError("Idade deve ser maior que 0.")
            break
        except ValueError as e:
            print(f"⚠️ {e} Tente novamente.\n")

   
    while True:
        try:
            matricula = int(input("COLOQUE A MATRÍCULA DO ALUNO: "))
            aluno = Arvore.buscar(raiz,matricula)

            if aluno is not None:
                raise ValueError("Essa matrícula já está cadastrada")
            if matricula <= 0:
                raise ValueError("Matrícula deve ser um número positivo.")
            break
        except ValueError as e:
            print(f"⚠️ {e} Tente novamente.\n")

    
    while True:
        cpf = input("COLOQUE O CPF DO ALUNO (apenas números): ")
        if cpf.isdigit() and len(cpf) == 11:
            break
        else:
            print("⚠️ CPF inválido! Digite exatamente 11 números.\n")

    
    novo_aluno = Aluno(nome, idade, cpf, matricula)
    return novo_aluno

def sistema():
    arvore = Arvore()
    arvore.carregar()

    while True:
        opcao = menu()

        if opcao == 0:
            print("Salvando a árvore...")
            arvore.salvar()
            print("Saindo do sistema...")
            break

        elif opcao == 1:
            novo_aluno = add_infoalunos(arvore.raiz)
            arvore.adicionar(novo_aluno)
            arvore.salvar_formatado(novo_aluno)

            print("------- ALUNO ADICIONADO COM SUCESSO!!! -------")

        elif opcao == 2:
            arvore.listar()

            print("------- ALUNOS LISTADOS COM SUCESSO!!! -------")

        elif opcao == 3:
            matricula = int(input("Digite a matrícula: "))
            aluno = arvore.buscar(matricula)
            print(aluno if aluno else "Aluno não encontrado")

            print("------- ALUNO ENCONTRADO COM SUCESSO!!! -------")

        else:
            print("Opção inválida, tente novamente.")

def adicionar_arquivo(novo_aluno):

    with open("arquivo.txt", "a") as arquivo:
        
        arquivo.write(f"NOME DO ALUNO: {novo_aluno._nome}\n")
        arquivo.write(f"IDADE DO ALUNO: {novo_aluno._idade}\n")
        arquivo.write(f"CPF DO ALUNO: {novo_aluno._cpf}\n")
        arquivo.write(f"MATRICULA DO ALUNO: {novo_aluno._matricula}\n\n")

def lendo_lista():

    with open("arquivo.txt", "r") as arquivo:
        print(arquivo.read())



sistema()
