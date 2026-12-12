#Grupo: Alzeni, Brendo, Emmely, Emanuelly e Mario

usuarios_cadastrados = []
usuario_logado = {}
lista_sorvete = []

cardapio = {
    "Chocolate": 5.00,
    "Morango": 10.00,
    "Creme": 3.00
}

tamanhos = {
    "1": {"nome": "pequeno", "adicional": 0.00},
    "2": {"nome": "médio", "adicional": 5.00},
    "3": {"nome": "grande", "adicional": 10.00}
}

arquivo = open("usuarios.txt", "a", encoding="utf-8")
arquivo.close()

arquivo = open("usuarios.txt", "r", encoding="utf-8")
for linha in arquivo:
    dados = linha.strip().split(";")
    if len(dados) == 4:
        usuarios_cadastrados.append({
            "nome": dados[0],
            "cpf": dados[1],
            "senha": dados[2],
            "data_de_nascimento": dados[3]
        })
arquivo.close()

def salvar_usuarios():
    arquivo = open("usuarios.txt", "w", encoding="utf-8")
    for u in usuarios_cadastrados:
        linha = u["nome"] + ";" + u["cpf"] + ";" + u["senha"] + ";" + u["data_de_nascimento"] + "\n"
        arquivo.write(linha)
    arquivo.close()


print("bem-vindo a sorveteria ")
print("1- faça seu cadastro")
print("2- fazer o login")
print("3- entrar com a conta do gmail")

while True:
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite seu nome: ")
        cpf = input("Digite seu CPF: ")
        senha = input("Digite sua senha: ")
        data_de_nascimento = input("Digite sua data de nascimento (dd/mm/aaaa): ")

        usuario_logado = {
            "nome": nome,
            "cpf": cpf,
            "senha": senha,
            "data_de_nascimento": data_de_nascimento
        }
        usuarios_cadastrados.append(usuario_logado)
        salvar_usuarios()
        print("Cadastro realizado e salvo com sucesso! Nome:", nome)
        break

    elif opcao == "2":
        login_cpf = input("Digite seu CPF: ")
        login_senha = input("Digite sua senha: ")
        achou = False

        for u in usuarios_cadastrados:
            if login_cpf == u["cpf"] and login_senha == u["senha"]:
                usuario_logado = u
                achou = True
                break

        if achou == True:
            print("Login realizado com sucesso! Bem-vindo(a),", usuario_logado["nome"])
            break
        else:
            print("CPF ou senha incorretos. Tente novamente.")

    elif opcao == "3":
        gmail = input("Digite seu e-mail do Gmail: ")
        senha_gmail = input("Digite sua senha do Gmail: ")
        print("Login com Gmail realizado com sucesso! E-mail:", gmail)
        break

    else:
        print("Opção inválida. Tente novamente.")


