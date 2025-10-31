numero = int(input('Digite um numero inteiro: '))
print('Escolha a base para a sua conversão:')
print('[ 1 ] --PARA BINARIO--')
print('[ 2 ] --PARA OCTAL--')
print('[ 3 ] --PARA HEXAGONAL--')

opção = int(input('Sua opção: '))

if opção == 1:
    print(f'{numero} convertido para BINARIO é {bin(numero)[2:]}')
elif opção == 2:
    print(f'{numero} convertido para OCTAL é {bin(numero)[2:]} ')
elif opção == 3:
    print(f'{numero} convertido para HEXAGONAL é {bin(numero)[2:]}')
else:
    print('OPÇÃO INVALIDA!!!')