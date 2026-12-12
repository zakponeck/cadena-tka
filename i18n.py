"""Textos del bot en español, inglés y polaco.

Un solo canal de juego acepta los idiomas mezclados. Los mensajes
para un jugador salen en su idioma personal (/cadena mi-idioma);
si no eligió, en el idioma de su palabra; si encaja en varios
diccionarios, en el idioma por defecto del canal (español).
"""

TEXTOS = {
    "es": {
        "error_no_es_palabra": "Escribe una sola palabra, solo letras.",
        "error_muy_corta": "La palabra es muy corta (mínimo {minimo} letras).",
        "error_turno_repetido": "No puedes jugar dos veces seguidas, espera a otro jugador.",
        "error_letra_incorrecta": "La palabra debe empezar con la letra «{letra}».",
        "error_repetida": "Esa palabra ya se usó en esta cadena.",
        "error_no_diccionario": "Esa palabra no está en ninguno de los diccionarios del canal.",
        "cadena_rota": "💥 ¡Cadena rota! Modo estricto: la cadena empieza de nuevo. Cualquiera puede poner la primera palabra.",
        "nuevo_record": "🏆 ¡Nuevo récord del canal! Cadena de {longitud} palabras.",
        "hito_cadena": "🔗 Cadena de {longitud} palabras. Siguiente letra: «{letra}».",
        "cadena_iniciada": '🔗 **¡Cadena iniciada!**\nPrimera palabra: **{palabra}**\nSiguiente letra: **{letra}**\nEscribe una palabra que empiece con esa letra. Idiomas en este canal: {idiomas}.\nElige tu idioma de respuesta con **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Cadena: {longitud} · Siguiente letra: **{letra}** · 🔥 racha {racha} · +{puntos} pts',
        "jugada_invalida": '❌ **{palabra}** — {razon} Siguiente letra: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 ¡Nuevo récord del canal!',
        "cadena_reiniciada": "🔄 Cadena reiniciada. Cualquiera puede poner la primera palabra.",
        "mi_idioma_confirmacion": "✅ Listo: te responderé en **español**.",
        "mi_idioma_auto": "✅ Listo: te responderé en el idioma de tu palabra (automático).",
        "idiomas_canal_confirmacion": "Idioma(s) habilitado(s) en el canal: **{idiomas}**. Cadena reiniciada; cualquiera puede poner la primera palabra.",
        "modo_estricto_on": "Modo estricto **activado**: un error rompe la cadena. 💥",
        "modo_estricto_off": "Modo estricto **desactivado**: el error se marca y la cadena sigue.",
        "solo_admin": "Solo un administrador puede hacer eso.",
        "canal_sin_juego": "Este canal no tiene el juego activo. Usa /cadena iniciar.",
        "idiomas_validos": "Idiomas válidos: {idiomas}.",
        "palabra_agregada": "✅ **{palabra}** agregada al diccionario ({idiomas}): ya cuenta como válida.",
        "palabra_quitada": "🚫 **{palabra}** quitada del diccionario ({idiomas}): ya no cuenta.",
        "palabra_sin_cambio": "ℹ️ **{palabra}** ya estaba así ({idiomas}); sin cambios.",
        "palabra_invalida": "Escribe una sola palabra, solo letras.",
        "reglas_titulo": "🔗 Cadena TKA — Reglas",
        "reglas": (
            "• **Un solo canal, idiomas mezclados:** puedes jugar en "
            "**español, polaco e inglés** en la misma cadena. Una palabra "
            "vale si está en cualquiera de los diccionarios habilitados.\n"
            "• Escribe una palabra que empiece con la **última letra** de la anterior.\n"
            "• Sin repetir palabras en la misma cadena.\n"
            "• No puedes jugar dos veces seguidas.\n"
            "• Mínimo **{minimo} letras** y debe existir en el diccionario "
            "(palabras inventadas no cuentan).\n"
            "• Los acentos no importan (á = a, ż = z, ł = l), pero la **ñ** "
            "es distinta de la n.\n"
            "• Puntos: 1 por letra, +5 si la palabra tiene 8+ letras.\n"
            "• Un error corta tu racha personal.\n"
            "• Elige tu idioma de respuesta con **/cadena mi-idioma** "
            "Si no eliges, te respondo en el "
            "idioma de tu palabra.\n\n"
            "**Este canal:** idiomas {idiomas} · modo estricto: {estricto}\n"
            "Comandos: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "sin activar en este canal",
        "racha_actual": "🔥 Racha actual: **{valor}** aciertos seguidos",
        "mejor_racha": "⭐ Mejor racha: **{valor}**",
        "puntos": "🏅 Puntos: **{valor}**",
        "aciertos_errores": "✅ Aciertos: {aciertos} · ❌ Errores: {errores}",
        "cadena_canal": "🔗 Cadena actual del canal: **{longitud}** (récord: {record})",
        "top_titulo": "🏆 Cadena TKA — Líderes",
        "top_vacio": "Todavía no hay puntos. ¡A jugar!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** puntos (mejor racha {mejor_racha})",
        "record_canal": "Récord de este canal",
        "record_servidor": "Récord del servidor",
        "palabras": "{valor} palabras",
    },
    "en": {
        "error_no_es_palabra": "Write a single word, letters only.",
        "error_muy_corta": "That word is too short (minimum {minimo} letters).",
        "error_turno_repetido": "You can't play twice in a row, wait for another player.",
        "error_letra_incorrecta": "The word must start with the letter “{letra}”.",
        "error_repetida": "That word was already used in this chain.",
        "error_no_diccionario": "That word is not in any of this channel's dictionaries.",
        "cadena_rota": "💥 Chain broken! Strict mode: the chain starts over. Anyone can play the first word.",
        "nuevo_record": "🏆 New channel record! Chain of {longitud} words.",
        "hito_cadena": "🔗 Chain of {longitud} words. Next letter: “{letra}”.",
        "cadena_iniciada": '🔗 **Chain started!**\nFirst word: **{palabra}**\nNext letter: **{letra}**\nWrite a word that starts with that letter. Languages in this channel: {idiomas}.\nChoose your reply language with **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Chain: {longitud} · Next letter: **{letra}** · 🔥 streak {racha} · +{puntos} pts',
        "jugada_invalida": '❌ **{palabra}** — {razon} Next letter: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 New channel record!',
        "cadena_reiniciada": "🔄 Chain reset. Anyone can play the first word.",
        "mi_idioma_confirmacion": "✅ Done: I'll reply to you in **English**.",
        "mi_idioma_auto": "✅ Done: I'll reply in the language of your word (automatic).",
        "idiomas_canal_confirmacion": "Language(s) enabled in this channel: **{idiomas}**. Chain reset; anyone can play the first word.",
        "modo_estricto_on": "Strict mode **on**: a mistake breaks the chain. 💥",
        "modo_estricto_off": "Strict mode **off**: mistakes are marked and the chain goes on.",
        "solo_admin": "Only an administrator can do that.",
        "canal_sin_juego": "This channel doesn't have the game active. Use /cadena iniciar.",
        "idiomas_validos": "Valid languages: {idiomas}.",
        "palabra_agregada": "✅ **{palabra}** added to the dictionary ({idiomas}): it now counts.",
        "palabra_quitada": "🚫 **{palabra}** removed from the dictionary ({idiomas}): it no longer counts.",
        "palabra_sin_cambio": "ℹ️ **{palabra}** was already like that ({idiomas}); no changes.",
        "palabra_invalida": "Write a single word, letters only.",
        "reglas_titulo": "🔗 Cadena TKA — Rules",
        "reglas": (
            "• **One channel, mixed languages:** you can play in "
            "**Spanish, Polish and English** in the same chain. A word "
            "counts if it's in any of the enabled dictionaries.\n"
            "• Write a word that starts with the **last letter** of the previous one.\n"
            "• No repeating words in the same chain.\n"
            "• You can't play twice in a row.\n"
            "• Minimum **{minimo} letters** and it must exist in the dictionary "
            "(made-up words don't count).\n"
            "• Accents don't matter (á = a, ż = z, ł = l), but **ñ** "
            "is different from n.\n"
            "• Points: 1 per letter, +5 if the word has 8+ letters.\n"
            "• A mistake cuts your personal streak.\n"
            "• Choose your reply language with **/cadena mi-idioma** "
            "If you don't choose, I'll reply "
            "in the language of your word.\n\n"
            "**This channel:** languages {idiomas} · strict mode: {estricto}\n"
            "Commands: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "not active in this channel",
        "racha_actual": "🔥 Current streak: **{valor}** correct in a row",
        "mejor_racha": "⭐ Best streak: **{valor}**",
        "puntos": "🏅 Points: **{valor}**",
        "aciertos_errores": "✅ Correct: {aciertos} · ❌ Mistakes: {errores}",
        "cadena_canal": "🔗 Current channel chain: **{longitud}** (record: {record})",
        "top_titulo": "🏆 Cadena TKA — Leaders",
        "top_vacio": "No points yet. Let's play!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** points (best streak {mejor_racha})",
        "record_canal": "This channel's record",
        "record_servidor": "Server record",
        "palabras": "{valor} words",
    },
    "pl": {
        "error_no_es_palabra": "Wpisz jedno słowo, tylko litery.",
        "error_muy_corta": "To słowo jest za krótkie (minimum {minimo} liter).",
        "error_turno_repetido": "Nie możesz grać dwa razy z rzędu, poczekaj na innego gracza.",
        "error_letra_incorrecta": "Słowo musi zaczynać się na literę „{letra}”.",
        "error_repetida": "To słowo już wystąpiło w tym łańcuchu.",
        "error_no_diccionario": "Tego słowa nie ma w żadnym słowniku tego kanału.",
        "cadena_rota": "💥 Łańcuch przerwany! Tryb ścisły: łańcuch zaczyna się od nowa. Każdy może podać pierwsze słowo.",
        "nuevo_record": "🏆 Nowy rekord kanału! Łańcuch {longitud} słów.",
        "hito_cadena": "🔗 Łańcuch {longitud} słów. Następna litera: „{letra}”.",
        "cadena_iniciada": '🔗 **Łańcuch rozpoczęty!**\nPierwsze słowo: **{palabra}**\nNastępna litera: **{letra}**\nWpisz słowo zaczynające się na tę literę. Języki na tym kanale: {idiomas}.\nWybierz język odpowiedzi komendą **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Łańcuch: {longitud} · Następna litera: **{letra}** · 🔥 seria {racha} · +{puntos} pkt',
        "jugada_invalida": '❌ **{palabra}** — {razon} Następna litera: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Nowy rekord kanału!',
        "cadena_reiniciada": "🔄 Łańcuch zresetowany. Każdy może podać pierwsze słowo.",
        "mi_idioma_confirmacion": "✅ Gotowe: będę odpowiadać Ci po **polsku**.",
        "mi_idioma_auto": "✅ Gotowe: będę odpowiadać w języku Twojego słowa (automatycznie).",
        "idiomas_canal_confirmacion": "Język(i) włączony(e) na tym kanale: **{idiomas}**. Łańcuch zresetowany; każdy może podać pierwsze słowo.",
        "modo_estricto_on": "Tryb ścisły **włączony**: błąd przerywa łańcuch. 💥",
        "modo_estricto_off": "Tryb ścisły **wyłączony**: błąd jest oznaczany, a łańcuch trwa dalej.",
        "solo_admin": "Tylko administrator może to zrobić.",
        "canal_sin_juego": "Na tym kanale gra nie jest aktywna. Użyj /cadena iniciar.",
        "idiomas_validos": "Dostępne języki: {idiomas}.",
        "palabra_agregada": "✅ **{palabra}** dodano do słownika ({idiomas}): już się liczy.",
        "palabra_quitada": "🚫 **{palabra}** usunięto ze słownika ({idiomas}): już się nie liczy.",
        "palabra_sin_cambio": "ℹ️ **{palabra}** już tak było ({idiomas}); bez zmian.",
        "palabra_invalida": "Wpisz jedno słowo, tylko litery.",
        "reglas_titulo": "🔗 Cadena TKA — Zasady",
        "reglas": (
            "• **Jeden kanał, języki mieszane:** możesz grać po "
            "**hiszpańsku, polsku i angielsku** w tym samym łańcuchu. "
            "Słowo liczy się, jeśli jest w którymkolwiek włączonym słowniku.\n"
            "• Wpisz słowo zaczynające się na **ostatnią literę** poprzedniego.\n"
            "• Bez powtarzania słów w tym samym łańcuchu.\n"
            "• Nie możesz grać dwa razy z rzędu.\n"
            "• Minimum **{minimo} liter** i słowo musi istnieć w słowniku "
            "(wymyślone słowa się nie liczą).\n"
            "• Akcenty nie mają znaczenia (á = a, ż = z, ł = l), ale **ñ** "
            "to inna litera niż n.\n"
            "• Punkty: 1 za literę, +5 jeśli słowo ma 8+ liter.\n"
            "• Błąd przerywa Twoją osobistą serię.\n"
            "• Wybierz język odpowiedzi komendą **/cadena mi-idioma** "
            "Jeśli nie wybierzesz, "
            "odpowiem w języku Twojego słowa.\n\n"
            "**Ten kanał:** języki {idiomas} · tryb ścisły: {estricto}\n"
            "Komendy: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "nieaktywna na tym kanale",
        "racha_actual": "🔥 Aktualna seria: **{valor}** poprawnych z rzędu",
        "mejor_racha": "⭐ Najlepsza seria: **{valor}**",
        "puntos": "🏅 Punkty: **{valor}**",
        "aciertos_errores": "✅ Poprawne: {aciertos} · ❌ Błędy: {errores}",
        "cadena_canal": "🔗 Aktualny łańcuch kanału: **{longitud}** (rekord: {record})",
        "top_titulo": "🏆 Cadena TKA — Liderzy",
        "top_vacio": "Nie ma jeszcze punktów. Grajmy!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** punktów (najlepsza seria {mejor_racha})",
        "record_canal": "Rekord tego kanału",
        "record_servidor": "Rekord serwera",
        "palabras": "{valor} słów",
    },
    "ro": {
        "error_no_es_palabra": "Scrie un singur cuvânt, doar litere.",
        "error_muy_corta": "Cuvântul este prea scurt (minim {minimo} litere).",
        "error_turno_repetido": "Nu poți juca de două ori la rând, așteaptă alt jucător.",
        "error_letra_incorrecta": "Cuvântul trebuie să înceapă cu litera „{letra}”.",
        "error_repetida": "Cuvântul a fost deja folosit în acest lanț.",
        "error_no_diccionario": "Cuvântul nu este în niciun dicționar al canalului.",
        "cadena_rota": "💥 Lanț rupt! Mod strict: lanțul începe din nou. Oricine poate pune primul cuvânt.",
        "nuevo_record": "🏆 Nou record al canalului! Lanț de {longitud} cuvinte.",
        "hito_cadena": "🔗 Lanț de {longitud} cuvinte. Litera următoare: „{letra}”.",
        "cadena_iniciada": '🔗 **Lanț început!**\nPrimul cuvânt: **{palabra}**\nUrmătoarea literă: **{letra}**\nScrie un cuvânt care începe cu acea literă. Limbi pe acest canal: {idiomas}.\nAlege limba răspunsurilor cu **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Lanț: {longitud} · Următoarea literă: **{letra}** · 🔥 serie {racha} · +{puntos} pct',
        "jugada_invalida": '❌ **{palabra}** — {razon} Următoarea literă: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Record nou al canalului!',
        "cadena_reiniciada": "🔄 Lanț resetat. Oricine poate pune primul cuvânt.",
        "mi_idioma_confirmacion": "✅ Gata: îți voi răspunde în **română**.",
        "mi_idioma_auto": "✅ Gata: îți voi răspunde în limba cuvântului tău (automat).",
        "idiomas_canal_confirmacion": "Limba/limbile activată(e) pe canal: **{idiomas}**. Lanț resetat; oricine poate pune primul cuvânt.",
        "modo_estricto_on": "Mod strict **activat**: o greșeală rupe lanțul. 💥",
        "modo_estricto_off": "Mod strict **dezactivat**: greșeala se marchează și lanțul continuă.",
        "solo_admin": "Doar un administrator poate face asta.",
        "canal_sin_juego": "Jocul nu este activ pe acest canal. Folosește /cadena iniciar.",
        "idiomas_validos": "Limbi valide: {idiomas}.",
        "reglas_titulo": "🔗 Cadena TKA — Reguli",
        "reglas": (
            "• **Un singur canal, limbi amestecate:** poți juca în orice "
            "limbă activată în același lanț. Un cuvânt este valabil dacă "
            "este în oricare dintre dicționarele activate.\n"
            "• Scrie un cuvânt care începe cu **ultima literă** a celui anterior.\n"
            "• Fără repetarea cuvintelor în același lanț.\n"
            "• Nu poți juca de două ori la rând.\n"
            "• Minim **{minimo} litere** și trebuie să existe în dicționar "
            "(cuvintele inventate nu contează).\n"
            "• Accentele nu contează (á = a, ż = z, ș = s), dar **ñ** "
            "este diferită de n.\n"
            "• Puncte: 1 per literă, +5 dacă cuvântul are 8+ litere.\n"
            "• O greșeală îți taie seria personală.\n"
            "• Alege limba de răspuns cu **/cadena mi-idioma**. Dacă nu "
            "alegi, răspund în limba cuvântului tău.\n\n"
            "**Acest canal:** limbi {idiomas} · mod strict: {estricto}\n"
            "Comenzi: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "neactiv pe acest canal",
        "racha_actual": "🔥 Serie actuală: **{valor}** corecte la rând",
        "mejor_racha": "⭐ Cea mai bună serie: **{valor}**",
        "puntos": "🏅 Puncte: **{valor}**",
        "aciertos_errores": "✅ Corecte: {aciertos} · ❌ Greșeli: {errores}",
        "cadena_canal": "🔗 Lanțul actual al canalului: **{longitud}** (record: {record})",
        "top_titulo": "🏆 Cadena TKA — Lideri",
        "top_vacio": "Încă nu sunt puncte. Să jucăm!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** puncte (cea mai bună serie {mejor_racha})",
        "record_canal": "Recordul acestui canal",
        "record_servidor": "Recordul serverului",
        "palabras": "{valor} cuvinte",
    },
    "fr": {
        "error_no_es_palabra": "Écris un seul mot, lettres uniquement.",
        "error_muy_corta": "Ce mot est trop court (minimum {minimo} lettres).",
        "error_turno_repetido": "Tu ne peux pas jouer deux fois de suite, attends un autre joueur.",
        "error_letra_incorrecta": "Le mot doit commencer par la lettre « {letra} ».",
        "error_repetida": "Ce mot a déjà été utilisé dans cette chaîne.",
        "error_no_diccionario": "Ce mot n'est dans aucun dictionnaire du canal.",
        "cadena_rota": "💥 Chaîne brisée ! Mode strict : la chaîne recommence. N'importe qui peut jouer le premier mot.",
        "nuevo_record": "🏆 Nouveau record du canal ! Chaîne de {longitud} mots.",
        "hito_cadena": "🔗 Chaîne de {longitud} mots. Lettre suivante : « {letra} ».",
        "cadena_iniciada": '🔗 **Chaîne commencée !**\nPremier mot : **{palabra}**\nLettre suivante : **{letra}**\nÉcris un mot qui commence par cette lettre. Langues sur ce canal : {idiomas}.\nChoisis ta langue de réponse avec **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Chaîne : {longitud} · Lettre suivante : **{letra}** · 🔥 série {racha} · +{puntos} pts',
        "jugada_invalida": '❌ **{palabra}** — {razon} Lettre suivante : **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Nouveau record du canal !',
        "cadena_reiniciada": "🔄 Chaîne réinitialisée. N'importe qui peut jouer le premier mot.",
        "mi_idioma_confirmacion": "✅ C'est fait : je te répondrai en **français**.",
        "mi_idioma_auto": "✅ C'est fait : je te répondrai dans la langue de ton mot (automatique).",
        "idiomas_canal_confirmacion": "Langue(s) activée(s) sur le canal : **{idiomas}**. Chaîne réinitialisée ; n'importe qui peut jouer le premier mot.",
        "modo_estricto_on": "Mode strict **activé** : une erreur brise la chaîne. 💥",
        "modo_estricto_off": "Mode strict **désactivé** : l'erreur est marquée et la chaîne continue.",
        "solo_admin": "Seul un administrateur peut faire ça.",
        "canal_sin_juego": "Le jeu n'est pas actif sur ce canal. Utilise /cadena iniciar.",
        "idiomas_validos": "Langues valides : {idiomas}.",
        "reglas_titulo": "🔗 Cadena TKA — Règles",
        "reglas": (
            "• **Un seul canal, langues mélangées :** tu peux jouer dans "
            "toutes les langues activées dans la même chaîne. Un mot "
            "compte s'il est dans l'un des dictionnaires activés.\n"
            "• Écris un mot qui commence par la **dernière lettre** du précédent.\n"
            "• Pas de mots répétés dans la même chaîne.\n"
            "• Tu ne peux pas jouer deux fois de suite.\n"
            "• Minimum **{minimo} lettres** et le mot doit exister dans le "
            "dictionnaire (les mots inventés ne comptent pas).\n"
            "• Les accents ne comptent pas (á = a, ż = z, ç = c), mais **ñ** "
            "est différent de n.\n"
            "• Points : 1 par lettre, +5 si le mot a 8+ lettres.\n"
            "• Une erreur coupe ta série personnelle.\n"
            "• Choisis ta langue de réponse avec **/cadena mi-idioma**. "
            "Sinon, je réponds dans la langue de ton mot.\n\n"
            "**Ce canal :** langues {idiomas} · mode strict : {estricto}\n"
            "Commandes : /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "non activé sur ce canal",
        "racha_actual": "🔥 Série actuelle : **{valor}** corrects de suite",
        "mejor_racha": "⭐ Meilleure série : **{valor}**",
        "puntos": "🏅 Points : **{valor}**",
        "aciertos_errores": "✅ Corrects : {aciertos} · ❌ Erreurs : {errores}",
        "cadena_canal": "🔗 Chaîne actuelle du canal : **{longitud}** (record : {record})",
        "top_titulo": "🏆 Cadena TKA — Leaders",
        "top_vacio": "Pas encore de points. À jouer !",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** points (meilleure série {mejor_racha})",
        "record_canal": "Record de ce canal",
        "record_servidor": "Record du serveur",
        "palabras": "{valor} mots",
    },
    "de": {
        "error_no_es_palabra": "Schreib ein einziges Wort, nur Buchstaben.",
        "error_muy_corta": "Das Wort ist zu kurz (mindestens {minimo} Buchstaben).",
        "error_turno_repetido": "Du kannst nicht zweimal hintereinander spielen, warte auf einen anderen Spieler.",
        "error_letra_incorrecta": "Das Wort muss mit dem Buchstaben „{letra}“ beginnen.",
        "error_repetida": "Dieses Wort wurde in dieser Kette schon benutzt.",
        "error_no_diccionario": "Dieses Wort steht in keinem Wörterbuch des Kanals.",
        "cadena_rota": "💥 Kette gebrochen! Strenger Modus: Die Kette beginnt von vorn. Jeder kann das erste Wort spielen.",
        "nuevo_record": "🏆 Neuer Kanalrekord! Kette aus {longitud} Wörtern.",
        "hito_cadena": "🔗 Kette aus {longitud} Wörtern. Nächster Buchstabe: „{letra}“.",
        "cadena_iniciada": '🔗 **Kette gestartet!**\nErstes Wort: **{palabra}**\nNächster Buchstabe: **{letra}**\nSchreib ein Wort, das mit diesem Buchstaben beginnt. Sprachen in diesem Kanal: {idiomas}.\nWähle deine Antwortsprache mit **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Kette: {longitud} · Nächster Buchstabe: **{letra}** · 🔥 Serie {racha} · +{puntos} Pkt',
        "jugada_invalida": '❌ **{palabra}** — {razon} Nächster Buchstabe: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Neuer Kanalrekord!',
        "cadena_reiniciada": "🔄 Kette zurückgesetzt. Jeder kann das erste Wort spielen.",
        "mi_idioma_confirmacion": "✅ Erledigt: Ich antworte dir auf **Deutsch**.",
        "mi_idioma_auto": "✅ Erledigt: Ich antworte in der Sprache deines Wortes (automatisch).",
        "idiomas_canal_confirmacion": "Aktivierte Sprache(n) im Kanal: **{idiomas}**. Kette zurückgesetzt; jeder kann das erste Wort spielen.",
        "modo_estricto_on": "Strenger Modus **an**: Ein Fehler bricht die Kette. 💥",
        "modo_estricto_off": "Strenger Modus **aus**: Der Fehler wird markiert und die Kette geht weiter.",
        "solo_admin": "Nur ein Administrator kann das tun.",
        "canal_sin_juego": "Das Spiel ist in diesem Kanal nicht aktiv. Benutze /cadena iniciar.",
        "idiomas_validos": "Gültige Sprachen: {idiomas}.",
        "reglas_titulo": "🔗 Cadena TKA — Regeln",
        "reglas": (
            "• **Ein Kanal, gemischte Sprachen:** Du kannst in allen "
            "aktivierten Sprachen in derselben Kette spielen. Ein Wort "
            "zählt, wenn es in einem der aktivierten Wörterbücher steht.\n"
            "• Schreib ein Wort, das mit dem **letzten Buchstaben** des "
            "vorherigen beginnt.\n"
            "• Keine Wiederholungen in derselben Kette.\n"
            "• Du kannst nicht zweimal hintereinander spielen.\n"
            "• Mindestens **{minimo} Buchstaben** und das Wort muss im "
            "Wörterbuch stehen (erfundene Wörter zählen nicht).\n"
            "• Akzente zählen nicht (á = a, ż = z, ß = ss), aber **ñ** "
            "ist ein anderer Buchstabe als n.\n"
            "• Punkte: 1 pro Buchstabe, +5 bei 8+ Buchstaben.\n"
            "• Ein Fehler beendet deine persönliche Serie.\n"
            "• Wähle deine Antwortsprache mit **/cadena mi-idioma**. "
            "Sonst antworte ich in der Sprache deines Wortes.\n\n"
            "**Dieser Kanal:** Sprachen {idiomas} · strenger Modus: {estricto}\n"
            "Befehle: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "in diesem Kanal nicht aktiv",
        "racha_actual": "🔥 Aktuelle Serie: **{valor}** richtige hintereinander",
        "mejor_racha": "⭐ Beste Serie: **{valor}**",
        "puntos": "🏅 Punkte: **{valor}**",
        "aciertos_errores": "✅ Richtig: {aciertos} · ❌ Fehler: {errores}",
        "cadena_canal": "🔗 Aktuelle Kette des Kanals: **{longitud}** (Rekord: {record})",
        "top_titulo": "🏆 Cadena TKA — Bestenliste",
        "top_vacio": "Noch keine Punkte. Los geht's!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** Punkte (beste Serie {mejor_racha})",
        "record_canal": "Rekord dieses Kanals",
        "record_servidor": "Serverrekord",
        "palabras": "{valor} Wörter",
    },
    "pt": {
        "error_no_es_palabra": "Escreve uma só palavra, apenas letras.",
        "error_muy_corta": "A palavra é muito curta (mínimo {minimo} letras).",
        "error_turno_repetido": "Não podes jogar duas vezes seguidas, espera por outro jogador.",
        "error_letra_incorrecta": "A palavra deve começar com a letra «{letra}».",
        "error_repetida": "Essa palavra já foi usada nesta cadeia.",
        "error_no_diccionario": "Essa palavra não está em nenhum dicionário do canal.",
        "cadena_rota": "💥 Cadeia quebrada! Modo estrito: a cadeia recomeça. Qualquer um pode pôr a primeira palavra.",
        "nuevo_record": "🏆 Novo recorde do canal! Cadeia de {longitud} palavras.",
        "hito_cadena": "🔗 Cadeia de {longitud} palavras. Próxima letra: «{letra}».",
        "cadena_iniciada": '🔗 **Cadeia iniciada!**\nPrimeira palavra: **{palabra}**\nPróxima letra: **{letra}**\nEscreve uma palavra que comece com essa letra. Idiomas neste canal: {idiomas}.\nEscolhe o teu idioma de resposta com **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Cadeia: {longitud} · Próxima letra: **{letra}** · 🔥 sequência {racha} · +{puntos} pts',
        "jugada_invalida": '❌ **{palabra}** — {razon} Próxima letra: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Novo recorde do canal!',
        "cadena_reiniciada": "🔄 Cadeia reiniciada. Qualquer um pode pôr a primeira palavra.",
        "mi_idioma_confirmacion": "✅ Pronto: vou responder-te em **português**.",
        "mi_idioma_auto": "✅ Pronto: vou responder no idioma da tua palavra (automático).",
        "idiomas_canal_confirmacion": "Idioma(s) ativado(s) no canal: **{idiomas}**. Cadeia reiniciada; qualquer um pode pôr a primeira palavra.",
        "modo_estricto_on": "Modo estrito **ativado**: um erro quebra a cadeia. 💥",
        "modo_estricto_off": "Modo estrito **desativado**: o erro é marcado e a cadeia continua.",
        "solo_admin": "Só um administrador pode fazer isso.",
        "canal_sin_juego": "Este canal não tem o jogo ativo. Usa /cadena iniciar.",
        "idiomas_validos": "Idiomas válidos: {idiomas}.",
        "palabra_agregada": "✅ **{palabra}** agregada al diccionario ({idiomas}): ya cuenta como válida.",
        "palabra_quitada": "🚫 **{palabra}** quitada del diccionario ({idiomas}): ya no cuenta.",
        "palabra_sin_cambio": "ℹ️ **{palabra}** ya estaba así ({idiomas}); sin cambios.",
        "palabra_invalida": "Escribe una sola palabra, solo letras.",
        "reglas_titulo": "🔗 Cadena TKA — Regras",
        "reglas": (
            "• **Um só canal, idiomas misturados:** podes jogar em todos "
            "os idiomas ativados na mesma cadeia. Uma palavra vale se "
            "estiver em qualquer um dos dicionários ativados.\n"
            "• Escreve uma palavra que comece com a **última letra** da anterior.\n"
            "• Sem repetir palavras na mesma cadeia.\n"
            "• Não podes jogar duas vezes seguidas.\n"
            "• Mínimo **{minimo} letras** e deve existir no dicionário "
            "(palavras inventadas não contam).\n"
            "• Os acentos não importam (á = a, ż = z, ç = c), mas o **ñ** "
            "é diferente do n.\n"
            "• Pontos: 1 por letra, +5 se a palavra tiver 8+ letras.\n"
            "• Um erro corta a tua sequência pessoal.\n"
            "• Escolhe o teu idioma de resposta com **/cadena mi-idioma**. "
            "Se não escolheres, respondo no idioma da tua palavra.\n\n"
            "**Este canal:** idiomas {idiomas} · modo estrito: {estricto}\n"
            "Comandos: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "sem ativar neste canal",
        "racha_actual": "🔥 Sequência atual: **{valor}** acertos seguidos",
        "mejor_racha": "⭐ Melhor sequência: **{valor}**",
        "puntos": "🏅 Pontos: **{valor}**",
        "aciertos_errores": "✅ Acertos: {aciertos} · ❌ Erros: {errores}",
        "cadena_canal": "🔗 Cadeia atual do canal: **{longitud}** (recorde: {record})",
        "top_titulo": "🏆 Cadena TKA — Líderes",
        "top_vacio": "Ainda não há pontos. Vamos jogar!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** pontos (melhor sequência {mejor_racha})",
        "record_canal": "Recorde deste canal",
        "record_servidor": "Recorde do servidor",
        "palabras": "{valor} palavras",
    },
    "it": {
        "error_no_es_palabra": "Scrivi una sola parola, solo lettere.",
        "error_muy_corta": "La parola è troppo corta (minimo {minimo} lettere).",
        "error_turno_repetido": "Non puoi giocare due volte di fila, aspetta un altro giocatore.",
        "error_letra_incorrecta": "La parola deve iniziare con la lettera «{letra}».",
        "error_repetida": "Quella parola è già stata usata in questa catena.",
        "error_no_diccionario": "Quella parola non è in nessun dizionario del canale.",
        "cadena_rota": "💥 Catena rotta! Modalità rigorosa: la catena ricomincia. Chiunque può mettere la prima parola.",
        "nuevo_record": "🏆 Nuovo record del canale! Catena di {longitud} parole.",
        "hito_cadena": "🔗 Catena di {longitud} parole. Prossima lettera: «{letra}».",
        "cadena_iniciada": '🔗 **Catena iniziata!**\nPrima parola: **{palabra}**\nLettera successiva: **{letra}**\nScrivi una parola che inizia con quella lettera. Lingue in questo canale: {idiomas}.\nScegli la tua lingua di risposta con **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Catena: {longitud} · Lettera successiva: **{letra}** · 🔥 serie {racha} · +{puntos} pt',
        "jugada_invalida": '❌ **{palabra}** — {razon} Lettera successiva: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Nuovo record del canale!',
        "cadena_reiniciada": "🔄 Catena azzerata. Chiunque può mettere la prima parola.",
        "mi_idioma_confirmacion": "✅ Fatto: ti risponderò in **italiano**.",
        "mi_idioma_auto": "✅ Fatto: ti risponderò nella lingua della tua parola (automatico).",
        "idiomas_canal_confirmacion": "Lingua/e attivata/e nel canale: **{idiomas}**. Catena azzerata; chiunque può mettere la prima parola.",
        "modo_estricto_on": "Modalità rigorosa **attiva**: un errore rompe la catena. 💥",
        "modo_estricto_off": "Modalità rigorosa **disattiva**: l'errore viene segnato e la catena continua.",
        "solo_admin": "Solo un amministratore può farlo.",
        "canal_sin_juego": "Questo canale non ha il gioco attivo. Usa /cadena iniciar.",
        "idiomas_validos": "Lingue valide: {idiomas}.",
        "reglas_titulo": "🔗 Cadena TKA — Regole",
        "reglas": (
            "• **Un solo canale, lingue miste:** puoi giocare in tutte le "
            "lingue attivate nella stessa catena. Una parola vale se è in "
            "uno qualsiasi dei dizionari attivati.\n"
            "• Scrivi una parola che inizi con l'**ultima lettera** della precedente.\n"
            "• Niente parole ripetute nella stessa catena.\n"
            "• Non puoi giocare due volte di fila.\n"
            "• Minimo **{minimo} lettere** e deve esistere nel dizionario "
            "(le parole inventate non contano).\n"
            "• Gli accenti non contano (á = a, ż = z), ma la **ñ** è "
            "diversa dalla n.\n"
            "• Punti: 1 per lettera, +5 se la parola ha 8+ lettere.\n"
            "• Un errore interrompe la tua serie personale.\n"
            "• Scegli la tua lingua di risposta con **/cadena mi-idioma**. "
            "Se non scegli, rispondo nella lingua della tua parola.\n\n"
            "**Questo canale:** lingue {idiomas} · modalità rigorosa: {estricto}\n"
            "Comandi: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "non attivo in questo canale",
        "racha_actual": "🔥 Serie attuale: **{valor}** corrette di fila",
        "mejor_racha": "⭐ Migliore serie: **{valor}**",
        "puntos": "🏅 Punti: **{valor}**",
        "aciertos_errores": "✅ Corrette: {aciertos} · ❌ Errori: {errores}",
        "cadena_canal": "🔗 Catena attuale del canale: **{longitud}** (record: {record})",
        "top_titulo": "🏆 Cadena TKA — Leader",
        "top_vacio": "Ancora nessun punto. Giochiamo!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** punti (migliore serie {mejor_racha})",
        "record_canal": "Record di questo canale",
        "record_servidor": "Record del server",
        "palabras": "{valor} parole",
    },
    "nl": {
        "error_no_es_palabra": "Schrijf één woord, alleen letters.",
        "error_muy_corta": "Het woord is te kort (minimaal {minimo} letters).",
        "error_turno_repetido": "Je kunt niet twee keer achter elkaar spelen, wacht op een andere speler.",
        "error_letra_incorrecta": "Het woord moet beginnen met de letter „{letra}”.",
        "error_repetida": "Dat woord is al gebruikt in deze keten.",
        "error_no_diccionario": "Dat woord staat in geen enkel woordenboek van het kanaal.",
        "cadena_rota": "💥 Keten gebroken! Strikte modus: de keten begint opnieuw. Iedereen kan het eerste woord spelen.",
        "nuevo_record": "🏆 Nieuw kanaalrecord! Keten van {longitud} woorden.",
        "hito_cadena": "🔗 Keten van {longitud} woorden. Volgende letter: „{letra}”.",
        "cadena_iniciada": '🔗 **Keten gestart!**\nEerste woord: **{palabra}**\nVolgende letter: **{letra}**\nSchrijf een woord dat met die letter begint. Talen in dit kanaal: {idiomas}.\nKies je antwoordtaal met **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Keten: {longitud} · Volgende letter: **{letra}** · 🔥 reeks {racha} · +{puntos} pt',
        "jugada_invalida": '❌ **{palabra}** — {razon} Volgende letter: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Nieuw kanaalrecord!',
        "cadena_reiniciada": "🔄 Keten gereset. Iedereen kan het eerste woord spelen.",
        "mi_idioma_confirmacion": "✅ Klaar: ik antwoord je in het **Nederlands**.",
        "mi_idioma_auto": "✅ Klaar: ik antwoord in de taal van je woord (automatisch).",
        "idiomas_canal_confirmacion": "Ingeschakelde taal/talen in het kanaal: **{idiomas}**. Keten gereset; iedereen kan het eerste woord spelen.",
        "modo_estricto_on": "Strikte modus **aan**: een fout breekt de keten. 💥",
        "modo_estricto_off": "Strikte modus **uit**: de fout wordt gemarkeerd en de keten gaat door.",
        "solo_admin": "Alleen een beheerder kan dat doen.",
        "canal_sin_juego": "Het spel is niet actief in dit kanaal. Gebruik /cadena iniciar.",
        "idiomas_validos": "Geldige talen: {idiomas}.",
        "reglas_titulo": "🔗 Cadena TKA — Regels",
        "reglas": (
            "• **Eén kanaal, gemengde talen:** je kunt in alle "
            "ingeschakelde talen in dezelfde keten spelen. Een woord "
            "telt als het in een van de ingeschakelde woordenboeken staat.\n"
            "• Schrijf een woord dat begint met de **laatste letter** van het vorige.\n"
            "• Geen herhaalde woorden in dezelfde keten.\n"
            "• Je kunt niet twee keer achter elkaar spelen.\n"
            "• Minimaal **{minimo} letters** en het moet in het "
            "woordenboek staan (verzonnen woorden tellen niet).\n"
            "• Accenten tellen niet (á = a, ż = z), maar **ñ** is een "
            "andere letter dan n.\n"
            "• Punten: 1 per letter, +5 bij 8+ letters.\n"
            "• Een fout breekt je persoonlijke reeks.\n"
            "• Kies je antwoordtaal met **/cadena mi-idioma**. Anders "
            "antwoord ik in de taal van je woord.\n\n"
            "**Dit kanaal:** talen {idiomas} · strikte modus: {estricto}\n"
            "Commando's: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "niet actief in dit kanaal",
        "racha_actual": "🔥 Huidige reeks: **{valor}** goed achter elkaar",
        "mejor_racha": "⭐ Beste reeks: **{valor}**",
        "puntos": "🏅 Punten: **{valor}**",
        "aciertos_errores": "✅ Goed: {aciertos} · ❌ Fouten: {errores}",
        "cadena_canal": "🔗 Huidige keten van het kanaal: **{longitud}** (record: {record})",
        "top_titulo": "🏆 Cadena TKA — Ranglijst",
        "top_vacio": "Nog geen punten. Spelen maar!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** punten (beste reeks {mejor_racha})",
        "record_canal": "Record van dit kanaal",
        "record_servidor": "Serverrecord",
        "palabras": "{valor} woorden",
    },
    "tr": {
        "error_no_es_palabra": "Tek kelime yaz, sadece harfler.",
        "error_muy_corta": "Kelime çok kısa (en az {minimo} harf).",
        "error_turno_repetido": "İki kez üst üste oynayamazsın, başka bir oyuncuyu bekle.",
        "error_letra_incorrecta": "Kelime „{letra}” harfiyle başlamalı.",
        "error_repetida": "Bu kelime bu zincirde zaten kullanıldı.",
        "error_no_diccionario": "Bu kelime kanalın hiçbir sözlüğünde yok.",
        "cadena_rota": "💥 Zincir koptu! Katı mod: zincir baştan başlıyor. Herkes ilk kelimeyi koyabilir.",
        "nuevo_record": "🏆 Yeni kanal rekoru! {longitud} kelimelik zincir.",
        "hito_cadena": "🔗 {longitud} kelimelik zincir. Sonraki harf: „{letra}”.",
        "cadena_iniciada": '🔗 **Zincir başladı!**\nİlk kelime: **{palabra}**\nSonraki harf: **{letra}**\nO harfle başlayan bir kelime yaz. Bu kanaldaki diller: {idiomas}.\nYanıt dilini **/cadena mi-idioma** ile seç.',
        "jugada_valida": '✅ **{palabra}** · Zincir: {longitud} · Sonraki harf: **{letra}** · 🔥 seri {racha} · +{puntos} puan',
        "jugada_invalida": '❌ **{palabra}** — {razon} Sonraki harf: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Yeni kanal rekoru!',
        "cadena_reiniciada": "🔄 Zincir sıfırlandı. Herkes ilk kelimeyi koyabilir.",
        "mi_idioma_confirmacion": "✅ Tamam: sana **Türkçe** cevap vereceğim.",
        "mi_idioma_auto": "✅ Tamam: kelimenin dilinde cevap vereceğim (otomatik).",
        "idiomas_canal_confirmacion": "Kanalda etkin dil(ler): **{idiomas}**. Zincir sıfırlandı; herkes ilk kelimeyi koyabilir.",
        "modo_estricto_on": "Katı mod **açık**: hata zinciri koparır. 💥",
        "modo_estricto_off": "Katı mod **kapalı**: hata işaretlenir ve zincir devam eder.",
        "solo_admin": "Bunu sadece bir yönetici yapabilir.",
        "canal_sin_juego": "Bu kanalda oyun aktif değil. /cadena iniciar kullan.",
        "idiomas_validos": "Geçerli diller: {idiomas}.",
        "reglas_titulo": "🔗 Cadena TKA — Kurallar",
        "reglas": (
            "• **Tek kanal, karışık diller:** aynı zincirde etkin tüm "
            "dillerde oynayabilirsin. Bir kelime, etkin sözlüklerden "
            "birinde varsa geçerlidir.\n"
            "• Önceki kelimenin **son harfiyle** başlayan bir kelime yaz.\n"
            "• Aynı zincirde kelime tekrarı yok.\n"
            "• İki kez üst üste oynayamazsın.\n"
            "• En az **{minimo} harf** ve sözlükte olmalı "
            "(uydurma kelimeler sayılmaz).\n"
            "• Aksanlar sayılmaz (á = a, ş = s, ğ = g, ı = i), ama **ñ** "
            "n'den farklı bir harftir.\n"
            "• Puan: harf başına 1, 8+ harfli kelimede +5.\n"
            "• Hata kişisel serini keser.\n"
            "• Cevap dilini **/cadena mi-idioma** ile seç. Seçmezsen "
            "kelimenin dilinde cevap veririm.\n\n"
            "**Bu kanal:** diller {idiomas} · katı mod: {estricto}\n"
            "Komutlar: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "bu kanalda aktif değil",
        "racha_actual": "🔥 Mevcut seri: üst üste **{valor}** doğru",
        "mejor_racha": "⭐ En iyi seri: **{valor}**",
        "puntos": "🏅 Puan: **{valor}**",
        "aciertos_errores": "✅ Doğru: {aciertos} · ❌ Hata: {errores}",
        "cadena_canal": "🔗 Kanalın mevcut zinciri: **{longitud}** (rekor: {record})",
        "top_titulo": "🏆 Cadena TKA — Liderler",
        "top_vacio": "Henüz puan yok. Oynayalım!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** puan (en iyi seri {mejor_racha})",
        "record_canal": "Bu kanalın rekoru",
        "record_servidor": "Sunucu rekoru",
        "palabras": "{valor} kelime",
    },
    "ru": {
        "error_no_es_palabra": "Напиши одно слово, только буквы.",
        "error_muy_corta": "Слово слишком короткое (минимум {minimo} букв).",
        "error_turno_repetido": "Нельзя играть два раза подряд, подожди другого игрока.",
        "error_letra_incorrecta": "Слово должно начинаться с буквы «{letra}».",
        "error_repetida": "Это слово уже было в этой цепочке.",
        "error_no_diccionario": "Этого слова нет ни в одном словаре канала.",
        "cadena_rota": "💥 Цепочка прервана! Строгий режим: цепочка начинается заново. Любой может поставить первое слово.",
        "nuevo_record": "🏆 Новый рекорд канала! Цепочка из {longitud} слов.",
        "hito_cadena": "🔗 Цепочка из {longitud} слов. Следующая буква: «{letra}».",
        "cadena_iniciada": '🔗 **Цепочка началась!**\nПервое слово: **{palabra}**\nСледующая буква: **{letra}**\nНапиши слово, которое начинается с этой буквы. Языки в этом канале: {idiomas}.\nВыбери язык ответов командой **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Цепочка: {longitud} · Следующая буква: **{letra}** · 🔥 серия {racha} · +{puntos} очк.',
        "jugada_invalida": '❌ **{palabra}** — {razon} Следующая буква: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Новый рекорд канала!',
        "cadena_reiniciada": "🔄 Цепочка сброшена. Любой может поставить первое слово.",
        "mi_idioma_confirmacion": "✅ Готово: буду отвечать тебе по-**русски**.",
        "mi_idioma_auto": "✅ Готово: буду отвечать на языке твоего слова (автоматически).",
        "idiomas_canal_confirmacion": "Включённый(е) язык(и) канала: **{idiomas}**. Цепочка сброшена; любой может поставить первое слово.",
        "modo_estricto_on": "Строгий режим **включён**: ошибка прерывает цепочку. 💥",
        "modo_estricto_off": "Строгий режим **выключен**: ошибка отмечается, цепочка продолжается.",
        "solo_admin": "Это может сделать только администратор.",
        "canal_sin_juego": "В этом канале игра не активна. Используй /cadena iniciar.",
        "idiomas_validos": "Доступные языки: {idiomas}.",
        "reglas_titulo": "🔗 Cadena TKA — Правила",
        "reglas": (
            "• **Один канал, смешанные языки:** можно играть на всех "
            "включённых языках в одной цепочке. Слово засчитывается, "
            "если оно есть в любом из включённых словарей.\n"
            "• Напиши слово, начинающееся с **последней буквы** предыдущего.\n"
            "• Без повторов слов в одной цепочке.\n"
            "• Нельзя играть два раза подряд.\n"
            "• Минимум **{minimo} букв** и слово должно быть в словаре "
            "(выдуманные слова не считаются).\n"
            "• Акценты не важны (á = a, ż = z), но **ñ** — другая буква, не n.\n"
            "• Очки: 1 за букву, +5 если в слове 8+ букв.\n"
            "• Ошибка прерывает твою личную серию.\n"
            "• Выбери язык ответов командой **/cadena mi-idioma**. Если "
            "не выберешь, отвечу на языке твоего слова.\n\n"
            "**Этот канал:** языки {idiomas} · строгий режим: {estricto}\n"
            "Команды: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "не активна в этом канале",
        "racha_actual": "🔥 Текущая серия: **{valor}** верных подряд",
        "mejor_racha": "⭐ Лучшая серия: **{valor}**",
        "puntos": "🏅 Очки: **{valor}**",
        "aciertos_errores": "✅ Верно: {aciertos} · ❌ Ошибки: {errores}",
        "cadena_canal": "🔗 Текущая цепочка канала: **{longitud}** (рекорд: {record})",
        "top_titulo": "🏆 Cadena TKA — Лидеры",
        "top_vacio": "Пока нет очков. Играем!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** очков (лучшая серия {mejor_racha})",
        "record_canal": "Рекорд этого канала",
        "record_servidor": "Рекорд сервера",
        "palabras": "{valor} слов",
    },
    "uk": {
        "error_no_es_palabra": "Напиши одне слово, лише літери.",
        "error_muy_corta": "Слово занадто коротке (мінімум {minimo} літер).",
        "error_turno_repetido": "Не можна грати двічі поспіль, зачекай іншого гравця.",
        "error_letra_incorrecta": "Слово має починатися з літери «{letra}».",
        "error_repetida": "Це слово вже було в цьому ланцюжку.",
        "error_no_diccionario": "Цього слова немає в жодному словнику каналу.",
        "cadena_rota": "💥 Ланцюжок перервано! Суворий режим: ланцюжок починається заново. Будь-хто може поставити перше слово.",
        "nuevo_record": "🏆 Новий рекорд каналу! Ланцюжок із {longitud} слів.",
        "hito_cadena": "🔗 Ланцюжок із {longitud} слів. Наступна літера: «{letra}».",
        "cadena_iniciada": '🔗 **Ланцюжок розпочато!**\nПерше слово: **{palabra}**\nНаступна літера: **{letra}**\nНапиши слово, що починається з цієї літери. Мови в цьому каналі: {idiomas}.\nОбери мову відповідей командою **/cadena mi-idioma**.',
        "jugada_valida": '✅ **{palabra}** · Ланцюжок: {longitud} · Наступна літера: **{letra}** · 🔥 серія {racha} · +{puntos} бал.',
        "jugada_invalida": '❌ **{palabra}** — {razon} Наступна літера: **{letra}**',
        "jugada_invalida_sin_letra": '❌ **{palabra}** — {razon}',
        "record_corto": '🏆 Новий рекорд каналу!',
        "cadena_reiniciada": "🔄 Ланцюжок скинуто. Будь-хто може поставити перше слово.",
        "mi_idioma_confirmacion": "✅ Готово: відповідатиму тобі **українською**.",
        "mi_idioma_auto": "✅ Готово: відповідатиму мовою твого слова (автоматично).",
        "idiomas_canal_confirmacion": "Увімкнена(і) мова(и) каналу: **{idiomas}**. Ланцюжок скинуто; будь-хто може поставити перше слово.",
        "modo_estricto_on": "Суворий режим **увімкнено**: помилка перериває ланцюжок. 💥",
        "modo_estricto_off": "Суворий режим **вимкнено**: помилка позначається, ланцюжок триває.",
        "solo_admin": "Це може зробити лише адміністратор.",
        "canal_sin_juego": "У цьому каналі гра не активна. Використай /cadena iniciar.",
        "idiomas_validos": "Доступні мови: {idiomas}.",
        "reglas_titulo": "🔗 Cadena TKA — Правила",
        "reglas": (
            "• **Один канал, змішані мови:** можна грати всіма "
            "ввімкненими мовами в одному ланцюжку. Слово зараховується, "
            "якщо воно є в будь-якому з увімкнених словників.\n"
            "• Напиши слово, що починається з **останньої літери** попереднього.\n"
            "• Без повторів слів в одному ланцюжку.\n"
            "• Не можна грати двічі поспіль.\n"
            "• Мінімум **{minimo} літер** і слово має бути в словнику "
            "(вигадані слова не рахуються).\n"
            "• Акценти не важливі (á = a, ż = z), але **ñ** — інша літера, не n.\n"
            "• Бали: 1 за літеру, +5 якщо у слові 8+ літер.\n"
            "• Помилка перериває твою особисту серію.\n"
            "• Обери мову відповідей командою **/cadena mi-idioma**. Якщо "
            "не обереш, відповім мовою твого слова.\n\n"
            "**Цей канал:** мови {idiomas} · суворий режим: {estricto}\n"
            "Команди: /cadena racha · /cadena top · /cadena mi-idioma"
        ),
        "sin_activar": "не активна в цьому каналі",
        "racha_actual": "🔥 Поточна серія: **{valor}** правильних поспіль",
        "mejor_racha": "⭐ Найкраща серія: **{valor}**",
        "puntos": "🏅 Бали: **{valor}**",
        "aciertos_errores": "✅ Правильно: {aciertos} · ❌ Помилки: {errores}",
        "cadena_canal": "🔗 Поточний ланцюжок каналу: **{longitud}** (рекорд: {record})",
        "top_titulo": "🏆 Cadena TKA — Лідери",
        "top_vacio": "Поки немає балів. Граймо!",
        "top_linea": "{marca} <@{user_id}> — **{puntos}** балів (найкраща серія {mejor_racha})",
        "record_canal": "Рекорд цього каналу",
        "record_servidor": "Рекорд сервера",
        "palabras": "{valor} слів",
    },
}

NOMBRES_IDIOMA = {
    "es": "español",
    "en": "inglés (English)",
    "pl": "polaco (polski)",
    "ro": "rumano (română)",
    "fr": "francés (français)",
    "de": "alemán (Deutsch)",
    "pt": "portugués (português)",
    "it": "italiano",
    "nl": "neerlandés (Nederlands)",
    "tr": "turco (Türkçe)",
    "ru": "ruso (русский)",
    "uk": "ucraniano (українська)",
}


def texto(idioma: str, clave: str, **kwargs) -> str:
    plantilla = TEXTOS.get(idioma, TEXTOS["es"]).get(clave, clave)
    return plantilla.format(**kwargs) if kwargs else plantilla
