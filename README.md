# Validador de Contraseña en Python 🔐

Proyecto simple pero útil: un validador de contraseña hecho en Python.  
El usuario crea una contraseña (mínimo 8 caracteres) y luego debe ingresarla correctamente.  
Tiene 3 intentos para acertar antes de que el sistema lo bloquee.

---

## 🧠 ¿Qué hace este script?

- Pide una contraseña válida (mínimo 8 caracteres).  
- La guarda.  
- Luego pide verificar la contraseña.  
- Si se equivoca:
  - Muestra cuántos intentos quedan.
  - Bloquea después de 3 fallos.
- Si acierta:
  - Muestra “Acceso concedido”.

---

## 📌 Código

```python
contraseña = input("Por favor, ingrese su contraseña: ")

# Validar longitud mínima
while len(contraseña) < 8:
    print("La contraseña debe tener al menos 8 caracteres.")
    contraseña = input("Por favor, ingrese su contraseña nuevamente: ")

print("Contraseña guardada.")

# Intentos
intentos = 0
x = input("Ingrese su contraseña: ")

while x != contraseña:
    intentos += 1
    print("Contraseña incorrecta.")
    print(f"Intentos restantes: {3 - intentos}")

    if intentos >= 3:
        print("Has excedido el número máximo de intentos.")
        break

    x = input("Ingrese su contraseña nuevamente: ")

# Acceso concedido si la contraseña es correcta
if x == contraseña:
    print("Contraseña correcta. Acceso concedido.")
