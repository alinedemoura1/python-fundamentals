# O objetivo deste código é calcular o valor a ser pago por um cliente em um posto de combustível, considerando o tipo de combustível e a quantidade de litros vendidos. O código também aplica descontos de acordo com o tipo de combustível e a quantidade de litros.

# O usuário insere a quantidade de litros vendidos e o tipo de combustível.
quantidade_litros = float(input('Informe a quantidade de litros vendidos: '))
tipo_combustivel = input('Informe o tipo de combustível (Etanol ou Diesel): ').lower()

#  Verificamos primeiro o tipo de combustível
if tipo_combustivel == 'etanol':
  # Taxamos o valor do preço em litros do etanol
  preco_litro = 1.70
  # De acordo com o valor da quantidade de litros, taxamos também o desconto
  if quantidade_litros <= 15:
    desconto = 0.02
  else:
    desconto = 0.04
elif tipo_combustivel == 'diesel':
  # Taxamos o valor do preço em litros do disel
  preco_litro = 2.00
  # De acordo com o valor da quantidade de litros, taxamos também o desconto
  if quantidade_litros <= 15:
    desconto = 0.03
  else:
    desconto = 0.05
# Caso ocorra um erro na especificação de tipo de combustível, consideramos entradas inválidas, e os preços são taxados em 0
else:
    print('Entradas inválidas!')
    preco_litro = 0
    desconto = 0

# Cálculo do valor de desconto e o valor final, que será pago.7.
valor_desconto = preco_litro * quantidade_litros * desconto
valor_pago = preco_litro * quantidade_litros - valor_desconto

# Resultado
print(f'Valor a ser pago pelo cliente: R$ {valor_pago}')