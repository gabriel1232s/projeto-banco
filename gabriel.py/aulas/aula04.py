
# def saldacao(nome: str) -> str:
#     return f'ola {nome}, bem vindo ao meu sistema'
# print(saldacao('felipe de azevedo'))

# hora = int(input('digite a hora em que esta logando'))
# def imprimir_saldacao(hora: int):
#     if 6 < hora < 12:
#         return 'bom dia'
#     elif 12 < hora < 19:
#         return 'boa tarde'
#     else:
#         return 'boa noite'

# print(imprimir_saldacao(7))
# print(imprimir_saldacao(14))
# print(imprimir_saldacao(22))

# soma
# def soma(a,b):
#     return f'a soma de {a} + {b} é {a+b}'

# num = int(input('digite o primeiro numero'))
# num_2 = int(input('digite o segundo numero'))
# resultado = soma(num, num_2)
# print(resultado)
# subtracao
# def subitracao(a,b):
#     return f'a soma de {a} - {b} é {a-b}'

# num = int(input('digite o primeiro numero'))
# num_2 = int(input('digite o segundo numero'))
# resultado = subitracao(num, num_2)
# print(resultado)
# multiplicacao
# def multiplicacao(a,b):
#     return f'a soma de {a} x {b} é {a*b}'

# num = int(input('digite o primeiro numero'))
# num_2 = int(input('digite o segundo numero'))
# resultado =multiplicacao(num, num_2)
# print(resultado)

lista = []
def cadastrador_de_dicionario(nome:str, idade:int, endereco:str):
    pessoa = {
        'nome':nome,
        'idade':idade,
        'endereco':endereco
    }
    lista.append(pessoa)
    return 'o cadrasto foi concluido com sucesso'

nome_1 = input('digite o primeiro nome: ')
idade_1 = int(input('digite a idade da pessoa: '))
endereco_1 = input('digite o endereco da pessoa: ')

print(cadastrador_de_dicionario(nome_1, idade_1, endereco_1))

print(lista)











































































