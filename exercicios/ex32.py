from random import randint
from time import sleep
computador = randint(0, 5) #Faz o computador pensar
print('-=-' * 10)
print('Vou pensar em um numero quer ver voce adivinhar ... ')
print('-=-' * 10)
jogador = int(input('Em que numero eu pensei? ')) #jogador tenta adivinhar
print('PROCESSANDO...')
sleep(3)
if jogador == computador:
    print('Parabens voce acertou')
else:
    print('Ganhei! eu pensei nomero "{}" e nao no "{}"'.format(computador, jogador))
