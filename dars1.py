s = 0
for i range (1, 31):       
if i % 3 == 0:
       s = s + 1
print(s)


i = 10
while i>= 1:
   print(i)
i = i - 1


n = int(input() )
s = 0
while n > 0:
     s = s + (n % 4)
     n = n // 4
     print(s)
