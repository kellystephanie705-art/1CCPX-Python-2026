# Exercício 1
# Calcule a área de um círculo com raio 5.
# Use a fórmula: área = π * raio^2.
# (Dica: você pode usar 3.14159 como valor aproximado de π).

pi = 3.14159
raio = 5
area = pi * (raio**2)
print("Exercício 1")
print(f"A área do círculo é {area}\n")

# Exercício 2
# Converta uma temperatura de Fahrenheit para Celsius.
# A fórmula de conversão é:
# Celsius = (Fahrenheit- 32) * 5/9

temperatura_fahrenheit = 79
temperatura_celsius = (temperatura_fahrenheit - 32) * 5/9
print(f"Exercício 2")
print(f"A temperatura {temperatura_fahrenheit} em Fahrenheit é {temperatura_celsius} em Celsius.\n")

# Exercício 4
# Você comprou 3 livros por R$ 25 cada e 2 canetas por R$ 5 cada. Calcule o total gasto
valor_livro = 25
qtd_livro = 3
valor_caneta = 5
qtd_caneta = 2

total_livro = valor_livro * qtd_livro
total_caneta = valor_caneta * qtd_caneta
valor_total = total_caneta + total_livro
print("Exercício 4")
print(f"O valor total gasto foi de R$ {valor_total:.2f}, sendo R$ {total_livro:.2f} em livros e R$ {total_caneta:.2f} em canetas.")

# Um carro percorreu 150 km a uma velocidade média de 60 km/h.
# Quanto tempo (em horas) o carro levou para percorrer essa distância?

distancia = 150
velocidade = 60
tempo = distancia / velocidade
print(f"Leva {tempo} horas para o carro percorrer {distancia}km à uma velocidade de {velocidade}km/h")

# Leia 2 valores A e B, que correspondem a 2 notas de um aluno.
# A seguir calcule e informe a média aritmética do aluno.

A = 3
B = 6
media = A + B/2
print(f"A média do aluno é {media}")




