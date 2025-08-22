# Uso de un valor sep para insertar una cadena especial entre los argumentos impresos:
print(1, 2, 3, sep=' < ')
# Sin uso de un valor como sep para mostrar la diferencia entre los arumentos impresos:
print(1, 2, 3)

# Agregar argumentos opcionales con valores predetarminados a las funciones que definimos:
def greet(who="Colin"):
    print("Hello,", who)

greet()
greet(who="Kaggle")
"En este tipo de casos, no es necesario que especifiquemos el onmbre de los arugmentos, por que es erróneo"
greet("world")
