from datetime import date

atual = date.today().year
nasc = int(input('Qual seu ano de nascimento? '))
idade = atual - nasc
print(f'Em {atual} voce tem {idade} anos ')

if idade <= 6:
    print('Voce é da categoria MIRIM')
elif idade <= 15:
    print('Voce é a categoria INFANTIL')
elif idade <= 18:
    print('Voce é da catoria JUNIOR')
elif idade <= 25 :
    print('voce é da categoria SENIOR')
elif idade > 25:
    print('Voce é da categoria MASTER')