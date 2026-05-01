from random import randint
from time import sleep
itens = ('Pedra', 'Papel', 'Tesoura')
computador = randint(0, 2)
print('''Suas opções:
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA''')
jogador = int(input('Qual é a sua jogada? '))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
print('-=' * 11)
print('Computador jogou {}'.format(itens[computador]))
if jogador < 0 or jogador > 2:
    print('JOGADA IVÁLIDA')
else:
    print('jogador jogou {}'.format(itens[jogador]))
    print('-=' * 11)
    if computador == 0:    # computado jogou PEDRA
        if jogador == 0:
            print('HOUVE UM EMPATE')
        elif jogador == 1:
            print('\033[33mJOGADOR VENCEU!\033[m \U0001F680')
            
        elif jogador == 2:
            print('\033[31mVOCÊ PERDEU!\033[m \U0001F62D ')
            
            
    elif computador == 1:     # Computador jogou PAPEL
        if jogador == 0:
            print('\033[31mVOCÊ PERDEU!\033[m \U0001F62D')
            
        elif jogador == 1:
            
            print('HOUVE UM EMPATE')
        elif jogador == 2:
            print('\033[33mJOGADOR VENCEU!\033[m \U0001F680')
    elif computador == 2:     # Computador jogou TESOURA
        if jogador == 0: 
            print('\033[33mJOGADOR VENCEU!\033[m \U0001F680')
        elif jogador == 1:
            print('\033[31mVOCÊ PERDEU!\033[m \U0001F62D')
        elif jogador == 2:
            print('HOUVE UM EMPATE')
    