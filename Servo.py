"""
Servo module courtesy of Freenove Robot Dog Kit for Raspberry Pi

Modifed by Maxx Ibarra
8-29-2025
"""
from PCA9685 import PCA9685
import time 

class Servo:
    def __init__(self):
        self.angleMin=18
        self.angleMax=162
        self.pwm = PCA9685(address=0x40, debug=True)   
        self.pwm.setPWMFreq(50)               # Set the cycle frequency of PWM
    

    #Convert the input angle to the value of pca9685
    def map(self,value,fromLow,fromHigh,toLow,toHigh):
        return (toHigh-toLow)*(value-fromLow) / (fromHigh-fromLow) + toLow
    
    
    def setServoAngle(self,channel, angle):
        if angle < self.angleMin:
            angle = self.angleMin
        elif angle >self.angleMax:
            angle=self.angleMax
        date=self.map(angle,0,180,102,512)
        #print(date,date/4096*0.02)
        self.pwm.setPWM(channel, 0, int(date))
 

# Main program logic follows:
if __name__ == '__main__':
    
    try:
        S=Servo()
        while(True):
            for i in range(16):                 # Iterate through all 16 servo ports
                S.setServoAngle(i, 90)

    except BaseException as ex:
        print(f"Exception {ex} in code")

    finally:
        print("Shutting down...")


           
        
        


        
        
        
        
