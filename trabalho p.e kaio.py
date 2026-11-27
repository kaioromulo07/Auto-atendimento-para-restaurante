# -*- coding: utf-8 -*-
"""
atrabalho final de pe
"""

# =============================================================================
# SISTEMA INTEGRADO DE ATENDIMENTO PARA RESTAURANTES
# =============================================================================


# -----------------------------------------------------------------------------
# 1. DADOS DO SISTEMA
# -----------------------------------------------------------------------------

# Cardápio: (nome, preço em R$, tempo de preparo em minutos)
cardapio = [
    ("Hambúrguer", 25.00, 15),
    ("Pizza", 40.00, 25),
    ("Refrigerante", 6.50, 1),
    ("Suco natural", 8.00, 5),
    ("Sorvete", 12.00, 3),
    ("Palha italiana", 10.00, 5),
]

mesa_maxima = 20
quantidade_maxima = 10

status_pedidos = ["Em espera", "Em preparação", "Concluído"]
formas_pagamento = ["Dinheiro", "Cartão", "Pix"]

pedidos = []
chamados = []


# -----------------------------------------------------------------------------
# 2. FUNÇÕES DE ENTRADA E CONSULTA
# -----------------------------------------------------------------------------

def ler_inteiro(mensagem):
    try:
        return int(input(mensagem))
    except ValueError:
        return None


def escolher_mesa():
    while True:
        numero = ler_inteiro(f"Número da mesa (1 a {mesa_maxima}): ")

        if numero is None:
            print("Erro: digite um número inteiro.")
        elif 1 <= numero <= mesa_maxima:
            return numero
        else:
            print("Erro: mesa fora do intervalo.")


def escolher_quantidade():
    while True:
        numero = ler_inteiro(f"Quantidade (1 a {quantidade_maxima}): ")

        if numero is None:
            print("Erro: digite um número inteiro.")
        elif 1 <= numero <= quantidade_maxima:
            return numero
        else:
            print("Erro: quantidade fora do limite.")


def mostrar_cardapio():
    for i, item in enumerate(cardapio, start=1):
        nome, preco, minutos = item
        print(f"{i} - {nome}: R$ {preco:.2f} (preparo: {minutos} min)")


def calcular_conta(mesa):
    total = 0.0

    for pedido in pedidos:
        if pedido["mesa"] == mesa and not pedido["pago"]:
            total += pedido["valor"]

    return total


# -----------------------------------------------------------------------------
# 3. FUNÇÕES DA ÁREA DO CLIENTE
# -----------------------------------------------------------------------------

def fazer_pedido(mesa):
    continuar = "s"

    while continuar in ("s", "S"):
        produto = ler_inteiro("Número do produto (veja a opção 1): ")

        if produto is None:
            print("Erro: digite o número do produto.")
        elif produto < 1 or produto > len(cardapio):
            print("Erro: produto inexistente.")
        else:
            quantidade = escolher_quantidade()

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

            print(
                f"Item adicionado: {quantidade} x {nome} "
                f"= R$ {valor:.2f}"
            )

        continuar = input("Adicionar outro produto? (s/n): ")

    print("Use a opção 4 para enviar o pedido à cozinha.")


def enviar_pedido(mesa):
    itens_enviados = 0
    valor_enviado = 0.0
    tempo_estimado = 0

    for pedido in pedidos:
        if pedido["mesa"] != mesa or pedido["enviado"]:
            continue

        pedido["enviado"] = True
        itens_enviados += 1
        valor_enviado += pedido["valor"]

        if pedido["tempo"] > tempo_estimado:
            tempo_estimado = pedido["tempo"]

    if itens_enviados == 0:
        print("Não há itens novos para enviar.")
        return

    print(
        f"Pedido recebido! {itens_enviados} "
        "item(ns) enviado(s) à cozinha."
    )
    print(f"Valor desta etapa: R$ {valor_enviado:.2f}")
    print(
        f"Tempo estimado de espera: cerca de "
        f"{tempo_estimado} minutos."
    )
    print("Por favor, aguarde.")


def acompanhar_pedido(mesa):
    encontrados = 0

    for pedido in pedidos:
        if pedido["mesa"] != mesa or not pedido["enviado"]:
            continue

        encontrados += 1
        print(
            f"{pedido['quantidade']} x {pedido['produto']} "
            f"- {pedido['status']}"
        )

    if encontrados == 0:
        print("Nenhum pedido enviado ainda.")


def chamar_funcionario(mesa):
    if mesa in chamados:
        print("Você já chamou um funcionário. Aguarde.")
        return

    chamados.append(mesa)
    print("Funcionário chamado.")


def fechar_conta(mesa):
    itens_abertos = 0
    pendentes = 0
    total_conta = 0.0

    for pedido in pedidos:
        if pedido["mesa"] != mesa or pedido["pago"]:
            continue

        itens_abertos += 1
        total_conta += pedido["valor"]

        if not pedido["enviado"]:
            pendentes += 1

    if itens_abertos == 0:
        print("Não há conta aberta para esta mesa.")
        return False

    if pendentes > 0:
        print(
            "Envie os itens pendentes (opção 4) "
            "antes de fechar a conta."
        )
        return False

    print(f"Total da conta: R$ {total_conta:.2f}")
    print(
        "Forma de pagamento: 1 - Dinheiro | "
        "2 - Cartão | 3 - Pix"
    )

    forma = ler_inteiro("Escolha a forma de pagamento: ")

    if forma is None:
        forma = 0

    confirma = input("Confirmar pagamento? (s/n): ")

    if confirma not in ("s", "S") or not (
        1 <= forma <= len(formas_pagamento)
    ):
        print("Pagamento não confirmado. A conta continua aberta.")
        return False

    for pedido in pedidos:
        if pedido["mesa"] == mesa and not pedido["pago"]:
            pedido["pago"] = True

    print(
        f"Conta paga em {formas_pagamento[forma - 1]}. "
        "Obrigado pela visita!"
    )

    return True


