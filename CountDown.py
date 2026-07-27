# Print a countdown before something exciting like launching Happy New Year
import  time
count= int(input("Enter a countDown number; "))

print("\n countdown starts now: ")
for i in range(count,0,-1):
    print(i)
    time.sleep(1)

print("\n WOOOOH HAPPY NEW YEAR")