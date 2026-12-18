#crie um programa que leia duas notas de um aluno e calcule suamédia, mostrando uma mensagem no final, de acordo com a
# média atingida
# Média abaixo de 5.0: REPROVADO!!!
# Média entre 5.1 e 6.9: RECUPERAÇÃO!!!
# Média 7.0 ou superior: APROVADO!!!
nota1 = float(input('Dígite a primeira nota: '))
nota2 = float(input('Dígite a segunda nota: '))
media = (nota1 + nota2) / 2
if media <= 5:
    print('Você foi REPROVADO!')
elif media > 5.1 and media < 6.9:
    print('Você ficou em RECUPERAÇÃO')
else:
    print('Você está APROVADO!! PARABÉNS')
