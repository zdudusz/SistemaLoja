import os
import time
import json
from datetime import datetime

# ============================
#      FUNÇÕES AUXILIARES DE ID
# ============================

def gerar_id_cliente(dados):
    """
    Gera um novo IdCliente baseado no maior IdCliente já existente.
    Clientes antigos sem IdCliente são ignorados no cálculo.
    """
    clientes = dados.get("Clientes", [])
    if not clientes:
        return 1
    max_id = 0
    for c in clientes:
        cid = c.get("IdCliente")
        if isinstance(cid, int) and cid > max_id:
            max_id = cid
    return max_id + 1

# ============================
#      FUNÇÕES DE CLIENTES
# ============================

# REMOVER CLIENTE
def removerCliente():
    with open("jsontest", "r") as arq:
        dados = json.load(arq)

    clientes = dados["Clientes"]
    nome_remover = input("Digite o nome do cliente a ser removido: ")

    removeu = False

    for cliente in clientes:
        if cliente["Nome"].lower().strip() == nome_remover.lower().strip():
            clientes.remove(cliente)
            removeu = True
            break

    with open("jsontest", "w") as arq:
        json.dump(dados, arq, indent=4)

    return removeu

# ADD CLIENTES
def add_cliente():
    limpa_tela()
    with open("jsontest","r") as f:
        dados = json.load(f)
        clientes = dados["Clientes"]
        while True:
            nome = input("Nome do Cliente: ")
            if nome.replace(" ","").isalpha():
                break
            else:
                print("Digite apenas letras!")
                time.sleep(1)
                limpa_tela()
        while True:
            try:
                idade = int(input("Idade do Cliente: "))
                if idade>= 18:
                    break
                else:
                    print("Apenas maiores de idade podem ser cadastrados!")
                    time.sleep(1)
                    limpa_tela()
            except:
                print("Digite apenas numeros")
                time.sleep(1)
                limpa_tela()

        # --------- AQUI IMPEDE CPF DUPLICADO ---------
        while True:                   
            cpf = input("CPF DO CLIENTE (11 DIGITOS): ")
            cpfs_existentes = [c["CPF"] for c in clientes]
            
            if not (cpf.isdigit() and len(cpf) == 11):
                print("Cpf inválido, tente novamente")
                time.sleep(1)
                limpa_tela()
                continue

            if cpf in cpfs_existentes:
                print("Esse CPF já está cadastrado! Tente outro.")
                time.sleep(1.5)
                limpa_tela()
                continue

            print("Cliente adicionado!")
            time.sleep(1)
            break
        # ---------------------------------------------

        novo_cliente = {
            "IdCliente": gerar_id_cliente(dados),
            "Nome":nome,
            "Idade": idade,
            "CPF": cpf
        }      
        clientes.append(novo_cliente)
    with open("jsontest","w") as f:
        json.dump(dados,f,indent=4)

