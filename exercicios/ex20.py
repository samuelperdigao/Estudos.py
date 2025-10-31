'''import math
angulo = float(input('digite o angulo que vc deseja: '))
seno = math.sin(math.radians(angulo))
print('o angulo de {} tem o SENO de {:.2f}'.format(angulo, seno))
cossseno = math.cos(math.radians(angulo))
print('o angulo de {} tem o cosseno de {:.2f}'.format(angulo, cossseno))
tangente = math.tan(math.radians(angulo))
print('o angulo de {} tem a TANGENTE de {:.2f}'.format(angulo, tangente))'''

from math import sin, cos, tan, radians
ang = float(input('Digite o angulo que voce deseja: '))
seno = sin(radians(ang))
print('o angulo de {} tem o seno de {:.2f}'.format(ang,seno))
cosseno = cos(radians(ang))
print('o angulo de {} tem o cosseno de {:.2f}'.format(ang,cosseno))
tangente = tan(radians(ang))
print('o angulo de {} tem a tangente de {:.2f}'.format(ang,tangente))