peso = float(input('Qual é o seu peso? '))
altura= float(input('Qual é a sua altura em METROS? '))

imc = peso/ (altura ** 2 )
print('Seu IMC é de {:.1f}'.format(imc))

if imc < 18.5:
    print('Voce está ABAIXO DO PESO')
elif 18.5 <= imc <25:
    print('Voce está no PESO IDEAL')
elif 25 <= imc < 30:
    print('Voce está com SOBREPESO')
elif 30 <= imc < 40:
    print('Voce está com OBESIDADE, bora mexer esse corpinho ai. ')
else:
    print('OBESIDADE MORBIDA, VOCE VAI MORRER!')