# ATUALIZAR CLIENTE
def at_cliente():
    try:
        cliente_escolhido_para_atualizar = int(input("Digite o ID do cliente que vai ser atualizado: "))
    except:
        print("ID INVALIDO")
        time.sleep(1)
        return
    with open("jsontest","r") as a:
        dados = json.load(a)
        clientes = dados["Clientes"]
        verificador = False
    for cliente in clientes:
        if cliente["IdCliente"] == cliente_escolhido_para_atualizar:
            verificador = True
    if verificador == True:
            print("Cliente encontrado")
            time.sleep(0.3)
    else:
            print("Cliente não encontrado")
            time.sleep(0.3)
    if verificador == True:
        limpa_tela()
        select_att = input("1 - Nome\n2 - Idade\n3 - Cpf\nque você quer atualizar no cliente: ")
        limpa_tela()
        if select_att == "1":
            with open("jsontest","r") as a:
                dados = json.load(a)
                clientes = dados["Clientes"]
                while True:
                    nome_novo = input("Qual será o nome atualizado: ")
                    if nome_novo.replace(" ","").isalpha():
                        break
                    else:
                        print("Nome invalido")
                        time.sleep(1)
                for cliente in clientes:
                    if cliente["IdCliente"] == cliente_escolhido_para_atualizar:
                        cliente["Nome"] = nome_novo
                with open("jsontest","w") as arq:
                    json.dump(dados,arq,indent=4)
        elif select_att == "2":
            while True:
                try:
                    idade_nova = int(input("Coloque a idade atualizada: "))
                    if idade_nova>=18:
                        for cliente in clientes:
                            if cliente_escolhido_para_atualizar == cliente["IdCliente"]:
                                cliente["Idade"] = idade_nova  
                        with open("jsontest","w") as sv:
                            json.dump(dados,sv,indent=4)
                            break
                    else:
                        print("Deve ser maior de idade")
                        time.sleep(1)
                        limpa_tela()
                except:
                    print("Idade invalida")
                    time.sleep(1)
        elif select_att == "3":
            # --------- AQUI IMPEDE CPF DUPLICADO NA ATUALIZAÇÃO ---------
            while True:
                cpf_novo = (input("Coloque o cpf atualizado: "))
                if not (cpf_novo.isdigit() and len(cpf_novo) == 11):
                    print("Cpf invalido")
                    time.sleep(1)
                    limpa_tela()
                    continue

                # Verifica se já existe esse CPF em outro cliente
                cpf_ja_usado = False
                for c in clientes:
                    if (c["CPF"] == cpf_novo and
                        c["IdCliente"] != cliente_escolhido_para_atualizar):
                        cpf_ja_usado = True
                        break

                if cpf_ja_usado:
                    print("Esse CPF já está cadastrado para outro cliente!")
                    time.sleep(1.5)
                    limpa_tela()
                    continue

                # Se chegou aqui, CPF é válido e não está duplicado
                for cliente in clientes:
                    if cliente_escolhido_para_atualizar == cliente["IdCliente"]:
                        cliente["CPF"] = cpf_novo  
                with open("jsontest","w") as sv:
                    json.dump(dados,sv,indent=4)
                    break
            # ------------------------------------------------------------
        else:
            limpa_tela()
            print("opção invalida!")
            time.sleep(0.4)

# FUNÇÃO LISTAR CLIENTES
def listar_cliente():
    with open("jsontest","r") as arq:
        dados = json.load(arq)
        clientes = dados["Clientes"]
    print("ESSES SÃO OS CLIENTES CADASTRADOS:")
    for cliente in clientes:
        id_cliente = cliente.get("IdCliente", "sem ID")
        print(f'|ID: {id_cliente}\n|NOME: {cliente["Nome"]}\n|IDADE: {cliente["Idade"]}\n|CPF: {cliente["CPF"]}|')
        linha()

# ============================
#     FUNÇÕES DE PRODUTOS
# ============================

# REMOVER PRODUTO
def removerProduto():
    listar_produtos_preco_quantidade()
    with open("jsontest","r") as arq:
        dados = json.load(arq)

    produtos = dados["Produtos"]
    nomeDoProdutoRemovido = input("Digite o nome do produto a ser removido: ")

    removeu = False

    for produto in produtos:
        if produto["Nome"].lower().strip() == nomeDoProdutoRemovido.lower().strip():
            produtos.remove(produto)  
            removeu = True
            break 

    with open("jsontest","w") as arq:
        json.dump(dados, arq, indent=4)

    return removeu

# ADICIONAR PRODUTO
def adicionar_produto():
    with open("jsontest","r") as j:
        dados = json.load(j)
        nome = input("Digite o nome do produto: ")
        if nome.isdigit():
            print("nome do produto não pode conter apenas números!")
            time.sleep(1)
            return
        try:
            while True:
                valor = float(input("Digite o valor do produto(deve ser maior que 0): "))
                if valor > 0:
                    break
        except:
            print("APENAS NUMEROS!")
            print("VOLTANDO PRO MENU...")
            time.sleep(1)
            return
        quantidade = 0
        while quantidade <=5:
            quantidade = int(input("Digite a quantidade do produto: "))
            limpa_tela()
            print('Quantidade do produto deve ser maior que 5: ')
        novo_produto = {
            "Nome": nome,
            "Valor": valor,
            "Quantidade": quantidade
        }
        dados["Produtos"].append(novo_produto)
        with open("jsontest","w") as j:
            json.dump(dados,j,indent=4)
    print("Produto adicionado com sucesso!")
    input("APERTE ENTER PARA CONTINUAR")
