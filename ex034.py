from time import sleep
salario = float(input('Qual é o salário do funcionário? R$'))
if salario <= 1250:
    novo = salario + (salario * 15 /100)
else:
    novo = salario + (salario * 10 / 100)

print('Analisando...')

sleep(4)

print('Quem ganhava \33[31mR${:.2f}\33[m passa a receber \33[32mR${:.2f}\33[m agora'.format(salario, novo))