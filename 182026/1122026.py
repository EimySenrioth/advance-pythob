# Operadores aritméticos en Python
from unittest import case


a = 10
b = 3

# Suma
suma = a + b
print('Suma:', suma)

# Resta
resta = a - b
print('Resta:', resta)

# Multiplicación
multiplicacion = a * b
print('Multiplicación:', multiplicacion)

# División
division = a / b
print('División:', division)

# División entera, sin la parte decimal
division_entera = a // b
print('División entera:', division_entera)

# Módulo o resto, es util para operacion ciclicas
modulo = a % b
print('Módulo:', modulo)

# Potencia
potencia = a ** b
print('Potencia:', potencia)


#Compuestos
a += 1
print('Suma Compuesta:', a)

#operadores relacionales, sirven para lo logica condicional
print('Mayor que:', a > b)
print('Menor que:', a < b)
print('Mayor o igual que:', a >= b)
print('Menor o igual que:', a <= b)
print('Igual que:', a == b)
print('Diferente que:', a != b)

#Operadores logicos, and, or, not
#a and b ture unicamente si ambos son true
#a or b true si al menos uno es true
#not a es true si a es false y viceversa
# not es uniario, los demas binarios
print('AND:', a > b and a < b)
print('OR:', a > b or a < b)
print('NOT:', not a > b)

#estructura de control if
nota = 75
if nota >= 60:
    print('Aprobado')
else:
    print('Reprobado')

#estructura de control if-elif-else, if anidados
calificacion = 85
if calificacion >= 90:
    print('A')
elif calificacion >= 80:
    print('B')
elif calificacion >= 70:
    print('C')
elif calificacion >= 60:
    print('D')
else:
    print('F')

if calificacion >= 60:
    print('Aprobado con D')

else:
    if calificacion >= 50:
        print('Aprobado con C')
    else:
        print('Reprobado')

#if ternario
print('Aprobado' if calificacion >= 60 else 'Reprobado')
#esto es un camel corto
ingreso = int(input('Ingrese un número: '))
if ingreso == 1:
    print('Uno')
else:
    print('No es uno')
    if ingreso == 2:
        print('Dos')
    else:
        print('No es dos')

#estructura de control, case (similar a switch en otros lenguajes)
opcion = int(input('Ingrese una opción (1-3): '))

#thuthy y falsy
#thuthy: valores que se evaluan como true en un contexto booleano
#falsy: valores que se evaluan como false en un contexto booleano
#falsy: None, False, 0, 0.0, '', [], {}, ()
#thuthy: cualquier otro valor
#ejemplo de thuthy y falsy
if '':
    print('Verdadero')
else:
    print('Falso')


q = 2
#estructura de control while
while q <= 10:
    print('Valor de q:', q)
    q += 2

conitnuar =  True
while conitnuar:
    ingreso = int(input("Ingrese un número entre 1 y 5: "))

    if ingreso >= 1 and ingreso <= 5:
        print('El número ingresado es:', ingreso)
        conitnuar = False #cambia la variable de estado para salir del bucle, 
        #con breark culmina el y ya no se ejecuta el siguiente codigo
        print('El número ingresado no es válido')
print('Fin del programa')

#for estructura de control para iterar sobre una secuencia (lista, tupla, diccionario, conjunto o cadena de texto)
for i in range(5):# para un munero determinado de iteraciones
    print('Iteración número:', i)   