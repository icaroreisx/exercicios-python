from time import sleep
n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
n = (n1 + n2) / 2
print('PROCESSANDO...')
sleep(3)
print('O resultado da sua nota foi {} pontos'.format(n))
if n >= 7:
    print('Parabéns, você foi aprovado')
else:
    print('você foi reprovado, mané')