casa = float(input('Valor da casa: R$ '))
salário = float(input('Salario do comprador: R$ '))
anos = int(input('Quantos anos de financiamento? '))
prestação = casa / (anos * 12)
minimo = salário * 30 /100
print('Para pagar uma casa de R${:.2f} em {} anos , a prestação sera de R${:.2f}'.format(casa, anos, prestação))
if prestação  <= minimo :
    print('EMPRESTISMO APROVADO!')
else:
    print('EMPRESTISMO NEGADO!')
