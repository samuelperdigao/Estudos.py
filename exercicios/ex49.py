import time
from random import randint
itens = ('Pedra' , 'Papel', 'Tesoura')
computador = randint(0, 2)
print('''Suas opções:
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA''')
jogador = int(input('Qual é a sua jogada? '))
if jogador < 0 or jogador > 2:
    print('JOGADA INVALIDA')
print('-=' * 10)
time.sleep(1)
print('JO')
time.sleep(1)
print('KEM')
time.sleep(1)
print('PÔ')
time.sleep(2)
print('-=' * 10)
print('Computador jogou {}'.format(itens[computador]))
print('Jogador jogou {}'.format(itens[jogador]))
print('-=' * 10)

if computador == 0:
    if jogador == 0:
        print('EMPATE!')
    elif jogador == 1:
        print('JOGADOR VENCE')
    elif jogador == 2:
        print('COMPUTADOR VENCE')


elif computador == 1:
            if jogador == 0:
                print('COMPUTADOR VENCE')
            elif jogador == 1:
                print('EMPATE')
            elif jogador == 2:
                print('JOGADOR VENCE!')


elif computador == 2:
                    if jogador == 0:
                        print('JOGADOR VENCE!')
                    elif jogador == 1:
                        print('COMPUTADOR VENCE')
                    elif jogador == 2:
                        print('EMPATE')
