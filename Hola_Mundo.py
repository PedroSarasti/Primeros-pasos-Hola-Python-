#Hola_Mundo.py
# Comentario: este script imprime un saludo y muestra tipos básicos

print("¡Hola Mundo!")       #Cadena

x = 8                       #Entero

y = 3.14                    #Flotante

es_Hacker = True            #Booleano

print("x =", x, "y =", y, "Es Hacker =", es_Hacker)
print("Tipo de x:", x, "Tipo de y:", y, "Tipo de es_Hacker:", es_Hacker)

#Reto: modifica el script para pedir tu nombre con input() y saludar usando f-strings:

nombreUser = input ("Escribe tu nombre: ")
print(f"Bienvenido, {nombreUser}")