from datetime import date
atual = date.today().year
nasc = int(input('Ano de nascimento: '))
idade = atual - nasc
print('O atleta tem {} anos'.format(idade))

if idade <= 9:
    print('O atleta é da catergotia Mirim.')
elif idade <= 14:
    print('O atleta é da categoria INFANTIL')
elif idade <= 19:
    print('O atleta é da categoria JUNIOR. ')
elif idade <= 25:
    print('O atleta é da categortoria SENIOR')
else:
    print('O atleta é da categoria MASTER.')