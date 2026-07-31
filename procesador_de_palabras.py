"""Escribe un programa que lea palabras o números hasta que el usuario 
ingrese un espacio en blanco. Cada entrada debe convertirse a mayúsculas
y mostrarse. Si la entrada es numérica, conviértela a cadena antes de 
convertir a mayúsculas. Usa una función principal, manejo de 
excepciones y un contador de palabras procesadas. """

def main():
    contador = 0
    while True:
        entrada = input("Palabra o número (espacio termina): ")
        
        # Si presiona espacio o solo Enter, o incluye espacios vacíos, termina el programa
        if entrada.strip() == "":
            break
            
        try:
            if entrada.isdigit():
                entrada = str(entrada)
            print(entrada.upper())
            contador += 1
        except Exception as e:
            print("Error:", e)

    print("Programa terminado")
    print("Cantidad de palabras procesadas:", contador)

main()