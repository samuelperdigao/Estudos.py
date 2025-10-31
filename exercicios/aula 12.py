nome = str(input('Qual é o seu nome? '))
if nome == 'samuel':
    print('Que nome lindo')
elif nome == 'malaquias' or nome == 'josue' or nome == 'erisvaldo':
    print('É ... nada a declarar sobre seu nome')
else:
    print('Seu nome é bem comum')
print('Tenha um bom dia {}'.format(nome))

