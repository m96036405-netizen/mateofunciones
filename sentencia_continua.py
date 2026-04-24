# shift + alt + a
""" continue sentencia que salta
    a la siguiente iteracion del bucle
    es util si necesitas omitir ciertas iteraciones
"""
asistencia_alumnos = ['gerald beltran', 'diego calfuñanco', 'matias carvajal', 'aldana crosóstono']
contador = 0

for i in asistencia_alumnos:
    if i == 'matias carvajal':
        print(f'se encuentra ausente el alumno {i} ! ')
        continue
    contador = contador + 1
    # contador += 1
    print('iteracion', contador)
    print(i)