#escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão:
# 1 para binário
# 2 para octa
# 3 para hexadecimal
num = int(input('Dígite um número inteiro: '))
base = int(input('Dígite qual base você quer para fazer a conversão: \n'
                 '1 - Binário \n'
                 '2 - Octadecimal \n'
                 '3 - Hexadecimal \n' ))
if base == 1:
    print('Conversão para Binário: {}'.format(bin(num)[2:]))
elif base == 2:
    print('Conversão para Octadecimal: {}'.format(oct(num)[2:]))
else:
    print('Conversão para Hexadecimal: {}'.format(hex(num)[2:]))
