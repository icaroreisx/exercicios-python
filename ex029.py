from time import sleep
velocidade = float(input('Qual foi a velocidade registrada do carro? '))
multa = (velocidade - 80) * 7

sleep(2)

if velocidade <=80:
    print('\033[32mA sua velocidade está dentro do limite de velocidade da via\033[m')

else:
    print('\033[31mVocê andou muito acima da velocidade da via\033[m')
    print('\033[31mPrecisará pagar uma multa de veocidade de R${:.2f} reais\033[m '.format(multa))