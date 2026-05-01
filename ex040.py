print( '-=' * 24 )
print('Digite a nota do aluno pra calcular a sua média')
print('-=' * 24 )
nota1 = float(input('Primeira nota: '))
nota2 = float(input('Segunda nota: '))
média = ( nota1 + nota2 ) / 2
print('Tirando {:.1f} e {:.1f}, a média do aluno é {:.1f}'.format(nota1, nota2, média))
if 7 > média >=5:
    print('O aluno está em RECUPERAÇÃO')
elif média <5:
    print('O aluno está \033[31mREPROVADO.\033[m')
elif média >=7:
    print('aluno está \033[32mAPROVADO\033[m')
    print('\033[33m PARABÉNS!! \033[m')