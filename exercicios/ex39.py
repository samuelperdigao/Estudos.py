from time import sleep

print('-/-'*20)
print('\033[0;31;47mAnalizador de triangulos\033[m')
print('-/-'*20)
r1 = float(input('Primeiro segmento: '))
r2 = float(input('Segundo segmento: '))
r3 = float(input('Terceiro segmento: '))
print('ANALIZANDO...')
sleep(3)
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 +r2:
    print('Os segmentos a cima PODEM formar um triangulo!')
else:
    print('Os seguimentos a cima NÃO podem formar um triangulo! ')