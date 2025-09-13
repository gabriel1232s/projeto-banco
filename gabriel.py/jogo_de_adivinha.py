from random import randint

print('bem vindo ao jogo de adivinha')

num = randint(1, 20)
print(num)
for i in range(10):
    tentativa = int(input('digite seu chute de numero:'))
    if tentativa == num:
        print('parabens voçe acertou o numero')
        break
    else :
        print('voce errou o numero tente novamente')
        continue






