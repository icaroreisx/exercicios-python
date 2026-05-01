from time import sleep
print('-='*13)
print(' Analisador de Triângulos')
print('-='*13)
r1 = float(input('Primeiro seguimento: '))
r2 = float(input('Segundo seguimento: '))
r3 = float(input('terceiro seguimento: '))
print('ANALISANDO...')
sleep(3)
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('\033[32mOs seguimentos acima PODE FORMAR triângulo\033[m')
else:
    print('\033[31mOs seguimentos acima NÃO PODEM FORMAR triângulo\033[m')