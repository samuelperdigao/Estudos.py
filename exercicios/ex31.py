from Tools.scripts.generate_global_objects import Printer

n1 = float(input('Qual sua primeira nota ? '))
n2 = float(input('Qual a seua segunda nota? '))
m = (n1 + n2)/2
print('Sua media é de {:.1f}'.format(m))
print('Parabéns' if m>=6 else 'Estude mais seu fracassado')