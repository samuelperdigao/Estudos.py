primeira = float(input('Digite a primeira nota? :'))
segunda = float(input('Digite a segunda nota? : '))
media = (primeira + segunda) / 2
print(f'tirando {primeira} e {segunda}, a media do aluno é {media}!')
if media <= 6:
    print('O aluno esta REPROVADO!!')
else:
    print('O aluno esta APROVADO')