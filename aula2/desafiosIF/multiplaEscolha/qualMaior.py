n1 = int(input('Insira um número: '))
n2 = int(input('Insira um número: '))

if n1 != n2:
    if n1 > n2:
        print(f'{n1} é MAIOR')
        print(f'{n2} é MENOR')
    else:
        print(f'{n2} é MAIOR')
        print(f'{n1} é MENOR')
else:
    print("Os valores são iguais")