# 1. Escriba una función redondear() que permita redondear un número
# decimal de acuerdo al criterio: Si la parte decimal es mayo 0.5 (por
# ejemplo 3.5), devolver el entero siguiente (en este caso, 4), si no devolver
# el entero inmediatamente anterior.

# def redondear(numero):
#     entero = int(numero)
#     decimal = numero - entero

#     if decimal >= 0.5:
#         return entero + 1
#     else:
#         return entero

# print(redondear(4.8)) 
# print(redondear(2.1)) 

# 2. Coloque el módulo del ejercicio anterior dentro de un paquete. En un
# módulo que esté fuera de ese paquete, cree una función de suma de
# decimales que redondee el resultado haciendo uso de la función
# redondear() del paquete recién creado.


# from mi_paquete.redondeo import redondear

# def suma_decimales(a, b):
#     suma = a + b
#     return redondear(suma)


# print(suma_decimales(2.3, 1.4))  
# print(suma_decimales(2.1, 1.1))  

# 3. Usando el módulo datetime, escribe un programa que muestre la fecha
# y hora actuales del sistema.

# import datetime

# ahora = datetime.datetime.now()

# print("Fecha y hora actuales:")
# print(ahora)

# import random

# numero = random.randrange(2, 11, 2)
# print(numero)

#Con el ciclo infinito creo que seria algo asi:

# import random

# while True:
#     print(random.randrange(2, 11, 2))

# 5. Bola mágica: La bola mágica (Magic 8 ball) es un popular juguete usado
# para la adivinación o para buscar consejo. Su mecanismo es muy simple:
# ante una pregunta del usuario, la bola responde con una de 8 posibles
# respuestas:
# - Es seguro que sí
# - Las chances son buenas
# - Puedes contar con ello
# - Pregúntame de nuevo más tarde
# - Concéntrate y pregunta de nuevo
# - No veo con claridad, intenta de nuevo
# - Mi respuesta es no
# - Mis fuentes me dicen que no
# Escriba una función en Python para simular la bola mágica.

#Este ejercicio no lo logre terminar profe.

# 6. Encuentre el tiempo de ejecución de los programas de los ejercicios
# anteriores (pista: use el módulo time)

# import time
# import random

# inicio = time.time()

# numero = random.randrange(2, 11, 2)
# print(numero)

# fin = time.time()

# print("Tiempo de ejecución: ", fin - inicio)

#este ejercicio lo hice de esta manera profe me tuve que ayudar de google para aprender mas sobre
#el modulo time.

# 7. Sorteo: Escriba un programa que simule un sorteo donde toman uno o
# más papeles al azar de un pozo para elegir los ganadores.

# import random

# papeles = ["Ana", "Luis", "Carlos", "María", "Sofía"]
# ganador = random.choice(papeles)
# print(f"El ganador del sorteo es: {ganador} ")

# 8. Escriba una función que pida al usuario ingresar su fecha de nacimiento
# y sea capaz de devolver la cantidad de días desde su nacimiento hasta
# hoy.

# from datetime import date

# def dias_desde_nacimiento():
#     dia = int(input("Ingrese su día de nacimiento: "))
#     mes = int(input("Ingrese su mes de nacimiento: "))
#     año = int(input("Ingrese su año de nacimiento: "))

#     nacimiento = date(año, mes, dia)
#     hoy = date.today()

#     dias = (hoy - nacimiento).days
#     return dias

# resultado = dias_desde_nacimiento()
# print(f"Han pasado {resultado} dias desde su nacimiento")

#9. Implemente el programa del ejercicio 6 usando un diccionario.

#No logre hacer tampoco este ejercicio profe.
