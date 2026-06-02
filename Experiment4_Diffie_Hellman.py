p=23
g=5
a=6
b=15

A=(g**a)%p
B=(g**b)%p

secretA=(B**a)%p
secretB=(A**b)%p

print(secretA, secretB)
