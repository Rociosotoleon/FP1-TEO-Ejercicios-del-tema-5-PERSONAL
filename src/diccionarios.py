from collections import Counter


def sustituye_palabras(texto: str, diccionario: dict[str, str]) -> str:
    """Sustituye en el texto las palabras que aparecen en el diccionario como claves por sus valores asociados.

    Parámetros:
        texto: Texto en el que se van a sustituir las palabras.
        diccionario: Diccionario con las palabras a sustituir como claves y las palabras sustitutas como valores.

    Devuelve:
        Texto resultante de las sustituciones.
    """
    palabras = texto.split()
    res = []
    for palabra in palabras:
        if palabra in diccionario:
            res.append(diccionario[palabra])
        else:
            res.append(palabra)
    return " ".join(res)

def indexa_por_iniciales(texto: str) -> dict[str, set[str]]:
    """
    Construye un diccionario que indexa las distintas palabras del texto
    (pasado a minúsculas) por sus iniciales.
    
    Parámetros:
        texto: Texto del que se van a extraer las palabras.
    
    Devuelve:
        Diccionario que asocia a cada inicial el conjunto de palabras
         que comienzan por dicha inicial.
    
    """
    res = {}
    for palabra in texto.lower().split():
        clave = palabra[0]
        if clave not in res:
            res[palabra[0]] = set() 
        else:
            res[palabra[0]].add(palabra) 
    return res
        

def construye_frecuencias_bigramas(texto: str) -> dict[str, float]:
    """
    Construye un diccionario con las frecuencias normalizadas de cada bigrama 
    en el texto dado, ignorando mayúsculas y minúsculas.

    Un bigrama es una secuencia de dos letras consecutivas en el texto.

    Cada frecuencia estará contenida entre 0 y 1.
    
    Parámetros:
        texto: Texto del que se van a contar los bigramas.
    Devuelve:
        Diccionario que asocia a cada bigrama su frecuencia normalizada en el texto.
    """
    res = [] #hay que hacer un COunter, añadimos en una lista todos los bigramas y luego vemos las veces que aparecen
    texto = texto.lower()
    for c1, c2 in zip(texto, texto[1:]): 
        if c1.isalpha() and c2.isalpha():
            res.append(c1 + c2)
    contador = Counter(res)
    freq = {}
    for bigrama, frecuencia in contador.items():
        freq[bigrama] = frecuencia / len(res)
    return freq

def calcula_distancia_media_frecuencias(freq1: dict[str, float], freq2: dict[str, float]) -> float:
    """
    Calcula la distancia media entre las frecuencias normalizadas
    representadas por dos diccionarios de frecuencias.

    Parámetros:
        freq1: Primer diccionario de frecuencias.
        freq2: Segundo diccionario de frecuencias.

    Devuelve:
        Distancia media entre los dos vectores de frecuencias, o 0.0 si ambos diccionarios están vacíos.
    """
    if len(freq1) == 0 or len(freq2) == 0:
        return 0
    
    todos_bigramas= set(freq1).union(set(freq2)) #solo se guardan las claves
    sum = 0
    for bigrama in todos_bigramas:
        sum += abs(freq1.get(bigrama,0) - freq2.get(bigrama, 0))
    media = sum / len(todos_bigramas)
    return media

def identifica_idioma(textos_ejemplo: dict[str, str], texto_a_identificar: str) -> str:
    """
    Identifica el idioma de un texto comparando sus frecuencias de bigramas
    con las frecuencias de bigramas de textos de ejemplo en distintos idiomas.

    Parámetros:
        textos_ejemplo: Diccionario que asocia a cada idioma (por ejemplo 'es') un texto de ejemplo en ese idioma.
        texto_a_identificar: Texto cuyo idioma se quiere identificar.

    Devuelve:
        El idioma identificado del texto.
    """
    res = []
    dicc_frecuencias = construye_frecuencias_bigramas(texto_a_identificar)
    for idioma, texto in textos_ejemplo.items():
        dicc_idioma = construye_frecuencias_bigramas(texto)
        distancia = calcula_distancia_media_frecuencias(dicc_frecuencias, dicc_idioma)
        res.append((distancia, idioma))

    frecuencia_minima = min(res)
    return frecuencia_minima[1]


