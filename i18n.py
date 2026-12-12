"""Textos del bot en español, inglés y polaco.

Los mensajes del juego salen en el primer idioma configurado
en el canal; los comandos responden en español por defecto.
"""

TEXTOS = {
    "es": {
        "error_no_es_palabra": "Escribe una sola palabra, solo letras.",
        "error_muy_corta": "La palabra es muy corta (mínimo {minimo} letras).",
        "error_turno_repetido": "No puedes jugar dos veces seguidas, espera a otro jugador.",
        "error_letra_incorrecta": "La palabra debe empezar con la letra «{letra}».",
        "error_repetida": "Esa palabra ya se usó en esta cadena.",
        "error_no_diccionario": "Esa palabra no está en el diccionario.",
        "cadena_rota": "💥 ¡Cadena rota! Modo estricto: la cadena empieza de nuevo. Cualquiera puede poner la primera palabra.",
        "nuevo_record": "🏆 ¡Nuevo récord del canal! Cadena de {longitud} palabras.",
        "hito_cadena": "🔗 Cadena de {longitud} palabras. Siguiente letra: «{letra}».",
        "cadena_iniciada": "🔗 ¡Cadena iniciada! Primera palabra: **{palabra}**. La siguiente debe empezar con «{letra}».",
        "cadena_reiniciada": "🔄 Cadena reiniciada. Cualquiera puede poner la primera palabra.",
    },
    "en": {
        "error_no_es_palabra": "Write a single word, letters only.",
        "error_muy_corta": "That word is too short (minimum {minimo} letters).",
        "error_turno_repetido": "You can't play twice in a row, wait for another player.",
        "error_letra_incorrecta": "The word must start with the letter “{letra}”.",
        "error_repetida": "That word was already used in this chain.",
        "error_no_diccionario": "That word is not in the dictionary.",
        "cadena_rota": "💥 Chain broken! Strict mode: the chain starts over. Anyone can play the first word.",
        "nuevo_record": "🏆 New channel record! Chain of {longitud} words.",
        "hito_cadena": "🔗 Chain of {longitud} words. Next letter: “{letra}”.",
        "cadena_iniciada": "🔗 Chain started! First word: **{palabra}**. The next one must start with “{letra}”.",
        "cadena_reiniciada": "🔄 Chain reset. Anyone can play the first word.",
    },
    "pl": {
        "error_no_es_palabra": "Wpisz jedno słowo, tylko litery.",
        "error_muy_corta": "To słowo jest za krótkie (minimum {minimo} liter).",
        "error_turno_repetido": "Nie możesz grać dwa razy z rzędu, poczekaj na innego gracza.",
        "error_letra_incorrecta": "Słowo musi zaczynać się na literę „{letra}”.",
        "error_repetida": "To słowo już wystąpiło w tym łańcuchu.",
        "error_no_diccionario": "Tego słowa nie ma w słowniku.",
        "cadena_rota": "💥 Łańcuch przerwany! Tryb ścisły: łańcuch zaczyna się od nowa. Każdy może podać pierwsze słowo.",
        "nuevo_record": "🏆 Nowy rekord kanału! Łańcuch {longitud} słów.",
        "hito_cadena": "🔗 Łańcuch {longitud} słów. Następna litera: „{letra}”.",
        "cadena_iniciada": "🔗 Łańcuch rozpoczęty! Pierwsze słowo: **{palabra}**. Następne musi zaczynać się na „{letra}”.",
        "cadena_reiniciada": "🔄 Łańcuch zresetowany. Każdy może podać pierwsze słowo.",
    },
}

NOMBRES_IDIOMA = {
    "es": "español",
    "en": "inglés (English)",
    "pl": "polaco (polski)",
}


def texto(idioma: str, clave: str, **kwargs) -> str:
    plantilla = TEXTOS.get(idioma, TEXTOS["es"]).get(clave, clave)
    return plantilla.format(**kwargs) if kwargs else plantilla
