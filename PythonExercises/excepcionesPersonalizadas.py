def funcion():
    # Código que puede generar una excepción personalizada
    if 1>0:
        raise Exception("Descripción del error")


try:
    funcion()
except Exception as e:
    print(f"Error: {str(e)}")
    #Podemos utilizar la f-string (formateo de cadenas) para incrustar variables directamente dentro de una cadena de texto
    # f"texto" sirve para que muestre Error: Descripción del error en vez del literal: Error: {str(e)}


