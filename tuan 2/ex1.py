# cau1
x=42
y=42
print((x*60)+y)
# cau2
a=10
print(a/1.61)
# cau3
time=x*60+y
distance=a/1.61
print("Van toc cua ban la: ", distance/time, "miles per second")
print("Van toc cua ban la: ", (distance/time)*60, "miles per minute")
#cau 4
import time
currenr=time.time()
day=currenr//(24*3600)
print("so ngay tu 1/1/1970 den bay gio la: ", day)
remaining=currenr%(24*3600)
hour=remaining//3600
print("so gio la: ", hour)
minute=(remaining%3600)//60
print("so phut la: ", minute)
second=(remaining%3600)%60
print("so giay la: ", second)