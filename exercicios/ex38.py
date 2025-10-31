

salário = float(input('qual é o salarioo do funcionario? '))
if salário <= 1250:
    novo = salário + (salário *15/100)
else:
    novo = salário + (salário * 10/100)
print('Quem ganhava R${:.2f} vai passar a ganhar R${:.2f} agora'.format(salário, novo))
