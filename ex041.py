from datetime import date
atual = date.today().year
nascimento = int(input('Ano de Nascimento: '))
idade = atual - nascimento
print(f'O atleta tem {idade} anos')
if idade <= 9:
    print('Classificação:\033[33m MIRIM\033[m')
elif idade <= 14:
    print('Classificação:\033[33m INFANTIL\033[m')
elif idade <=19:
    print('Classificação:\033[33m JUNIOR\033[m')
elif idade <= 25:
    print('Classificação:\033[33m SÊNIOR\033[m')
else:
    print('Classificação:\033[33m MASTER\033[m')

