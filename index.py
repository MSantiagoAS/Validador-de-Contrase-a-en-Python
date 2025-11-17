contraseña = input("Por favor, ingrese su contraseña: ")


while len(contraseña) < 8:
    print("La contraseña debe tener al menos 8 caracteres.")
    contraseña = input("Por favor, ingrese su contraseña nuevamente: ")
print("Contraseña guardada.")   
intentos = 0
x = input("Ingrese su contraseña: ")

while x != contraseña:
    print("Contraseña incorrecta.")
    x = input("Ingrese su contraseña nuevamente: ")
    intentos += 1
    print(f'Intentos restantes: {3 - intentos} \nintentos realizados: {intentos}')
    if intentos >= 3:
        print("Has excedido el número máximo de intentos.")
        break
if x == contraseña:
    print("Contraseña correcta. Acceso concedido.")
