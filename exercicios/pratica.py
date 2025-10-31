primeiro = str(input('Qual o nome do primeiro produto? '))
segundo = str(input('Qual o nome do segundo produto? '))
terceiro = str(input('Qual o nome do terceiro produto? '))

preço1 = float(input('Qual o preço do primeiro produto? R$'))
preço2 = float(input('Qual o preço do segundo produto?R$'))
preço3 = float(input('Qual o preço do terceiro produto?R$'))

total = preço1 + preço2 + preço3
print(f'Preço do(a) {primeiro} é {preço1:.2f}')
print(f'Preço do(a) {segundo} é {preço2:.2f} ')
print(f'Preço do(a) {terceiro} é {preço3:.2f}')
print(f'O valor total da soma da compra foi R${total:.2f}')

mais_caro = max(preço1,preço2,preço3)
mais_barato = min(preço1,preço2,preço3)

print(f'O produto mais caro custa {mais_caro:.2f}')
print(f'O preço mais barato custa {mais_barato:.2f}')
