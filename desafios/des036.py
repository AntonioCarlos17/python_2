#Escreva um programa para aprovar um emprestimo bancario para a compra de uma casa. O programa vai perguntar o valor da
# casa, o sálario do comprador e em quantos anos ele vai pagar, calcule o valor da prestação mensal sabendo que ela não
# pode passar de 30% do salário ou então o emprestimo ta negado.
casa = float(input('Dígite o valor da casa que você quer comprar: '))
salario = float(input('Dígite o valor da renda que você declara: '))
anos = int(input('Dígite quantos anos você que pagar: '))
emprestimo = casa / (anos * 12)
calculo = (salario * 30) / 100
if calculo > emprestimo:
    print('Parabéns o emprestimo foi aprovado!!!')
else:
    print('Desculpe o emprestimo foi negado')
