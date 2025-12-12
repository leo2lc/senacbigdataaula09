# Crie uma calculadora de IMC e que também fosse informado a classificação correspondente de cada pessoa com base na tabela
# Menor que 16,9 - Muito abaixo do peso
# 17 a 18,4 - Abaixo do peso
# 18,5 a 24,9 - Peso normal
# 25 a 29,9 - Acima do peso
# 30 a 34,9 - Obesidade grau I
# 35 a 40 - Obesidade grau II
# Maior que 40 - Obesidade grau III
#________________________________________________________________________________

def calc(al, pe):
    ind = pe / al ** 2
    return ind


altura = float(input('Informe a sua altura em metros: '))
peso = float(input('Informe o seu peso em Kg: '))

imc = calc(altura, peso)

match imc:
    case imc if imc <= 16.9:
        print('Muito abaixo do peso')
    case imc if imc > 18.4:
        print('Abaixo do peso')
    case imc if imc < 24.9:
        print('peso normal')
    case imc if imc < 29.9:
        print('Acima do peso')
    case imc if imc < 34.9:
        print('Obesidade grau I')
    case imc if imc <= 40:
        print('Obesidade grau II')
    case imc if imc > 40:
        print('Obesidade grau III')