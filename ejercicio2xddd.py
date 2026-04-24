num_final = int(input('ingrese un numero entero : '))
contador = 1
iterador = 1
total = 1

while iterador <= num_final:
    total = (total * iterador)
    print(total, 'x' , iterador, '=', total)
    iterador += 1
   # contador += 1
    
print('el factorial de', num_final, 'es :', total)