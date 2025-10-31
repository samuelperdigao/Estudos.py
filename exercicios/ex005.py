a = input('Digite algo: ')

print('A frase tem espaços {}, números {}, letras maiúsculas {} e minúsculas {}, é alfabético {}, está capitalizada {}, é alfanumérico {}, contém apenas números {}?'.format(
    a.isspace(),
    a.isnumeric(),
    a.isupper(),
    a.islower(),
    a.isalpha(),
    a.istitle(),
    a.isalnum(),
    a.isnumeric()
))