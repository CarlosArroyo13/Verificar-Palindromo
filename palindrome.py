def no_space(texto):
    nuevo_texto = ""
    for char in texto:
        if char != " ":
            nuevo_texto += char
    return nuevo_texto


def reverse(texto):
    texto_al_reves = ""
    for char in texto:
        texto_al_reves = char + texto_al_reves
    return texto_al_reves


def es_palidromo(texto):
    texto = no_space(texto)
    texto_al_reves = reverse(texto)
    return texto.lower() == texto_al_reves.lower()


print(es_palidromo("Amo la paloma"))
print(es_palidromo("Hola mundo"))
print(es_palidromo("Reconocer"))
print(es_palidromo("Somos o no somos"))


# print("reconocer", es_palidromo("reconocer"))
# print("abba", es_palidromo("abba"))
# print("amo la paloma", es_palidromo("amo la paloma"))
# print("hola mundo", es_palidromo("hola mundo"))
