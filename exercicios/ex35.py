from time import sleep

from Tools.scripts.generate_global_objects import Printer

d = float(input('Qual a distancia da sua viagem? '))
print('Voce esta prestes a iniciar uma viagem de {}km'.format(d))
'''if d <= 500:
    preço = d * 0.50
else:
    preço = d * 0.40'''

print('CALCULANDO O PREÇO DA SUA PASSAGEM...')
print('-=-' * 20 )
sleep(2)

preço = d * 0.50 if d <= 200 else d * 0.45

print('O valor que voce pagará na sua passagem sera de R${:.2f}'.format(preço))
