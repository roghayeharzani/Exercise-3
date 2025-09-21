
import random


n = int(input("طول آرایه را وارد کنید: "))


my_list = random.sample(range(1, 101), n)

print("آرایه تصادفی غیرتکراری:", my_list)
