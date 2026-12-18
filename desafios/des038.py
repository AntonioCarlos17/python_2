#Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma mensagem:
# O primeiro valor é maior
# O segundo valor é o maior
# Não existe valor maior ambos são iguais
print('=-' * 40)
num1 = int(input('Dígite um valor qualquer: '))
num2 = int(input('Dígite um segundo valor: '))
if num1 > num2:
    print('O primeiro valor é maior!')
elif num2 > num1:
    print('O segundo valor é maior')
else:
    print('Os valores são iguais!')
print('Muito Obrigado volte sempre!')
print('-=' * 40)
