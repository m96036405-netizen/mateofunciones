num1 = int(input('ingrese el primer numero:'))
num2 = int(input('ingrese el segundo numero:'))

if num1 < num2:
   print('el numero mayor es', num2)
elif num1 > num2:
    print('el numero mayor es', num1)
elif num1 == num2:
    print('los dos numeros son iguales')
else:
    print('numeros invalidos xddd')