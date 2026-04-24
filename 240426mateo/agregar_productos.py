def AgregarProducto(nombre, marca, precio):
    producto = f'{nombre} {marca} ${precio}'
    print(f'se agregado {producto} al inventario')
    
# llammos la funcion argumentos
AgregarProducto('teclado', 'mircrosoft', 22500)
AgregarProducto('mouse', 'hp', 15900)
AgregarProducto('monitor', 'asus', 185000)