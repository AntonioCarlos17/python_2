from datetime import date
# A Confederação Nacional de Natação precisa de um programa que leia o ano de nascimentode um atleta e mostre sua
# categoria de acordo com a idade:
#-até 9 anos = MIRIM
#-até 14 anos = JUVENIL
#-até 19 anos = JUNIOR
#-até 20 anos = SENIOR
#-acima = MASTER
ano = int(input('dígite o ano de nascimento: '))
cat = date.today().year
categoria = cat - ano
print(categoria)
if categoria <= 9 :
    print('Você é da categoria MIRIM')
elif categoria <= 14:
    print('Você é da categoria JUVENIL')
elif categoria <= 19:
    print('Você é da categoria JUNIOR')
elif categoria <= 20:
    print('Você é da categoria SENIOR')
else:
    print('Você é da categoria MASTER')
