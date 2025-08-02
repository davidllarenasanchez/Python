# -------------------------------------
# -------------------------------------
# -------------------------------------
# Ejemplo  Lectura de archivos

archivo = open("datos.txt", "r")
contenido = archivo.read()
print(contenido)
archivo.close()


# -------------------------------------
# -------------------------------------
# -------------------------------------
# Ejemplo  Escritura de archivos

archivo = open("datos.txt", "w")
archivo.write("Hola, mundo!")
archivo.close()

# -------------------------------------
# -------------------------------------
# -------------------------------------
# Ejemplo  Lectura de archivos CON WITH

with open("datos.txt", "r") as archivo:
    contenido = archivo.read()
    print(contenido)