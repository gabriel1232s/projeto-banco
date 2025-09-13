# def quadrado_do_numero_digitado(numero:int):
#     return(f'o quadrado do numero {numero} é {numero*numero}')

# numero1 = int(input('digite o numero desejado: '))

# print(quadrado_do_numero_digitado(numero1))

#Crie um programa que solicita ao usuário que insira três
# notas e, em seguida, calcule a média dessas notas
# usando uma função. A função deve receber as três
# notas como argumentos e retornar a média. Por fim, o

# programa deve imprimir a média calculada.

# def calculador_de_medias(numero1:float, numero2: float, numero3:float) -> str:
#     media = (numero_1 + numero_2 + numero_3) / 3
#     return (f'a media dos numeros {numero1}, {numero2} ,{numero3} é {media:.2f}')

# numero_1 = float(input('digite o primero numero que deseja fazer a media'))
# numero_2 = float(input('digite o segundo numero que deseja fazer a media '))
# numero_3 = float(input('digite o terceiro numero que deseja fazer a media '))

# print(calculador_de_medias(numero_1,numero_2,numero_3))

# Crie uma função chamada concatenar_strings que
# aceita um número variável de strings como argumentos
# posicionais (usando *args). A função deve concatenar
# todas as strings em uma única string e retorná-la.


def concatenar_strings(*args):
    palavra = ''
    for letra in args:
        palavra+= letra
        return (f'a soma das strings que vopce digitou é {palavra}')

print(concatenar_strings('b','a','n','a','n','a'))


































