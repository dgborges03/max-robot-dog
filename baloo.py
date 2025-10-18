"""
Maxx Ibarra
Quadrupedal Robot Control
8-28-2025
"""

import traceback
import time
import math

from Servo import *

class Legs():
    """
    Wrapper object for legs on a quadrupedal robot
    """
    def __init__(self):

        # List of joint actuator IDs [Hip, Shoulder, Elbow] specific to PCA9685
        self.leg0 = [0, 1, 2]       # Front Right Leg (FRL)
        self.leg1 = [4, 5, 6]       # Rear Right Leg (RRL)
        self.leg2 = [8, 9, 10]      # Rear Left Leg (RLL)
        self.leg3 = [12, 13, 14]    # Front Left Leg (FLL)

        # Extra lists for sorting of join actuator IDs
        self.hips = [0, 4, 8, 12]
        self.shoulders = [1, 5, 9, 13]
        self.elbows = [2, 6, 10, 14]
        
        # Full list of joint actuator IDs
        self.joints = self.leg0 + self.leg1 + self.leg2 + self.leg3
        # Angle of every joint actuator, based on IDs in self.joints
        self.angles = [90 for i in range(12)]
        
        # Main control method for actuators
        self.actuators = Servo()

        # Main method for sending actuators to specified angle
        self.pose()


    def pose(self):
        """
        poses the quadruped based upon the values of internal list 'angles'

        Arguments:
            angles list[(float)]: Ordered list of angles at each join

        Returns:
            None
        """
        for i, e in enumerate(self.joints):
            self.actuators.setServoAngle(e, self.angles[i])

    def stand(self):
        """
        poses the quadruped in the system default \'standing\' posture

        Arguments:
            None
        
        Returns:
            None
        """
        self.angles = [80, 120, 45, 100, 120, 45, 80, 60, 135, 100, 60, 135]
        self.pose()

    def sploot(self):
        """
        Poses the quadruped in the system default \'sploot\' poosture

        Arguments:
            None
        Returns:
            None
        """
        self.angles = [25, 160, -2, 155, 15, -2, 25, 30, 182, 155, 30, 182]
        self.pose()


if __name__ == "__main__":
    try:
        Legs = Legs()
        
        t0 = time.time()
        while(True):
            Legs.pose()
            if time.time() - t0 > 5:
                break


        
    except BaseException as ex:
        print("Shutting down")
        print(f"Ending due to exception: {repr(ex)}")
        traceback.print_exc()

    finally:
        print("Shutting down")