# Mesa Pronta

Sistema de autoatendimento e gerenciamento de pedidos para restaurantes, desenvolvido em Python como trabalho final da disciplina de Programação Estruturada.

## Como funciona

O programa tem duas áreas, acessadas pelo menu principal:

- Área do cliente: escolher a mesa, ver o cardápio, fazer pedidos, enviar à cozinha, acompanhar o status, ver a conta, chamar um funcionário e fechar a conta.
- Área do funcionário: ver todos os pedidos, atualizar o status, ver o total de vendas, ver os chamados e atender as mesas.

## Senha da área do funcionário

A área do funcionário pede senha. A senha é `2107` e está definida na variável `senha_funcionario`, no início do código. Se a senha estiver errada, o programa mostra "Acesso negado" e volta ao menu principal.

## Regras principais

- Mesas de 1 a 20.
- Quantidade de 1 a 10 por item.
- Formas de pagamento: Dinheiro, Cartão ou Pix.
- A conta só pode ser fechada depois que todos os itens forem enviados à cozinha.

## Como executar

Precisa apenas de Python 3, sem bibliotecas externas. No terminal:

```bash
python "trabalho em kaio.py
```

Também dá para rodar no Google Colab ou no VS Code.