#LISTAR PRODUTOS
def listar_produtos_preco_quantidade():
    limpa_tela()
    with open("jsontest","r") as arq:
        arquivos = json.load(arq) 
        produtos = arquivos["Produtos"]
        for produto in produtos:
            print(f"{produto['Nome']} \nR$: {produto['Valor']} \nQuantidade : {produto['Quantidade']}\nValor Total: {produto['Valor']*produto['Quantidade']} R$")
            linha()
        input("APERTE ENTER PARA SEGUIR")

#ATUALIZAR PRODUTOS
def at_produto():
    produto_escolhido_para_atualizar = input("Escolha o nome produto que vai ser atualizado: ")
    with open("jsontest","r") as a:
        dados = json.load(a)
        produtos = dados["Produtos"]
        verificador = False
    for produto in produtos:
        if produto["Nome"].lower().strip() == produto_escolhido_para_atualizar.lower().strip():
            verificador = True
    if verificador == True:
            print("Produto encontrado")
            time.sleep(0.3)
    else:
            print("Produto não encontrado")
            time.sleep(0.3)
    if verificador == True:
        limpa_tela()
        select_att = input("1 - Nome\n2 - Valor\n3 - Quantidade\nO que você quer atualizar no Produto: ")
        limpa_tela()
        if select_att == "1":
            while True:
                nome_novo_produto = input("Qual será o nome atualizado: ")
                if nome_novo_produto.isdigit():
                    print("NOME NÃO PODE CONTER APENAS NUMEROS")
                    time.sleep(1)
                else:
                    print("Produto atualizado!")
                    time.sleep(1)
                    break
            for produto in produtos:
                if produto["Nome"].lower().strip() == produto_escolhido_para_atualizar.lower().strip():
                    produto["Nome"] = nome_novo_produto
            with open("jsontest","w") as arq:
                json.dump(dados,arq,indent=4)
        elif select_att == "3":
            while True:
                try:
                    quantidade_nova = int(input("Coloque a quantidade atualizada: "))
                    if quantidade_nova>5:
                        for produto in produtos:
                            if produto_escolhido_para_atualizar.lower().strip() == produto["Nome"].lower().strip():
                                produto["Quantidade"] = quantidade_nova  
                        with open("jsontest","w") as sv:
                            json.dump(dados,sv,indent=4)
                            break
                    else:
                        print("A quantidade deve ser maior que 5 ")
                        time.sleep(1)
                        limpa_tela()
                except:
                    print("Digite apenas números!")
                    time.sleep(1)
        elif select_att == "2":
            while True:
                try:
                    valor_novo = float(input("Coloque o valor atualizado: "))
                    if valor_novo > 0:
                        for produto in produtos:
                            if produto_escolhido_para_atualizar.lower().strip() == produto["Nome"].lower().strip():
                                produto["Valor"] = valor_novo  
                        with open("jsontest","w") as sv:
                            json.dump(dados,sv,indent=4)
                            break
                    else:
                        print("Valor invalido")
                        time.sleep(1)
                        limpa_tela()
                except:
                    print("Digite apenas números!")
                    time.sleep(1)

# ============================
#        FUNÇÕES DE VENDAS
# ============================

def garantir_chave_vendas(dados):
    if "Vendas" not in dados:
        dados["Vendas"] = []
    return dados["Vendas"]

def buscar_cliente_por_cpf(dados, cpf):
    for c in dados["Clientes"]:
        if c["CPF"] == cpf:
            return c
    return None

def buscar_produto_por_nome(dados, nome):
    for p in dados["Produtos"]:
        if p["Nome"].lower().strip() == nome.lower().strip():
            return p
    return None

