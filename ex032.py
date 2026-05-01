from datetime import date
ano = int(input('Que ano quer analisar? Coloque 0 para analiar o ano atual: '))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0:
    print('O ano {} é BISEEXTO'.format(ano))
else: 
    print('O ano {} não é BISSEXTO'.format(ano))
