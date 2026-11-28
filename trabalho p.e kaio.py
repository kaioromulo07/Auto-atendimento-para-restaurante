# =============================================================================
#  SISTEMA INTEGRADO DE ATENDIMENTO PARA RESTAURANTES
# =============================================================================


# -----------------------------------------------------------------------------
#  1. DADOS DO SISTEMA
# -----------------------------------------------------------------------------

# Cardápio: (nome, preço em R$, tempo de preparo em minutos)
cardapio = [
    ("Hambúrguer",     25.00, 15),
    ("Pizza",          40.00, 25),
    ("Refrigerante",    6.50,  1),
    ("Suco natural",    8.00,  5),
    ("Sorvete",        12.00,  3),
    ("Palha italiana", 10.00,  5),
]

mesa_maxima        = 20
quantidade_maxima  = 10
status_pedidos     = ["Em espera", "Em preparação", "Concluído"]
formas_pagamento   = ["Dinheiro", "Cartão", "Pix"]
senha_funcionario  = "2107"

pedidos  = []  # cada pedido é um dicionário
chamados = []  # mesas que pediram atendimento


# -----------------------------------------------------------------------------
#  2. MENU PRINCIPAL
# -----------------------------------------------------------------------------
area = "-1"

while area != "0":
    print()
    print("=== MENU PRINCIPAL ===")
    print("1 - Área do cliente | 2 - Área do funcionário | 0 - Encerrar")
    area = input("Opção: ")

    # -------------------------------------------------------------------------
    #  3. ÁREA DO CLIENTE
    # -------------------------------------------------------------------------
    if area == "1":

        # Entrada: número da mesa
        mesa = 0
        while mesa == 0:
            entrada = input(f"Número da mesa (1 a {mesa_maxima}): ")
            try:
                numero = int(entrada)
            except ValueError:
                print("Erro: digite um número inteiro.")
            else:
                if 1 <= numero <= mesa_maxima:
                    mesa = numero
                else:
                    print("Erro: mesa fora do intervalo.")

        print(f"Bem-vindo! Atendimento da mesa {mesa}.")

        opcao = "-1"

        while opcao != "0":
            print()
            print("1 - Ver cardápio | 2 - Fazer pedido | 3 - Ver conta | 4 - Enviar pedido para a cozinha")
            print("5 - Acompanhar pedido | 6 - Chamar funcionário | 7 - Fechar conta | 0 - Voltar")
            opcao = input("Opção: ")

            # --- Ver cardápio ---
            if opcao == "1":
                for i in range(len(cardapio)):
                    nome, preco, minutos = cardapio[i]
                    print(f"{i + 1} - {nome}: R$ {preco:.2f} (preparo: {minutos} min)")

            # --- Fazer pedido ---
            elif opcao == "2":
                continuar = "s"

                while continuar in ("s", "S"):

                    # Entrada: produto
                    entrada = input("Número do produto (veja a opção 1): ")
                    try:
                        produto = int(entrada)
                    except ValueError:
                        print("Erro: digite o número do produto.")
                    else:
                        if produto < 1 or produto > len(cardapio):
                            print("Erro: produto inexistente.")
                        else:

                            # Entrada: quantidade
                            quantidade = 0
                            while quantidade == 0:
                                entrada = input(f"Quantidade (1 a {quantidade_maxima}): ")
                                try:
                                    numero = int(entrada)
                                except ValueError:
                                    print("Erro: digite um número inteiro.")
                                else:
                                    if 1 <= numero <= quantidade_maxima:
                                        quantidade = numero
                                    else:
                                        print("Erro: quantidade fora do limite.")

                            # Processamento: o pedido começa como "não enviado" e "não pago"
                            nome, preco, minutos = cardapio[produto - 1]
                            valor = preco * quantidade
                            pedidos.append({
                                "mesa": mesa,
                                "produto": nome,
                                "quantidade": quantidade,
                                "valor": valor,
                                "tempo": minutos,
                                "status": "Em espera",
                                "enviado": False,
                                "pago": False,
                            })

                            # Saída
                            print(f"Item adicionado: {quantidade} x {nome} = R$ {valor:.2f}")

                    # Pergunta se o cliente quer continuar pedindo
                    continuar = input("Adicionar outro produto? (s/n): ")

                print("Use a opção 4 para enviar o pedido à cozinha.")

            # --- Ver conta ---
            elif opcao == "3":
                total = 0.0
                for pedido in pedidos:
                    if pedido["mesa"] == mesa and not pedido["pago"]:
                        total += pedido["valor"]
                print(f"Conta atual da mesa {mesa}: R$ {total:.2f}")

            # --- Enviar pedido para a cozinha ---
            elif opcao == "4":

                # Processamento: envia só os itens desta mesa que ainda não foram enviados
                itens_enviados = 0
                valor_enviado = 0.0
                tempo_estimado = 0

                for pedido in pedidos:
                    if pedido["mesa"] == mesa and not pedido["enviado"]:
                        pedido["enviado"] = True
                        itens_enviados += 1
                        valor_enviado += pedido["valor"]
                        if pedido["tempo"] > tempo_estimado:
                            tempo_estimado = pedido["tempo"]

                # Saída
                if itens_enviados == 0:
                    print("Não há itens novos para enviar.")
                else:
                    print(f"Pedido recebido! {itens_enviados} item(ns) enviado(s) à cozinha.")
                    print(f"Valor desta etapa: R$ {valor_enviado:.2f}")
                    print(f"Tempo estimado de espera: cerca de {tempo_estimado} minutos.")
                    print("Por favor, aguarde.")

            # --- Acompanhar pedido ---
            elif opcao == "5":
                encontrados = 0
                for pedido in pedidos:
                    if pedido["mesa"] == mesa and pedido["enviado"]:
                        encontrados += 1
                        print(f"{pedido['quantidade']} x {pedido['produto']} - {pedido['status']}")
                if encontrados == 0:
                    print("Nenhum pedido enviado ainda.")

            # --- Chamar funcionário ---
            elif opcao == "6":
                if mesa in chamados:
                    print("Você já chamou um funcionário. Aguarde.")
                else:
                    chamados.append(mesa)
                    print("Funcionário chamado.")

            # --- Fechar conta ---
            elif opcao == "7":

                # Processamento: contar o que está em aberto
                itens_abertos = 0
                pendentes = 0
                total_conta = 0.0

                for pedido in pedidos:
                    if pedido["mesa"] == mesa and not pedido["pago"]:
                        itens_abertos += 1
                        total_conta += pedido["valor"]
                        if not pedido["enviado"]:
                            pendentes += 1

                # Saída e confirmação
                if itens_abertos == 0:
                    print("Não há conta aberta para esta mesa.")
                elif pendentes > 0:
                    print("Envie os itens pendentes (opção 4) antes de fechar a conta.")
                else:
                    print(f"Total da conta: R$ {total_conta:.2f}")
                    print("Forma de pagamento: 1 - Dinheiro | 2 - Cartão | 3 - Pix")

                    try:
                        forma = int(input("Escolha a forma de pagamento: "))
                    except ValueError:
                        forma = 0

                    confirma = input("Confirmar pagamento? (s/n): ")

                    if confirma in ("s", "S") and 1 <= forma <= len(formas_pagamento):
                        for pedido in pedidos:
                            if pedido["mesa"] == mesa and not pedido["pago"]:
                                pedido["pago"] = True
                        print(f"Conta paga em {formas_pagamento[forma - 1]}. Obrigado pela visita!")
                        opcao = "0"  # encerra o atendimento da mesa
                    else:
                        print("Pagamento não confirmado. A conta continua aberta.")

            # --- Voltar ---
            elif opcao == "0":
                print("Voltando ao menu principal.")

            else:
                print("Erro: opção inválida.")

    # -------------------------------------------------------------------------
    #  4. ÁREA DO FUNCIONÁRIO
    # -------------------------------------------------------------------------
    elif area == "2":

        # Autenticação: só entra quem digitar a senha correta
        senha = input("Senha do funcionário: ")
        if senha != senha_funcionario:
            print("Acesso negado. Senha incorreta.")
            continue  # volta ao menu principal

        opcao = "-1"

        while opcao != "0":
            print()
            print("1 - Ver pedidos | 2 - Atualizar status | 3 - Total de vendas | "
                  "4 - Ver chamados | 5 - Atender chamado | 0 - Voltar")
            opcao = input("Opção: ")

            # --- Ver pedidos ---
            if opcao == "1":
                if len(pedidos) == 0:
                    print("Nenhum pedido.")

                for i in range(len(pedidos)):
                    p = pedidos[i]
                    if p["pago"]:
                        situacao = "Conta paga"
                    elif p["enviado"]:
                        situacao = p["status"]
                    else:
                        situacao = "Aguardando envio do cliente"

                    print(f"{i + 1} | Mesa {p['mesa']} | {p['produto']} | "
                          f"Qtd {p['quantidade']} | R$ {p['valor']:.2f} | {situacao}")

            # --- Atualizar status ---
            elif opcao == "2":
                if len(pedidos) == 0:
                    print("Nenhum pedido para atualizar.")
                else:

                    # Entrada: pedido e status
                    try:
                        numero_pedido = int(input("Número do pedido (opção 1): "))
                        numero_status = int(input(
                            "Status: 1 - Em espera, 2 - Em preparação, 3 - Concluído: "))
                    except ValueError:
                        print("Erro: digite apenas números.")
                    else:

                        # Processamento e saída
                        if numero_pedido < 1 or numero_pedido > len(pedidos):
                            print("Erro: pedido inexistente.")
                        elif not pedidos[numero_pedido - 1]["enviado"]:
                            print("Erro: este pedido ainda não foi enviado pelo cliente.")
                        elif numero_status < 1 or numero_status > len(status_pedidos):
                            print("Erro: status inválido.")
                        else:
                            pedidos[numero_pedido - 1]["status"] = status_pedidos[numero_status - 1]
                            print("Status atualizado.")

            # --- Total de vendas ---
            elif opcao == "3":
                total = 0.0
                for pedido in pedidos:
                    total += pedido["valor"]
                print(f"Total de vendas (todas as mesas): R$ {total:.2f}")

            # --- Ver chamados ---
            elif opcao == "4":
                if len(chamados) == 0:
                    print("Nenhum chamado.")

                for i in range(len(chamados)):
                    print(f"{i + 1} - Mesa {chamados[i]} aguardando")

            # --- Atender chamado ---
            elif opcao == "5":
                if len(chamados) == 0:
                    print("Nenhum chamado para atender.")
                else:

                    # Entrada: número do chamado
                    try:
                        numero_chamado = int(input("Número do chamado (opção 4): "))
                    except ValueError:
                        print("Erro: digite um número inteiro.")
                    else:

                        # Processamento e saída
                        if numero_chamado < 1 or numero_chamado > len(chamados):
                            print("Erro: chamado inexistente.")
                        else:
                            mesa_atendida = chamados.pop(numero_chamado - 1)
                            print(f"Indo até a mesa {mesa_atendida}. Chamado atendido.")

            # --- Voltar ---
            elif opcao == "0":
                print("Voltando ao menu principal.")

            else:
                print("Erro: opção inválida.")

    # -------------------------------------------------------------------------
    #  Encerrar
    # -------------------------------------------------------------------------
    elif area == "0":
        print("Sistema encerrado. Obrigado!")

    else:
        print("Erro: opção inválida.")