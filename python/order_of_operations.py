# Sumas demostrando el orden de operadores
print(8 - 3 + 2) # Resultado: 7
print(-3 + 4 * 2) # Resultado: 5

hat_height_cm = 25
my_height_cm = 190
# How tall am I, in meters, when wearing my hat?
total_height_meters = hat_height_cm + my_height_cm / 100
print("Height in meters =", total_height_meters, "?")
# Resultado: Height in meters = 26.9 ?

# Problema utilizando paréntesis
total_height_meters = (hat_height_cm + my_height_cm) / 100
print("Height in meters =", total_height_meters)
# Resultado: Height in meters = 2.15