# recibe un entero y retorna True si es primo, False en caso contrario.
def es_primo(n):
# definir condiciones
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True
#lo que se va a mostrar
num = int(input("Ingrese un número: "))
if es_primo(num):
    print("El número es primo")
else:
    print("El número no es primo")

