# O pescador João, te contratou para  resolver o seguinte problema. De acordo com o regulamento, a quantidade máxima permitida de peixes por dia é de 100kg
# Quando esse limite é ultrapassado, o pescador deve pagar uma multa de R$ 4,00 por quilo excedente.
# Crie um programa para ele usar no celular, para informar o otal de peixes pescado no dia e verificar se há multa ou não
# Caso ultrapasse o limite, o sistema deve calcular o valor da multa automaticamente.

# REQUISITO:
# Crie uma função que:
# - Receba o peso total de peixes pescados no dia
# - Verifique se houve excesso
# - Calcule e retorne o valor da multa, se houver
# - Mostre a mensagem correspondente na tela
#_______________________________________________________________________________________________________

def calcmulta(ex):
    multa = ex * MULTA_KG
    return multa

MULTA_KG = 4.00
KILOS_PERMITIDOS = 100.00

peso_pescado = float(input('Informe o peso pescado: '))

if peso_pescado > KILOS_PERMITIDOS:
    excedente = peso_pescado - KILOS_PERMITIDOS
    valormulta = calcmulta(excedente)
    print(f'O valor da multa é: {valormulta}')
else:
    print('Sem multa')

print('Fim...!!!')