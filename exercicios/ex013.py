larg = float(input('qual a largura da sua parede? '))
alt = float(input('qual a largura da sua parede? '))
area = larg * alt
print('se parede tem a dimensão de {}x{}, sua area sera de {}m2'.format(larg, alt,area))
tinta = area / 2
print('voce precisará de {} litros de tinta'.format(tinta))