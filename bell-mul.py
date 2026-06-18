import math as m
import matplotlib.pyplot as plt
figure = plt.figure()
axes = figure.add_subplot(111)
count = 0
ch = 0
chsum = 0
money = int(input("현재 가지고 있는 돈 : "))
y = [money]
ans = int(input("1:돈다발, 2:돈다발 바닥 : "))
if ans==1:
    pl = 59400
    a = 297000
else:
    pl = 10000
    a = 50000
want = int(input("원하는 돈 : "))
while money <= want:
    count += 1
    ch = m.floor(money / a)
    chsum += ch
    money = money + pl * ch
    print(f"{count}번째 | 만든 개수 : {ch}개 | 현재 금액 : {money}벨")
    y.append(money)

print("목표 금액 달성!")
print(f"지금까지 만든 개수 : {chsum}")
x = list(range(count+1))
axes.plot(x,y)
plt.show()
