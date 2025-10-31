r1 = float(input('Primeiro seguimento: '))
r2 = float(input('Segundo seguimento: '))
r3 = float(input('Terceiro seguimento:'))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Os seguimentos podem formar um triangulo!!,', end= '')
    if r1 == r2 == r3:
        print('EQUILATERO')
    elif r1 != r2 != r3 !=r1:
            print('ESCALENO')
    else:
        print('ISOCELES')
else:
        print('NAO FORMAM UM TRIANGULO')

