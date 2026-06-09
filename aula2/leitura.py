nome = input("Digite o seu nome: ")
idade = int(input("Digite a sua idade: "))
peso = float(input("Digite o seu peso: "))
altura = float(input("Digite a sua altura: "))
#OUTRA MANEIRA DE FAZERR
"""
idade = input("Digite sua idade")
idade_int = int(idade)
anosVida = 100 - idade_int
"""
anosVida = 100-idade
imc = peso/(altura*altura)
print(f'Olá, {nome}! Você tem {idade} anos.')
print(f'Você tem {anosVida} pela frente...')
print(f'O seu IMC é {imc}')