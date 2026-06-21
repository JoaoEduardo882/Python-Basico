# Listas Funções
mercado = ["cebola", "alho", "macarrão"]

# acrescenta um elemento no final da lista
mercado.append("molho")
print(mercado)

# conta quantas vezes um elemento se repete na lista
print(mercado.count("molho"))

# retorna o índice de um determinado elemento
print(mercado.index("macarrão"))

# insere um novo elemento na lista
mercado.insert(1, "refrigerante")

# ordena a lista em ordem alfabética
mercado.sort()
print(mercado)

# inverte a ordem da lista
mercado.reverse()
print(mercado)