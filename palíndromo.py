
def es_palíndromo(texto):
    texto = texto.lower()
    limpio = ""
    for caracter in texto:
        if caracter != " ":
            limpio += caracter
    return limpio == limpio [::-1], limpio

entrada = input("Ingrese una frase: ")
resultado, cadena_limpia = es_palíndromo(entrada)
if resultado:
    print("Es palíndromo")
else: 
    print("No es palíndromo")
print("Longitud de la cadena limpia:", len(cadena_limpia))
