import time

my_time = int(input("Enter Your Time In Seconds : "))
if my_time <=0:
    print("Time can't be -ve")
    my_time = int(input("Enter Your Time In Seconds : "))

print("countdown started")

for x in range(my_time,0,-1):
    sec = x%60
    minutes = int(x/60)%60
    hrs = int(x/3600)
    print(f"{hrs:02}:{minutes:02}:{sec:02}")
    time.sleep(1)

print("Hello Again")