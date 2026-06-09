velocidade = float(input("Insira a velocidade do carro: "))

multa = velocidade - 80;

if velocidade >= 80:
  multa = multa * 5;
  print(f'Você ultrapassou a velocidade 80Km/h... MULTA A PAGAR R${multa}')
else:
  print('Dentro do limite!')