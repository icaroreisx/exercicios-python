frase = str(input('Digite uma frase: ')).upper().strip()
print('A letra A apareceu {} vezes na frase'.format(frase.count('A')))
print('A primeira letra A apareceu da posição {}'.format(frase.find('A')+1))
print('a ultima letra A apareceu na posição {}'.format(frase.rfind('A')+1))