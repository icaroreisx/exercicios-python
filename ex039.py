from datetime import date
atual = date.today().year
gênero = str(input('Qual é o seu gênero? [M/F]')).strip().lower()
nascimento = int(input('Informe sua ano da nascimento: '))
idade = atual - nascimento

print('quem nasceu em {} tem {} anos em {}'.format(nascimento, idade, atual))
if gênero == 'f':
    print('Você não precisa fazer o alistamento obrigatório!')

elif gênero == 'm':
    if idade == 18:
         print('Você precisa se alistar imadiatamente!')
    elif idade < 18:
        saldo = 18 - idade
        print('você ainda faltam {} anos para o alistamento'.format(saldo))
        ano = atual + saldo
        print('Seu alistamento será em {}'.format(ano))
    elif idade > 18:
        saldo = idade - 18
        print('Você já deveria ter se alistado há {} anos.'.format(saldo))
        ano = atual - saldo
        print('Seu alistamento foi em {}'.format(ano))
