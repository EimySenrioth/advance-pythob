# Data type, enteros, floats, strings, booleans, coplejos

entero = 10
flotante = 10.5
string = "Hola\nMundo \t" 
booleano = True
complejo = 10 + 5j

print(entero)
print(flotante)
print(string)
print(booleano)
print(complejo)

#  tipado dinamico
variable = 5
print(type(variable))
variable = "Hola"
print(type(variable))

#  en python no hay constantes, pero por convencion se usan mayusculas
PI = 3.1416

#print(0.1 + 0.2 == 0.3)  # puede dar falso por la representacion binaria de los numeros flotantes
# los floars tienen una precision limitada en python

# existen otros daors, importando librerias, como Decimal y Fraction para mayor precision en calculos numericos
from decimal import Decimal

# ejemplo con Decimal
num1 = Decimal('0.1')
num2 = Decimal('0.2')
print(num1 + num2 == Decimal('0.3'))  # True

# otro camino es representar visualmente la informacion, redondeo, truncado
