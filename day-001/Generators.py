gen = (x**2 for x in range(10))
print(gen) 
print(next(gen))
print(next(gen))
print(next(gen))

def contador(n):
    for i in range(n):
        yield i

for x in contador(7):
    print(x)

print(type(gen))