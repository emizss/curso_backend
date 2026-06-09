nota = float(input('Insira uma nota entre 0 e 10: '))

if nota >= 7:
    print('Aprovado')
elif nota >=5 and nota <= 6.9:
    print('Recuperação')
else:
    print('Reprovado.')