p = float(input('qual o preço do produto? '))
print('o produto que custava {:.2f}, na promoção com desconto de 5% vai custar R${:.2f} '.format(p,p - ( p * 5 / 100)))