def registrar_venda():
    limpa_tela()
    with open("jsontest", "r") as arq:
        dados = json.load(arq)

    vendas = garantir_chave_vendas(dados)

    # Escolher cliente pelo CPF
    listar_cliente()
    cpf_cliente = input("Digite o CPF do cliente que está comprando: ")

    cliente = buscar_cliente_por_cpf(dados, cpf_cliente)
    if not cliente:
        print("Cliente não encontrado. Venda cancelada.")
        time.sleep(2)
        return

    itens = []
    total_venda = 0

    while True:
        limpa_tela()
        listar_produtos_preco_quantidade()
        nome_produto = input("Digite o nome do produto (ou deixe vazio para finalizar): ").strip()
        if nome_produto == "":
            break

        produto = buscar_produto_por_nome(dados, nome_produto)
        if not produto:
            print("Produto não encontrado!")
            time.sleep(1.5)
            continue

        print(f"Estoque atual de {produto['Nome']}: {produto['Quantidade']}")
        try:
            quantidade = int(input("Quantidade desejada: "))
        except:
            print("Quantidade inválida!")
            time.sleep(1.5)
            continue

        if quantidade <= 0:
            print("Quantidade deve ser maior que zero.")
            time.sleep(1.5)
            continue

        if quantidade > produto["Quantidade"]:
            print("Quantidade em estoque insuficiente.")
            time.sleep(1.5)
            continue

        subtotal = quantidade * produto["Valor"]
        produto["Quantidade"] -= quantidade
        item = {
            "Produto": produto["Nome"],
            "Quantidade": quantidade,
            "ValorUnitario": produto["Valor"],
            "Subtotal": subtotal
        }
        itens.append(item)
        total_venda += subtotal

        print(f"Item adicionado! Subtotal: R$ {subtotal:.2f}")
        mais = input("Deseja adicionar outro produto? (s/n): ").lower().strip()
        if mais != "s":
            break

    if not itens:
        print("Nenhum item adicionado. Venda cancelada.")
        time.sleep(2)
        return

    venda = {
        "ClienteCPF": cliente["CPF"],
        "ClienteNome": cliente["Nome"],
        "Itens": itens,
        "Total": total_venda,
        "DataHora": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    vendas.append(venda)

    with open("jsontest", "w") as arq:
        json.dump(dados, arq, indent=4)

    limpa_tela()
    print("VENDA REGISTRADA COM SUCESSO!")
    linha()
    print(f"Cliente: {cliente['Nome']} ({cliente['CPF']})")
    print(f"Data/Hora: {venda['DataHora']}")
    linha()
    for item in itens:
        print(f"{item['Produto']} - Qtd: {item['Quantidade']} - "
              f"Unit: R$ {item['ValorUnitario']:.2f} - Subtotal: R$ {item['Subtotal']:.2f}")
    linha()
    print(f"TOTAL DA VENDA: R$ {total_venda:.2f}")
    linha()
    input("APERTE ENTER PARA CONTINUAR")

def listar_vendas():
    limpa_tela()
    with open("jsontest", "r") as arq:
        dados = json.load(arq)
    vendas = dados.get("Vendas", [])

    if not vendas:
        print("Nenhuma venda registrada.")
        input("APERTE ENTER PARA CONTINUAR")
        return

    print("LISTA DE VENDAS REGISTRADAS:")
    linha()
    for i, venda in enumerate(vendas, start=1):
        print(f"Venda #{i}")
        print(f"Data/Hora: {venda['DataHora']}")
        print(f"Cliente: {venda['ClienteNome']}")
        print("Itens:")
        for item in venda["Itens"]:
            print(f"  - {item['Produto']} | Qtd: {item['Quantidade']} | "
                  f"Unit: R$ {item['ValorUnitario']:.2f} | Subtotal: R$ {item['Subtotal']:.2f}")
        print(f"TOTAL: R$ {venda['Total']:.2f}")
        linha()
    input("APERTE ENTER PARA CONTINUAR")

# ===== CRUD DE VENDAS =====

def listar_vendas_resumido(dados):
    vendas = dados.get("Vendas", [])
    if not vendas:
        print("Nenhuma venda registrada.")
        return False
    print("VENDAS REGISTRADAS:")
    linha()
    for i, venda in enumerate(vendas, start=1):
        print(f"{i} - Data/Hora: {venda['DataHora']} | Cliente: {venda['ClienteNome']} | Total: R$ {venda['Total']:.2f}")
    linha()
    return True

def atualizar_venda():
    limpa_tela()
    with open("jsontest","r") as arq:
        dados = json.load(arq)
    vendas = dados.get("Vendas", [])

    if not listar_vendas_resumido(dados):
        input("APERTE ENTER PARA CONTINUAR")
        return

    try:
        indice = int(input("Digite o número da venda que deseja atualizar: "))
    except:
        print("Valor inválido.")
        time.sleep(1.5)
        return

    if indice < 1 or indice > len(vendas):
        print("Venda inválida.")
        time.sleep(1.5)
        return

    venda = vendas[indice - 1]

    limpa_tela()
    print("VENDA SELECIONADA:")
    linha()
    print(f"Data/Hora: {venda['DataHora']}")
    print(f"Cliente: {venda['ClienteNome']} ({venda['ClienteCPF']})")
    print(f"Total: R$ {venda['Total']:.2f}")
    linha()
    print("1 - Alterar cliente da venda")
    print("2 - Alterar data/hora da venda")
    print("3 - Cancelar")
    linha()
    opc = input("Selecione uma opção: ").strip()

    if opc == "1":
        listar_cliente()
        cpf_novo = input("Digite o CPF do novo cliente: ").strip()
        cliente_novo = buscar_cliente_por_cpf(dados, cpf_novo)
        if not cliente_novo:
            print("Cliente não encontrado. Nenhuma alteração feita.")
            time.sleep(1.5)
            return
        venda["ClienteCPF"] = cliente_novo["CPF"]
        venda["ClienteNome"] = cliente_novo["Nome"]
        print("Cliente da venda atualizado com sucesso!")
    elif opc == "2":
        nova_data = input("Digite a nova data/hora (ex: 25/11/2025 14:30:00): ").strip()
        if nova_data:
            venda["DataHora"] = nova_data
            print("Data/Hora atualizada com sucesso!")
        else:
            print("Data/Hora não alterada.")
    else:
        print("Operação cancelada.")
        time.sleep(1.5)
        return

    with open("jsontest","w") as arq:
        json.dump(dados, arq, indent=4)
    time.sleep(1.5)

def remover_venda():
    limpa_tela()
    with open("jsontest","r") as arq:
        dados = json.load(arq)
    vendas = dados.get("Vendas", [])

    if not listar_vendas_resumido(dados):
        input("APERTE ENTER PARA CONTINUAR")
        return

    try:
        indice = int(input("Digite o número da venda que deseja remover: "))
    except:
        print("Valor inválido.")
        time.sleep(1.5)
        return

    if indice < 1 or indice > len(vendas):
        print("Venda inválida.")
        time.sleep(1.5)
        return

    venda = vendas[indice - 1]

    print("Você está prestes a remover a seguinte venda:")
    linha()
    print(f"Data/Hora: {venda['DataHora']}")
    print(f"Cliente: {venda['ClienteNome']} ({venda['ClienteCPF']})")
    print(f"Total: R$ {venda['Total']:.2f}")
    linha()
    confirmar = input("Tem certeza que deseja remover? (s/n): ").lower().strip()
    if confirmar != "s":
        print("Remoção cancelada.")
        time.sleep(1.5)
        return

    # Opcional: devolver estoque (estorno das quantidades)
    for item in venda["Itens"]:
        produto = buscar_produto_por_nome(dados, item["Produto"])
        if produto:
            produto["Quantidade"] += item["Quantidade"]

    vendas.remove(venda)

    with open("jsontest","w") as arq:
        json.dump(dados, arq, indent=4)

    print("Venda removida com sucesso!")
    time.sleep(1.5)

# ============================
#        RELATÓRIOS
# ============================

def menu_relatorios():
    while True:
        limpa_tela()
        print("MENU DE RELATÓRIOS")
        linha()
        print("1 - RELATÓRIO GERAL DE VENDAS")
        print("2 - TOTAL FATURADO")
        print("3 - VENDAS POR CLIENTE (ID)")
        print("4 - VOLTAR AO MENU PRINCIPAL")
        linha()
        opcao = input("SELECIONE UMA OPÇÃO: ")

        if opcao == "1":
            relatorio_geral_vendas()
        elif opcao == "2":
            relatorio_total_faturado()
        elif opcao == "3":
            relatorio_vendas_por_cliente()
        elif opcao == "4":
            break
        else:
            opcao_invalida()

def carregar_vendas():
    with open("jsontest", "r") as arq:
        dados = json.load(arq)
    return dados.get("Vendas", [])

def relatorio_geral_vendas():
    vendas = carregar_vendas()
    limpa_tela()
    if not vendas:
        print("Nenhuma venda registrada.")
        input("APERTE ENTER PARA CONTINUAR")
        return

    print("RELATÓRIO GERAL DE VENDAS")
    linha()
    for venda in vendas:
        print(f"Data/Hora: {venda['DataHora']}")
        print(f"Cliente: {venda['ClienteNome']} (ID: {venda.get('ClienteId')})")
        print("Itens:")
        for item in venda["Itens"]:
            print(f"  - {item['Produto']} | Qtd: {item['Quantidade']} | "
                  f"Unit: R$ {item['ValorUnitario']:.2f} | Subtotal: R$ {item['Subtotal']:.2f}")
        print(f"TOTAL DA VENDA: R$ {venda['Total']:.2f}")
        linha()
    input("APERTE ENTER PARA CONTINUAR")


def relatorio_total_faturado():
    vendas = carregar_vendas()
    limpa_tela()
    if not vendas:
        print("Nenhuma venda registrada.")
        input("APERTE ENTER PARA CONTINUAR")
        return

    total = sum(v["Total"] for v in vendas)
    print("RELATÓRIO DE FATURAMENTO")
    linha()
    print(f"Quantidade de vendas: {len(vendas)}")
    print(f"TOTAL FATURADO: R$ {total:.2f}")
    linha()
    input("APERTE ENTER PARA CONTINUAR")

def relatorio_vendas_por_cliente():
    vendas = carregar_vendas()
    limpa_tela()
    if not vendas:
        print("Nenhuma venda registrada.")
        input("APERTE ENTER PARA CONTINUAR")
        return

    listar_cliente()

    # Lê ID como inteiro
    try:
        id_cliente = int(input("Digite o ID do cliente: ").strip())
    except:
        print("ID inválido!")
        time.sleep(1)
        return

    # Filtra corretamente usando ClienteId
    vendas_cliente = [v for v in vendas if v.get("ClienteId") == id_cliente]

    limpa_tela()
    if not vendas_cliente:
        print("Nenhuma venda encontrada para esse ID.")
        input("APERTE ENTER PARA CONTINUAR")
        return

    print(f"RELATÓRIO DE VENDAS PARA O ID: {id_cliente}")
    linha()

    for venda in vendas_cliente:
        print(f"Data/Hora: {venda['DataHora']}")
        print(f"Cliente: {venda['ClienteNome']}")
        print("Itens:")
        for item in venda["Itens"]:
            print(f"  - {item['Produto']} | Qtd: {item['Quantidade']} | "
                  f"Unit: R$ {item['ValorUnitario']:.2f} | Subtotal: R$ {item['Subtotal']:.2f}")
        print(f"TOTAL DA VENDA: R$ {venda['Total']:.2f}")
        linha()

    input("APERTE ENTER PARA CONTINUAR")


# ============================
#     FUNÇÕES UTILITÁRIAS
# ============================

def linha():
    print("="*40)

def limpa_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def opcao_invalida():
    print('OPÇÃO INVALIDA! TENTE NOVAMENTE')
    time.sleep(1)
    limpa_tela()

# ============================
#        MENU PRINCIPAL
# ============================

while True:
    limpa_tela()
    print('MENU DA LOJA\n')
    linha()
    print('1 - ESTOQUE ')
    linha()
    print('2 - CLIENTES ')
    linha()
    print('3 - VENDAS ')
    linha()
    print('4 - RELATÓRIOS ')
    linha()
    print('5 - SAIR ')
    linha()
    opcao = input('SELECIONE UMA OPÇÃO: ')
    if opcao == '1':
        while True:
            limpa_tela()
            print('MENU DO ESTOQUE ')
            print('1 - ADICIONAR PRODUTO ')
            linha()
            print('2 - REMOVER PRODUTO ')
            linha()
            print('3 - LISTAR PRODUTOS ')
            linha()
            print('4 - ATUALIZAR PRODUTO')
            linha()
            print('5 - VOLTAR PARA O MENU PRINCIPAL')
            linha()
            opcao_do_estoque = input('SELECIONE A OPÇÃO: ')
            if opcao_do_estoque == '1':
                limpa_tela()
                adicionar_produto()
            elif opcao_do_estoque == '2':
                limpa_tela()
                if removerProduto():
                    limpa_tela()
                    linha()
                    print("Produto removido com sucesso!")
                    linha()
                    input("ENTER PARA CONTINUAR")
                else:
                    linha()
                    print("Produto não encontrado ")
                    linha()
                    input("ENTER PARA CONTINUAR")
            elif opcao_do_estoque == '3':
                listar_produtos_preco_quantidade()
            elif opcao_do_estoque == '4':
                listar_produtos_preco_quantidade()
                at_produto()
            elif opcao_do_estoque == '5':
                limpa_tela()
                break
            else:
                opcao_invalida()
    elif opcao == '2':
        while True:
            limpa_tela()
            print('MENU DOS CLIENTES')
            print('1 - CADASTRAR CLIENTE') 
            linha()
            print('2 - REMOVER CLIENTE')
            linha()
            print('3 - LISTAR CLIENTES')
            linha()
            print('4 - ATUALIZAR CLIENTES')
            linha()
            print('5 - VOLTAR PARA O MENU PRINCIPAL')
            linha()
            opcao_menu_cliente = input('SELECIONE A SUA OPÇÃO: ')
            if opcao_menu_cliente == '1':
                add_cliente()
            elif opcao_menu_cliente == '2':
                limpa_tela()
                listar_cliente()
                if removerCliente():
                    print("CLIENTE REMOVIDO COM SUCESSO")
                    time.sleep(2)
                else:
                    print("CLIENTE NÃO FOI ENCONTRADO, TENTE NOVAMENTE")
                    time.sleep(2)
            elif opcao_menu_cliente == '3':
                limpa_tela()
                listar_cliente()
                input("ENTER PARA CONTINUAR")
            elif opcao_menu_cliente == '4':
                limpa_tela()
                listar_cliente()
                at_cliente()
            elif opcao_menu_cliente == '5':
                limpa_tela()
                break
            else:
                opcao_invalida()
    elif opcao == '3':
        # MENU DE VENDAS
        while True:
            limpa_tela()
            print("MENU DE VENDAS")
            linha()
            print("1 - REGISTRAR VENDA")
            print("2 - LISTAR VENDAS")
            print("3 - ATUALIZAR VENDA")
            print("4 - REMOVER VENDA")
            print("5 - VOLTAR AO MENU PRINCIPAL")
            linha()
            opcao_venda = input("SELECIONE UMA OPÇÃO: ")
            if opcao_venda == "1":
                registrar_venda()
            elif opcao_venda == "2":
                listar_vendas()
            elif opcao_venda == "3":
                atualizar_venda()
            elif opcao_venda == "4":
                remover_venda()
            elif opcao_venda == "5":
                break
            else:
                opcao_invalida()
    elif opcao == '4':
        # RELATÓRIOS
        menu_relatorios()
    elif opcao == '5':
        limpa_tela()
        print('SISTEMA FINALIZADO')
        break   
    else:
        opcao_invalida()
