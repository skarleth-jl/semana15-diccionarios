# Crear un diccionario con información personal
informacion_personal = {
    "nombre": "Carlos Pérez",
    "edad": 28,
    "ciudad": "Quito",
    "profesion": "Ingeniero de Software"
}

# Imprimir el diccionario inicial
print("Diccionario inicial:")
print(informacion_personal)

# Acceder y modificar el valor de la clave "ciudad"
informacion_personal["ciudad"] = "Guayaquil"

# Agregar una nueva clave-valor "ocupacion"
informacion_personal["ocupacion"] = "Desarrollador Web"

# Verificar si la clave "telefono" existe
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "0987654321"

# Eliminar la clave "edad"
informacion_personal.pop("edad")

# Imprimir el diccionario final
print("\nDiccionario final:")
print(informacion_personal)