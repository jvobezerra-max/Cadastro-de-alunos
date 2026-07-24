import os  # Importando o módulo OS
from colorama import Fore, Style, init  # Importando o módulo colorama

init(autoreset=True)  # Inicializando o colorama


def Menu(): #Função Menu
    while True: #Definindo um loop pro menu
        print(Fore.BLUE + "Seja bem-vindo ao sistema de cadastro de alunos!")
        print(Fore.CYAN + "SISTEMA DE CADASTRO DE ALUNOS")
        print(Fore.MAGENTA + "|｡◕‿◕｡|📚​")
        print(Fore.GREEN + "1 - Cadastrar aluno")
        print(Fore.BLUE + "2 - Listar alunos")
        print(Fore.YELLOW + "3 - Alterar aluno")
        print(Fore.RED + "4 - Excluir aluno")
        print(Fore.BLACK + "0 - Sair")

        try:
            escolha = int(input("Escolha uma opção: ").strip()) #Escolha do usuário

            if 0 <= escolha <= 4: #Não deixa o usuário digitar numeros que não estão entre 0 e 4
                return escolha 
            else:
                print(Fore.RED + "Opção inválida! ❌​") 

        except ValueError:
            print(Fore.RED + "Digite apenas números.") #Não deixa o usuário digitar letras ou caracteres especiais


def cadastrar_aluno(): #Função cadastrar aluno
    print(Fore.CYAN + "CADASTRO DE ALUNO")
    print(Fore.MAGENTA + "Informe os dados do aluno.")

    while True:
        nome = input("Digite o nome do aluno: ").strip() #Solicita o nome do aluno e remove espaços no inicio e no fim

        if nome == "": #Não deixa ser um nome vazio
            print(Fore.RED + "Nome inválido ❌​. Preencha corretamente.")
            continue #Continua o loop caso seja inválido

        invalido = False #Variável para verificar se o nome é inválido, ela começa como falsa até que se prove o contrário

        for char in nome:
            if char.isdigit() or (not char.isalnum() and char != " "): #Verifica se o nome contém caracteres inválidos
                invalido = True #Marca o nome como inválido
                break #Sai do loop caso encontre um caractere inválido

        if invalido:
            print(Fore.RED + "Nome inválido ❌​. Preencha corretamente.")
            continue #Se for inválido, continua o loop até ser válido

        break #Sai do loop caso o nome seja válido

    while True:
        try:
            nota = input("Digite a nota do aluno: ").strip() #Solicita a nota do aluno e remove espaços no inicio e fim
            nota = nota.replace(",", ".") #Deixa que o usuário digite a nota com vírgula ou ponto
            nota = float(nota) #Converte a nota pra float

            if nota < 0 or nota > 10: #Não deixa o usuário digitar notas menores que 0 ou maiores que 10
                print(Fore.RED + "Nota inválida ❌​. Preencha corretamente.") #Se for inválida, continua o loop até ser válida
                continue #Continua o loop caso seja inválido

            break #Sai do loop caso a nota seja válida

        except ValueError: #Se o usuário digitar letras ou carcteres especiais, o programa vai mostrar mensagem de erro e continuar o loop
            print(Fore.RED + "Nota inválida ❌​. Preencha corretamente.")

    with open("alunos.txt", "a", encoding="utf-8") as arquivo: #Abre o arquivo alunos.txt no modo de escrita, caso não exista, ele cria um novo arquivo. encoding="utf-8" é usado pra evitar problemas com acentuação
        arquivo.write(f"{nome},{nota}\n") #Escreve o nome e a nota do aluno no arquivo, separados por vírgula e adiciona uma nova linha no final

    print(Fore.GREEN + "Aluno cadastrado com sucesso!✅​") #Sucesso ao cadastrar aluno


def listar_alunos(): #Função listar alunos
    print(Fore.CYAN + "LISTA DE ALUNOS") 

    if not os.path.exists("alunos.txt"): #Verifica se o arquivo txt existe, caso não exista, ele mostra erro
        print(Fore.RED + "Nenhum aluno cadastrado.")
        return

    with open("alunos.txt", "r", encoding="utf-8") as arquivo: #Abre o arquivo alunos.txt no modo leitura - read
        alunos = arquivo.readlines() #Lê todas as linhas do arquivo e armazena na variável alunos

    if not alunos: #Se não houver alunos cadastrados, ele mostra erro
        print(Fore.RED + "Nenhum aluno cadastrado.")
        return

    for aluno in alunos: #Para cada aluno em alunos
        nome, nota = aluno.strip().split(",") #Separa o nome do aluno e a nota
        nota = float(nota) #Converte a nota para número decimal

        if nota >= 6: #Se for maior ou igual a 6, é aprovado
            situacao = "Aprovado ✅​"
            cor = Fore.GREEN #Deixa a mensagem verde
        else:
            situacao = "Reprovado❌​" #Se for menor que 6, tá reprovado
            cor = Fore.RED #Deixa a mensagem vermelha

        print(f"{Fore.MAGENTA}Aluno: {nome} | Nota: {nota:.1f} | {cor}Situação: {situacao}") #Mostra os dados do aluno


