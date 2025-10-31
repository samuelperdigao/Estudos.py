casa = float(input("Qual o valor da casa?: R$"))
salario = float(input('Qual é o seu salario: R$'))
anos = int(input('Em quantos anos voce vai pagar a casa?: '))
prestação = casa / (anos * 12)
minimo = salario * 30/100
print('Para pagar uma casa de R${:.2f} em {} anos , a prestação será de R${:.2f}'.format(casa,anos,prestação ))
if prestação <= minimo:
    print('[[EMPRESTIMO APROVADO]]!!!')
else:
    print('[[EMPRESTIMO NEGADO]]!!')