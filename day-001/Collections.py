from collections import Counter, defaultdict, namedtuple, deque

lista_numeros  = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
c = Counter(lista_numeros)
print(c.most_common(3))

d = defaultdict(int)

d["a"] += 1
print(d)
palabras = ["hola", "mundo", "hola", "python", "python", "python","otorinolaringologo"]

diccionario_palabras = defaultdict(list)

for p in palabras:
    diccionario_palabras[len(p)].append(p)
    print(f"Palabras por longitud: {len(p)} -> {p}")

Personas = namedtuple("Personas", ["nombre", "edad", "ciudad"])

persona1 = Personas("yo",500,"pluton")
print(persona1.nombre)

d = deque([1, 2, 3, 4, 5])
d.append(6)
d.appendleft(0)
print(d)