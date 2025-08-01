#Stephanie Heimbrecht, 6-23-25
#Lab 2 - this code calculates the final velocity

#CITATION- URL: https://flexbooks.ck12.org/cbook/cbse-physics-class-9/section/1.9/primary/lesson/equation-for-velocity-time-relation/
#CITATION- Author: CK-12
#CITATION- Date Written/Posted: 06-01-25
#CITATION- Date Accessed: 6-23-25

intial= float(input("Initial velocity (m/s): "))
accel= float(input("Acceleration (m/s^2): "))
time= float(input("Time (s): "))
final= intial + (accel*time)
print("The final velocity is: ", final)