# -----------------------------------------------------------------------------
# 4. MENU DA ÁREA DO CLIENTE
# -----------------------------------------------------------------------------

def area_cliente():
    mesa = escolher_mesa()

    print(f"Bem-vindo! Atendimento da mesa {mesa}.")

    opcao = "-1"

    while opcao != "0":
        print()
        print(
            "1 - Ver cardápio | 2 - Fazer pedido | "
            "3 - Ver conta | 4 - Enviar pedido para a cozinha"
        )
        print(
            "5 - Acompanhar pedido | 6 - Chamar funcionário | "
            "7 - Fechar conta | 0 - Voltar"
        )

        opcao = input("Opção: ")

        if opcao == "1":
            mostrar_cardapio()

        elif opcao == "2":
            fazer_pedido(mesa)

        elif opcao == "3":
            total = calcular_conta(mesa)
            print(f"Conta atual da mesa {mesa}: R$ {total:.2f}")

        elif opcao == "4":
            enviar_pedido(mesa)

        elif opcao == "5":
            acompanhar_pedido(mesa)

        elif opcao == "6":
            chamar_funcionario(mesa)

        elif opcao == "7":
            if fechar_conta(mesa):
                opcao = "0"

        elif opcao == "0":
            print("Voltando ao menu principal.")

        else:
            print("Erro: opção inválida.")


# -----------------------------------------------------------------------------
# 5. FUNÇÕES DA ÁREA DO FUNCIONÁRIO
# -----------------------------------------------------------------------------

def mostrar_pedidos():
    if len(pedidos) == 0:
        print("Nenhum pedido.")

    for i, pedido in enumerate(pedidos, start=1):
        if pedido["pago"]:
            situacao = "Conta paga"
        elif pedido["enviado"]:
            situacao = pedido["status"]
        else:
            situacao = "Aguardando envio do cliente"

        print(
            f"{i} | Mesa {pedido['mesa']} | "
            f"{pedido['produto']} | "
            f"Qtd {pedido['quantidade']} | "
            f"R$ {pedido['valor']:.2f} | {situacao}"
        )


def atualizar_status():
    if len(pedidos) == 0:
        print("Nenhum pedido para atualizar.")
        return

    numero_pedido = ler_inteiro("Número do pedido (opção 1): ")
    numero_status = ler_inteiro(
        "Status: 1 - Em espera, 2 - Em preparação, "
        "3 - Concluído: "
    )

    if numero_pedido is None or numero_status is None:
        print("Erro: digite apenas números.")
        return

    if numero_pedido < 1 or numero_pedido > len(pedidos):
        print("Erro: pedido inexistente.")
        return

    pedido = pedidos[numero_pedido - 1]

    if not pedido["enviado"]:
        print("Erro: este pedido ainda não foi enviado pelo cliente.")
        return

    if numero_status < 1 or numero_status > len(status_pedidos):
        print("Erro: status inválido.")
        return

    pedido["status"] = status_pedidos[numero_status - 1]
    print("Status atualizado.")


def total_vendas():
    total = 0.0

    for pedido in pedidos:
        total += pedido["valor"]

    print(f"Total de vendas (todas as mesas): R$ {total:.2f}")


def mostrar_chamados():
    if len(chamados) == 0:
        print("Nenhum chamado.")

    for i, mesa in enumerate(chamados, start=1):
        print(f"{i} - Mesa {mesa} aguardando")


def atender_chamado():
    if len(chamados) == 0:
        print("Nenhum chamado para atender.")
        return

    numero_chamado = ler_inteiro("Número do chamado (opção 4): ")

    if numero_chamado is None:
        print("Erro: digite um número inteiro.")
        return

    if numero_chamado < 1 or numero_chamado > len(chamados):
        print("Erro: chamado inexistente.")
        return

    mesa_atendida = chamados.pop(numero_chamado - 1)

    print(
        f"Indo até a mesa {mesa_atendida}. "
        "Chamado atendido."
    )


# -----------------------------------------------------------------------------
# 6. MENU DA ÁREA DO FUNCIONÁRIO
# -----------------------------------------------------------------------------

def area_funcionario():
    opcao = "-1"

    while opcao != "0":
        print()
        print(
            "1 - Ver pedidos | 2 - Atualizar status | "
            "3 - Total de vendas | 4 - Ver chamados | "
            "5 - Atender chamado | 0 - Voltar"
        )

        opcao = input("Opção: ")

        if opcao == "1":
            mostrar_pedidos()

        elif opcao == "2":
            atualizar_status()

        elif opcao == "3":
            total_vendas()

        elif opcao == "4":
            mostrar_chamados()

        elif opcao == "5":
            atender_chamado()

        elif opcao == "0":
            print("Voltando ao menu principal.")

        else:
            print("Erro: opção inválida.")


# -----------------------------------------------------------------------------
# 7. MENU PRINCIPAL
# -----------------------------------------------------------------------------

def menu_principal():
    area = "-1"

    while area != "0":
        print()
        print("=== MENU PRINCIPAL ===")
        print(
            "1 - Área do cliente | "
            "2 - Área do funcionário | 0 - Encerrar"
        )

        area = input("Opção: ")

        if area == "1":
            area_cliente()

        elif area == "2":
            area_funcionario()

        elif area == "0":
            print("Sistema encerrado. Obrigado!")

        else:
            print("Erro: opção inválida.")


if __name__ == "__main__":
    menu_principal()