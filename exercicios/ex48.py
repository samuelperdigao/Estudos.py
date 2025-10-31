

print('{:=^40}'.format(' LOJAS SAMUEL '))
preço = float(input('Preço das compras: R$ '))
print(''' FORMAS DE PAGAMENTO
[ 1 ] A VISTA DINHEIRO/PIX
[ 2 ] A VISTA CARTÃO
[ 3 ] 2X NO CARTÃO
[ 4 ] 3X NO CARTAO
[ 5 ] 4x OU MAIS NO CARTÃO
''')
opção = int(input('Qual a opção de pagamento? '))
if opção == 1:
    total = preço - (preço * 10/100)
    print('O valor do produto com o pagamento a vista será de R${:.2f}'.format(total))
elif opção == 2:
    total = preço - (preço * 5/100)
    print('O valor do produto com o pagamento á vista no cartao será de R${:.2f}'.format(total))
elif opção == 3:
    total = preço
    parcela = preço/2
    print('Sua compra será parcelada em 2x de {:.2f}'.format(parcela))
    print('Sua compra de R${:.2f} vai custar R${:.2f} no final '.format(preço, total))
elif opção == 4:
    total = preço + (preço*20/100)
    parcela = preço/3
    print('Sua compra será parcelada de 3x de R${:.2f}'.format(parcela))
    print('Sua compra de R${:.2f} vai custar R${:.2f} no final '.format(preço,total))
elif opção == 5:
    total = preço + (preço * 30/100)
    totparc = int(input('Quantas parcelas? '))
    parcela = total / totparc
    print('Sua compra será parcelada de {}x de R${:.2f}'.format(totparc,parcela))
    print('Sua compra de R${:.2f} vai custar R${:.2f} no final'.format(preço, total))
print('{:=^40}'.format(' VOLTE SEMPRE!! '))