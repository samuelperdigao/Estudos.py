velocidade = float(input('Qual a velocidade atual do seu carro? '))
if velocidade > 110:
    print('MULTADO! Voce excedeu o limite de 110km/h')
    multa = (velocidade-110) * 7
    print('Voce deve pagar uma multa de R${:.2f}!'.format(multa))
else:
    print('Tenha um bom dia! Dirija com cuidado')