from datetime import date
atual = date.today().year
sexo = str(input('''Qual é o seu sexo? 
[ 1 ] MASCULINO
[ 2 ] FEMININO 
'''))
print('-=- '* 20)
if sexo == '2':
    print('Voce não precisa se alistar! ')
elif sexo == '1':
    nasc = int(input('Ano que nasceu? '))
    idade = atual - nasc
    print('Se voce nasceu em {} tem {} anos em {}'.format(nasc,idade,atual))

if idade == 18:
    print('Voce tem que se alistar imediatamente!!')
elif idade < 18:
    saldo = 18 - idade
    print('Ainda faltam {} para o alistamento'.format(saldo))
    ano = atual + saldo
    print('Seu alistamento será em {}'.format(ano))
elif idade > 18:
    saldo = idade - 18
    print('Voce ja deveria ter se alistado há {} anos'.format(saldo))
    ano = atual - saldo
    print('Seu alistamento foi em {}'.format(ano))


