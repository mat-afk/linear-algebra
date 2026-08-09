from fields.galois import GF

p = GF(2).vec(1, 1, 1, 1, 1)
k = GF(2).vec(1, 0, 0, 1, 0)
c = p + k

print(c)
