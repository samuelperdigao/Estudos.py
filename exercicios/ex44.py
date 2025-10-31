primeira = float(input('Digite a primeira nota: '))
segunda = float(input('Digite a segunda nota: '))
media = (primeira + segunda) / 2
print('Tirando {:.1f} e {:.1f}, a media do aluno é {:.1f}'.format(primeira,segunda,media))
if 7 > media >= 5:
    print('O aluno está em recuperação!!!!! ')
elif media < 5:
    print('o aluno esta REPROVADO!!!! Estude mais.')
elif media >=7:
    print('O aluno está aprovado!!!')