while True:
    print("\n==== Menu de Sorvetes ====")
    print("1- fazer o sorvete")
    print("2- cardapio de sorvetes")
    print("3- mostrar a sacola")
    print("4- finalizar pedido")
    print("5- exibir usuários cadastrados (Read)")
    print("6- editar/atualizar meu cadastro (Update)")
    print("7- excluir meu cadastro (Delete)")

    opcao_sorvete = input("Escolha uma opção: ")

    if opcao_sorvete == "1":
        print("\n====sabores de sorvetes ====")
        for chave, valor in cardapio.items():
            print(f"{chave} - R${valor:.2f}")

        sabor = input("Escolha o sabor do sorvete: ")
        if sabor in cardapio:
            preco_base = cardapio[sabor]

            print("\n====tamanhos de sorvetes ====")
            for chave, valor in tamanhos.items():
                print(f"{chave}- {valor['nome']} (+R${valor['adicional']:.2f})")

            op_tamanho = input("Digite o número do tamanho desejado: ")

            if op_tamanho in tamanhos:
                tamanho_nome = tamanhos[op_tamanho]['nome']
                preco_final = preco_base + tamanhos[op_tamanho]['adicional']

                lista_sorvete.append({
                    "sabor": sabor,
                    "tamanho": tamanho_nome,
                    "preco": preco_final
                })
                print("Sorvete adicionado à sacola!")
            else:
                print("Tamanho inválido!")
        else:
            print("Sabor inválido!")

    elif opcao_sorvete == "2":
        print("\n--- Cardápio de Sabores ---")
        for chave, preco in cardapio.items():
            print(f"{chave} - R${preco:.2f}")

    elif opcao_sorvete == "3":
        print("\nAbrindo a sacola...")
        if len(lista_sorvete) == 0:
            print("Não tem nada na sacola")
        else:
            total = 0
            for i, sorvete in enumerate(lista_sorvete):
                sabor_item = sorvete['sabor']
                tamanho_item = sorvete['tamanho']
                preco_item = sorvete['preco']
                total += preco_item
                print(f"{i + 1}- Sabor: {sabor_item}, Tamanho: {tamanho_item}, Preço: R${preco_item:.2f}")
            print(f"Total: R${total:.2f}")

    elif opcao_sorvete == "4":
        print("\nFinalizando pedido...")
        if len(lista_sorvete) == 0:
            print("Não tem nada na sacola")
        else:
            total = 0
            for i, sorvete in enumerate(lista_sorvete):
                sabor_item = sorvete['sabor']
                tamanho_item = sorvete['tamanho']
                preco_item = sorvete['preco']
                total += preco_item
                print(f"{i + 1}- Sabor: {sabor_item}, Tamanho: {tamanho_item}, Preço: R${preco_item:.2f}")
            print(f"Total a pagar: R${total:.2f}")

            print("\n Escolha a forma de pagamento:")
            print("1- Dinheiro")
            print("2- Pix")

            forma_pagamento = input("Escolha a forma de pagamento: ")

            if forma_pagamento == "1":
                print("Pagamento em dinheiro selecionado.")
                valor_pago = float(input("Digite o valor pago: R$"))
                if valor_pago >= total:
                    troco = valor_pago - total
                    print(f"Pagamento realizado com sucesso! Troco: R${troco:.2f}")
                    lista_sorvete.clear()
                    break
                else:
                    print("Valor insuficiente. Pagamento não realizado.")

            elif forma_pagamento == "2":
                print("\n[pix]")
                chave_pix = "sorveteriavbm@pix.com"
                print(f"Chave PIX: {chave_pix}")
                print("Pagamento via Pix realizado com sucesso!")
                lista_sorvete.clear()
                break

    elif opcao_sorvete == "5":
        print("\n--- Usuários Cadastrados ---")
        if len(usuarios_cadastrados) == 0:
            print("Nenhum usuário cadastrado.")
        else:
            for u in usuarios_cadastrados:
                print("Nome:", u["nome"], "| CPF:", u["cpf"], "| Nascimento:", u["data_de_nascimento"])

    elif opcao_sorvete == "6":
        if usuario_logado == {}:
            print("Você entrou com Gmail, não há cadastro local para editar.")
        else:
            print("\n--- Atualizar Cadastro ---")
            usuario_logado["nome"] = input("Digite o novo nome: ")
            usuario_logado["senha"] = input("Digite a nova senha: ")
            usuario_logado["data_de_nascimento"] = input("Digite a nova data de nascimento (dd/mm/aaaa): ")
            salvar_usuarios()
            print("Cadastro atualizado e salvo no arquivo com sucesso!")

    elif opcao_sorvete == "7":
        if usuario_logado == {}:
            print("Você entrou com Gmail, não há cadastro local para excluir.")
        else:
            confirmar = input("Tem certeza que deseja excluir sua conta? (s/n): ")
            if confirmar == "s":
                usuarios_cadastrados.remove(usuario_logado)
                salvar_usuarios()
                print("Cadastro excluído com sucesso! Encerrando sistema...")
                break