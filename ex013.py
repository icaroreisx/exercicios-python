salário = float(input('Qual é o salário do Fumcionário? R$'))
novo = salário + (salário * 15 / 100)
print('O funcionário que recebia {:.2f}, com 15% de aumento, passa a receber {:.2f}'.format(salário, novo))
