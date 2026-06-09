peso = float(input('Insira o seu peso: '))
altura = float(input('Insira a sua altura: '))

imc = peso/(altura*altura)

if imc < 18.5:
  print(f'Seu IMC é de {imc}. Você está abaixo do peso.')
if imc >= 18.5 and imc <= 24.9:
  print(f'Seu IMC é de {imc}. Você está no seu peso ideal.')
if imc >= 25.0 and imc <= 29.9:
  print(f'Seu IMC é de {imc}. Você está levemente acima do peso.')
if imc >= 30.0:
  print(f'Seu IMC é de {imc}. Você está em algum grau de obesidade.')
