altura = float(input('Qual a sua altura? (m) '))
peso = float(input('Qual é o seu peso? (kg) '))
imc = peso / (altura ** 2)
print('O IMC dessa pessoa é de {:.1f}'.format(imc))
if imc < 18.5:
    print('Você está ABAIXO DO PESO normal')
elif imc <= 18.5 and imc< 25:
    print('PARABÉNS, você está na faaixa de Peso NORMAL')
elif 25 <= imc < 30:
    print('Você está em SOBREPESO')
elif 30 <= imc < 40:
    print('Você está com OBESIDADE, cuidado!')
elif imc >=40:
    print('Você está com OBESIDADE MORBIDA, cuidado!')
    