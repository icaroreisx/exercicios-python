from random import choice
print('Faça o sorteio do nome do aluno que apagará o quadro')
n1 = str(input('Digite o nome do primeiro aluno: '))
n2 = str(input('Digite o nome do segundo aluno: '))
n3 = str(input('Digite o nome do terceiro aluno: '))
n4 = str(input('Digite o nome do quarto aluno: '))
n5 = str(input('Digite o nome do quinta aluno: '))
n6 = str(input('Digite o nome do sexto aluno: '))
n7 = str(input('Digite o nome do sétimo aluno: '))
n8 = str(input('Digite o nome do oitavo aluno: '))
n9 = str(input('Digite o nome do nono aluno: '))
lista = [n1, n2, n3, n4, n5, n6, n7, n8, n9]
escolhido = choice(lista)
print('O aluno escolhido foi {}'.format(escolhido))