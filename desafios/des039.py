from datetime import date
# Faça um programa que leia o ano de nascimento de um jovem e informa, de acordo com sua idade:
# se ele ainda vai se alistar ao serviço militar.
# se é a hora de se alistar
# se já passou da data de alistamento.
# seu programa também deverá mostrar o tempo que falta ou que passou do prazo.
print('-=' * 40)
ano = int(input('Qual seu ano de nascimento: '))
ano_atual = date.today().year
data = ano_atual - ano
if data < 18 :
    print('Ainda não é a hora de se alistar faltam {} anos ainda'.format(18-data))
elif data == 18:
    print('Chegou a hora de se alistar leve seus documentos ')
else:
    print('Passou do prazo você está atrasado {} anos.'.format(data-18))
