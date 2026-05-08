# Objetivo deste código é criar uma calculadora simples que recebe dois números e uma operação matemática, e depois exibe o resultado da operação. Além disso, o script informa se o resultado é inteiro ou decimal, positivo, negativo ou neutro, e par ou ímpar.

# Solicitamos ao usuário que informe os dois números e a operação desejada. Converti os números para float para permitir operações com decimais.
numero_1 = float(input('Informe o primeiro número: '))
numero_2 = float(input('Informe o segundo número: '))
operacao = input('Informe a operação desejada (+, -, *, /): ')

# Verificamos o operador que foi selecionado para que a operação matemática seja executada conforme a seleção.
if operacao == '+':
    resultado = numero_1 + numero_2
elif operacao == '-':
    resultado = numero_1 - numero_2
elif operacao == '*':
    resultado = numero_1 * numero_2
elif operacao == '/':
    resultado = numero_1 / numero_2
else: # Especificamos um resultado caso a pessoa usuária não digite alguma das operações corretamente.
    print('Operação inválida. O resultado da operação será 0.')
    resultado = 0 

#  Aqui o script exibe as informações sobre o resultado da operação.
if resultado % 1 == 0:
    print('O resultado é um número inteiro.')
else:
    print('O resultado é decimal.')

if resultado > 0:
    print('O resultado é um número positivo.')
elif resultado == 0:
    print('O resultado é zero, ou seja, um número neutro.')
else:
    print('O resultado é negativo.')

if resultado % 2 == 0:
    print('O resultado é um número par.')
else:
    print('O resultado é um número ímpar.')