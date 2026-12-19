#Refaça o desafio 035 dos triângulos acrescentando o recurso de mostrarque tipo de triângulo será formado:
#Equilátero: todos os laos são iguais
#isósceles: dois lados iguais
#Escaleno: todos os lados diferentes
print('-=' * 35)
print('Dígite três valores para sabermos se ele forma um triângulo:')
print('-=' * 35)
r1 = float(input('Dígite um valor para a primeira reta: '))
r2 = float(input('Dígite um valor para a segunda reta: '))
r3 = float(input('Dígite um valor para a terceira reta: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Os segmentos acima PODEM FORMAR um triângulo ', end='')
    if r1 == r2 == r3:
        print('EQUILÁTERO!!')
    elif r1 != r2 != r3 != r1:
        print('ESCALENO!')
    else:
        print('ISÓSCELES!')
else:
    print('Os segmentos acima NÃO PODEM formar triângulos.')
