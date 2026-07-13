
#list comprehension
#numbers = [x**2 for x in range(10)]
#print(numbers)

par = [x for x in range(11) if x % 2 == 0]
print(par)

result = ["par" if x % 2 == 0 else "impar" for x in range(5) ]
print(result)

result2 = [(x,y) for x in range(3) for y in range(3)]
print(result2)

pares_filtrados = [(x, y) for x in range(3) for y in range(3) if x != y]
print(pares_filtrados)


words = ["hello", "world", "python", "is", "awesome"]
uppercase_words = [word.upper() for word in words]
print(uppercase_words)