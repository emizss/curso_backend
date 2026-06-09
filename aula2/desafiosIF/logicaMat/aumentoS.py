sal = float(input("Insira o seu salário: "))
nSal = sal

if sal <= 1500:
  nSal = nSal * (15/100.0) + nSal
  print(f'O seu aumento foi de 15%. Novo salário: {nSal}')
else:
  nSal = nSal * (10/100.0) + nSal
  print(f'O seu aumento foi de 10%. Novo salário: {nSal}')