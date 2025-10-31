produto = float(input('Qual o valor do produto? R$ '))
desconto = produto - (produto * 5 / 100)
parcelado = produto + (produto * 8 / 100)
print('o valor do produto é R${:.2f}, com o pagamento via pix o valor com desconto é {:.2f} , parcelado sai a {:.2f}'.format(produto, desconto, parcelado))