def alterar_aluno(): #Função alterar aluno
    print(Fore.CYAN + "ALTERAR ALUNO") 

    if not os.path.exists("alunos.txt"): #Se não houver o arquivo, mostra mensagem de erro
        print(Fore.RED + "Nenhum aluno cadastrado.")
        return

    with open("alunos.txt", "r", encoding="utf-8") as arquivo: #Abre o arquivo pra leitura
        alunos = arquivo.readlines() #Lê os alunos cadastrados e armazena em uma lista

    if not alunos: #Se não achar alunos, mostra nenhum aluno cadastrado
        print(Fore.RED + "Nenhum aluno cadastrado.")
        return

    print(Fore.YELLOW + "\nAlunos cadastrados:") #Mostra os alunos cadastrados

    for aluno in alunos:
        nome, nota = aluno.strip().split(",") #Separa o nome e a nota do aluno
        print(Fore.GREEN + f"Aluno: {nome} | Nota: {nota}") 

    while True:
        alteracao = input("\nDigite o nome do aluno que deseja alterar: ").strip() #Pede o nome pro usuário de quem deseja alterar

        if alteracao == "": #Se for vázio, dá erro
            print(Fore.RED + "Nome inválido.❌​")
            continue

        encontrado = False #Variável para encontrar, começa como falsa até que se mostre verdadeira

        for aluno in alunos:
            nome, nota = aluno.strip().split(",")

            if nome.lower() == alteracao.lower(): #Compara o nome ignorando letras maiúsculas e minúsculas
                encontrado = True 
                break

        if encontrado: #Se encontrar, quebra o loop
            break

        print(Fore.RED + "Aluno não encontrado.")

    while True:
        nome = input("Digite o novo nome: ").strip() #Pede um novo nome 

        if nome == "": #Não deixa ser vázio
            print(Fore.RED + "Nome inválido.❌​") 
            continue #Continua o loop

        invalido = False #Variável que verifica se o novo nome possui caracteres inválidos

        for char in nome:
            if char.isdigit() or (not char.isalnum() and char != " "): #Verifica se o novo nome contém caracteres inválidos
                invalido = True
                break

        if invalido:
            print(Fore.RED + "Nome inválido.❌​")
            continue

        break

    while True:
        try:
            nova_nota = input("Digite a nova nota: ").strip() #Solicita a nova nota do aluno
            nova_nota = float(nova_nota.replace(",", ".")) #Converte a nova nota para float e deixa usarem vírgula

            if nova_nota < 0 or nova_nota > 10: #Não deixa o usuário digitar notas menores que 0 ou maiores que 10
                print(Fore.RED + "Nota inválida.❌​")
                continue

            break

        except ValueError: #Impede que o programa pare caso o usuário digite um valor inválido
            print(Fore.RED + "Nota inválida.❌​")

    for i in range(len(alunos)): #Percorre a lista de alunos para encontrar o aluno que será alterado
        nome_antigo, nota = alunos[i].strip().split(",")

        if nome_antigo.lower() == alteracao.lower(): #Verifica se encontrou o aluno escolhido
            alunos[i] = f"{nome},{nova_nota}\n" #Substitui os dados antigos pelos novos
            break

    with open("alunos.txt", "w", encoding="utf-8") as arquivo: #Abre o arquivo para reescrever os dados atualizados
        for aluno in alunos:
            arquivo.write(aluno)

    print(Fore.GREEN + "Aluno alterado com sucesso! ✅​")


def excluir_aluno(): #Função para excluir aluno
    print(Fore.CYAN + "EXCLUIR ALUNO")

    if not os.path.exists("alunos.txt"): #Verifica se o arquivo existe
        print(Fore.RED + "Nenhum aluno cadastrado.")
        return

    with open("alunos.txt", "r", encoding="utf-8") as arquivo: #Abre o arquivo para leitura
        alunos = arquivo.readlines() #Lê os alunos cadastrados

    if not alunos: #Verifica se existem alunos cadastrados
        print(Fore.RED + "Nenhum aluno cadastrado.")
        return

    print(Fore.YELLOW + "\nAlunos cadastrados:")

    for aluno in alunos:
        nome, nota = aluno.strip().split(",") #Separa o nome e a nota do aluno
        print(Fore.GREEN + f"Aluno: {nome} | Nota: {nota}")

    excluir = input(Fore.MAGENTA +"\nDigite o nome do aluno que deseja excluir: ").strip() #Pede o nome do aluno que será excluído

    if excluir == "": #Não deixa o nome ser vazio
        print(Fore.RED + "Nome inválido.❌​")
        return

    nova_lista = [] #Cria uma lista para armazenar os alunos que não serão excluídos
    encontrado = False #Verifica se o aluno foi encontrado

    for aluno in alunos:
        nome, nota = aluno.strip().split(",")

        if nome.lower() == excluir.lower(): #Verifica se o nome corresponde ao aluno escolhido
            encontrado = True
        else:
            nova_lista.append(aluno) #Mantém na lista os alunos que não serão excluídos

    if encontrado:
        with open("alunos.txt", "w", encoding="utf-8") as arquivo: #Reescreve o arquivo sem o aluno excluído
            for aluno in nova_lista:
                arquivo.write(aluno)

        print(Fore.GREEN + "Aluno excluído com sucesso!✅​")

    else:
        print(Fore.RED + "Aluno não encontrado.")


def sair(): #Função para encerrar o sistema
    print(Fore.MAGENTA + "Saindo do sistema...")


while True: #Mantém o sistema funcionando até o usuário escolher sair
    opcao = Menu() #Chama o menu e armazena a opção escolhida

    if opcao == 1: #Executa o cadastro de aluno
        cadastrar_aluno()

    elif opcao == 2: #Executa a listagem de alunos
        listar_alunos()

    elif opcao == 3: #Executa a alteração de aluno
        alterar_aluno()

    elif opcao == 4: #Executa a exclusão de aluno
        excluir_aluno()

    elif opcao == 0: #Encerra o programa
        sair()
        break #Interrompe o loop principal