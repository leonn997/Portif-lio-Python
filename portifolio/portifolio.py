# Portfólio de projetos em Python
# Feito por: Leonardo Bazarin Junior
# Data: 2025

# ---------------- Projeto 1: To-Do List ----------------
minhas_tarefas = []

def lista_de_tarefas():
    while True:
        print("\n📝 Minha To-Do List")
        print("1 - Adicionar tarefa")
        print("2 - Mostrar tarefas")
        print("3 - Remover tarefa")
        print("4 - Voltar ao menu principal")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            tarefa = input("Digite sua tarefa: ")
            minhas_tarefas.append(tarefa)
            print("✅ Tarefa adicionada!")
        elif escolha == "2":
            if len(minhas_tarefas) == 0:
                print("Nenhuma tarefa cadastrada ainda.")
            else:
                print("\nTarefas cadastradas:")
                for i, t in enumerate(minhas_tarefas, 1):
                    print(f"{i}. {t}")
        elif escolha == "3":
            if len(minhas_tarefas) == 0:
                print("Não há tarefas para remover.")
            else:
                for i, t in enumerate(minhas_tarefas, 1):
                    print(f"{i}. {t}")
                num = int(input("Digite o número da tarefa que quer apagar: "))
                if 0 < num <= len(minhas_tarefas):
                    tarefa_removida = minhas_tarefas.pop(num-1)
                    print(f"❌ Tarefa '{tarefa_removida}' removida!")
                else:
                    print("Número inválido.")
        elif escolha == "4":
            break
        else:
            print("Opção inválida. Tente de novo!")

# ---------------- Projeto 2: Finanças Pessoais ----------------
minhas_transacoes = []

def financas_pessoais():
    while True:
        print("\n💰 Meu Controle Financeiro")
        print("1 - Adicionar transação")
        print("2 - Ver transações")
        print("3 - Ver saldo")
        print("4 - Voltar ao menu")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            descricao = input("Descrição da transação: ")
            valor = float(input("Valor (use negativo para saída): "))
            minhas_transacoes.append({"descricao": descricao, "valor": valor})
            print("✅ Transação adicionada!")
        elif escolha == "2":
            if len(minhas_transacoes) == 0:
                print("Nenhuma transação cadastrada.")
            else:
                print("\nTransações:")
                for i, t in enumerate(minhas_transacoes, 1):
                    print(f"{i}. {t['descricao']} - R$ {t['valor']:.2f}")
        elif escolha == "3":
            saldo = sum(t["valor"] for t in minhas_transacoes)
            print(f"💵 Saldo atual: R$ {saldo:.2f}")
        elif escolha == "4":
            break
        else:
            print("Opção inválida. Tente novamente.")

# ---------------- Projeto 3: Calculadora Simples ----------------
def calculadora():
    while True:
        print("\n🧮 Calculadora básica")
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("5 - Voltar ao menu")
        escolha = input("Escolha uma opção: ")

        if escolha in ["1", "2", "3", "4"]:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))

            if escolha == "1":
                print(f"Resultado: {num1 + num2}")
            elif escolha == "2":
                print(f"Resultado: {num1 - num2}")
            elif escolha == "3":
                print(f"Resultado: {num1 * num2}")
            elif escolha == "4":
                if num2 != 0:
                    print(f"Resultado: {num1 / num2}")
                else:
                    print("❌ Não dá para dividir por zero!")
        elif escolha == "5":
            break
        else:
            print("Opção inválida. Tente de novo.")

# ---------------- Projeto 4: Jogo da Adivinhação ----------------
import random

def jogo_adivinhacao():
    print("\n🎲 Jogo da Adivinhação")
    numero_secreto = random.randint(1, 20)
    tentativas = 0

    while True:
        palpite = input("Tente adivinhar o número entre 1 e 20 (ou digite 'sair' para voltar): ")
        if palpite.lower() == "sair":
            break
        palpite = int(palpite)
        tentativas += 1

        if palpite == numero_secreto:
            print(f"🎉 Parabéns! Você acertou em {tentativas} tentativas.")
            break
        elif palpite < numero_secreto:
            print("⬆ Muito baixo! Tente novamente.")
        else:
            print("⬇ Muito alto! Tente novamente.")

# ---------------- Projeto 5: Mini Quiz ----------------
def mini_quiz():
    print("\n📝 Mini Quiz de Conhecimentos")
    perguntas = [
        {"pergunta": "Qual a capital do Brasil?", "resposta": "Brasília"},
        {"pergunta": "2 + 2 =", "resposta": "4"},
        {"pergunta": "Qual a linguagem que estamos usando?", "resposta": "Python"}
    ]
    pontos = 0

    for p in perguntas:
        resp = input(p["pergunta"] + " ")
        if resp.strip().lower() == p["resposta"].lower():
            print("✅ Correto!")
            pontos += 1
        else:
            print(f"❌ Errado! Resposta certa: {p['resposta']}")

    print(f"\nVocê acertou {pontos} de {len(perguntas)} perguntas.")

# ---------------- Projeto 6: Cadastro de Contatos ----------------
contatos = []

def cadastro_contatos():
    while True:
        print("\n📇 Cadastro de Contatos")
        print("1 - Adicionar contato")
        print("2 - Ver contatos")
        print("3 - Voltar ao menu")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            contatos.append({"nome": nome, "telefone": telefone})
            print(f"✅ Contato {nome} adicionado!")
        elif escolha == "2":
            if len(contatos) == 0:
                print("Nenhum contato cadastrado.")
            else:
                print("\nContatos:")
                for c in contatos:
                    print(f"{c['nome']} - {c['telefone']}")
        elif escolha == "3":
            break
        else:
            print("Opção inválida. Tente novamente.")

# ---------------- Menu Principal ----------------
def menu_principal():
    while True:
        print("\n📂 Meu Portfólio Python")
        print("1 - To-Do List")
        print("2 - Finanças Pessoais")
        print("3 - Calculadora Simples")
        print("4 - Jogo da Adivinhação")
        print("5 - Mini Quiz")
        print("6 - Cadastro de Contatos")
        print("7 - Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            lista_de_tarefas()
        elif escolha == "2":
            financas_pessoais()
        elif escolha == "3":
            calculadora()
        elif escolha == "4":
            jogo_adivinhacao()
        elif escolha == "5":
            mini_quiz()
        elif escolha == "6":
            cadastro_contatos()
        elif escolha == "7":
            print("👋 Obrigado por visitar meu portfólio! Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Rodando o portfólio
menu_principal()
