# min y max devuelven el mínimo y el máximo de sus argumentos, respectivamente...
print(min(1, 2, 3)) # Resultado: 1
print(max(1, 2, 3)) # Resultado: 3

# abs devuelve el valor absoluto de un argumento:
print(abs(32)) # Resultado: 32
print(abs(-32)) # Resultado: 32

# Además de ser los nombres de los dos tipos numéricos principales de Python, 
# int y float también pueden llamarse como funciones que convierten sus argumentos al tipo correspondiente:
print(float(10)) # Resultado: 10.0
print(int(3.33)) # Resultado: 3
# They can even be called on string!
# Incluso se les puede llamar con cadenas(strings)
print(int('807') + 1) # Resultado: 808


alice_candies = 121
bob_candies = 77
carol_candies = 109

# Your code goes here! Replace the right-hand side of this assignment with an expression
# involving alice_candies, bob_candies, and carol_candies
total = alice_candies + bob_candies + carol_candies
to_smash = total % 3