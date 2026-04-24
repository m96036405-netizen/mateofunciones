
""" break sentencia que detiene un bucle
sin importar si ya termino """
lista_frutas = ['pera', 'manzana', 'naranja', 'platano']
contador = 0

for i in lista_frutas:
    if i == 'naranja':
        print(f'encontre la {i} ! ')
        break
    contador = contador + 1
    # contador += 1
    print('iteracion', contador)
    print(i)