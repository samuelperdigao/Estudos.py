dias = int(input('quantos dias o carro foi alugado? '))
km = float(input('quantos km rodados? '))
pago = (dias * 60) + (km * 0.15)
print(' o valor total a ser pago é de R${:.2f}'.format(pago))
