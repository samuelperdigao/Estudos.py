from datetime import date
sexo = str(input('''Qual é o seu sexo? :
[ 1 ] FEMININO)
[ 2 ] MASCULINO
'''))

if sexo == '1':
    print('VOCE NÃO PRECISA SE ALISTAR')
elif sexo == '2':
    ano_nasc = int(input('Qual seu ano de nascimento: '))
    ano_atual = date.today().year
    idade = ano_atual - ano_nasc
    print(f'Quem nasceu em {ano_nasc} tem {idade} anos em {ano_atual}.')

    if idade == 18:
        print('Você deve se alistar IMEDIATAMENTE!!!!')
    elif idade < 18:
        falta = 18 - idade
        ano_alistamento = ano_atual + falta
        print(f'Ainda faltam {falta} anos para o alistamento')
        print(f'Seu alistamento sera em {ano_alistamento}')
    elif idade > 18:
        passou = idade - 18
        ano_alistamento = ano_atual - passou
        print(f'Voce ja deveria ter se alistado há {passou} anos .')
        print(f"Seu alistamneto foi em {ano_alistamento}")