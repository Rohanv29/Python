# def gen():
#     for i in range(1000):
#         yield i
# g=gen()
# print(g)
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# GEN NUMBERS FROM 1 TO N
# def gen(n):
#     for i in range(1,n+1):
#         yield i
# g=gen(5)
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))

def fibo(n):
    a,b=0,1
    for i in range(n):
        yield a
        a,b=b,a+b
f=fibo(7)
print(list(fibo(7)))

# def fibo(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#         yield fact
# print(list(fibo(5)))

# sq=(x*x for x in range(1,5))
# print(sq)
# print(next(sq))
# print(list(sq))

# def mul():
#     for i in range(1,50):
#         if i %5 ==0:
#             yield i
# m=mul()
# print(list(m))