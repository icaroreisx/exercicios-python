from time import sleep
idade = int(input('o motorista tem quantos anos? '))
print('processando...')
sleep(3)
km  = float(input('Quantos quilômetros foram marcados? '))
if km <=60:
    print('seu carro está dentro do limite de velocidade')
else:
    print(' seu carro ultrapassou o limite de velocidade')
    valor_pagar = (km - 60) * 15
    print('Você precisará pagar {} reais de multa'.format(valor_pagar))
sleep(6)
print('maior de idade'if idade>=18 else'menor de idade' )
