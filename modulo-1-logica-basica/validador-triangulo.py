#O objetivo deste código é verificar se os três lados informados formam um triângulo. Se positivo, ele determina o tipo de triângulo formado (equilátero, isósceles ou escaleno).

# Aqui o usuário informa os comprimentos dos três lados do triângulo.
lado_1 = float(input('Digite o comprimento do primeiro lado: '))
lado_2 = float(input('Digite o comprimento do segundo lado: '))
lado_3 = float(input('Digite o comprimento do terceiro lado: '))

# Verificamos de os lados formam um triângulo. Três lados formam um triângulo quando a soma de quaisquer dois lados for maior que o terceiro.
if (lado_1 + lado_2 > lado_3) and (lado_2 + lado_3 > lado_1) and (lado_1 + lado_3 > lado_2):
    print('Os valores podem formar um triângulo!')
    # Verificação do tipo de triângulo formado. O triângulo é equilátero quando os três lados são iguais, isósceles quando dois lados são iguais e escaleno quando os três lados são diferentes.
    if (lado_1 == lado_2) and (lado_2 == lado_3):
        print('O triângulo é equilátero.')
    elif (lado_1 != lado_2) and (lado_2 != lado_3) and (lado_1 != lado_3):
        print('O triângulo é escaleno.')
    else:
        print('O triângulo é isósceles.')
else: #Resultado caso os lados informados não formarem um triângulo.
    print('Os valores não podem formar um triângulo!')