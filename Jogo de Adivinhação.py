from time import sleep
from random import randint
computador = randint(1, 10)
print('Estou pensando em um número entre 1 e 10.\n Consegue adivinhar qual é ?')
num = int(input('Digite um número para tentar: '))
print('PREPARE - SE')
for c in range(3, 0, -1):
    sleep(1)
    print(c)

if num == computador:
    print('\033[32m PARABÉNS... Você acertou')
else:
    print('\033[31m Você errou ')
print('\033[36mO computador pensou no número {} '.format(computador))


#By Jean Paulo