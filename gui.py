"""
Maxx Ibarra
Manual control for quadruped
8-29-2025
"""

from tkinter import *
from baloo import *

import customtkinter

STAND = [85, 135, 85,     95, 135, 85,    85, 45, 95,     95, 45, 95]
HOME = [90, 90, 90,     90, 90, 90,     90, 90, 90,     90, 90, 90]

def clean(instring):
    """
    Cleans an input string for use with pose()
    
    Arguments:
        str: The user input string to clean for use
    Returns:
        List[float]: A list of 12 float (joint angles)

    Notes: Make this function more robust by adding some error handling in 
        cases where this function adds a NoneType to the output list
    """


    raw_list = instring.split(",")
    joint_angles = []
    allowed_characters = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]
    for raw in raw_list:
        temp_list = []
        for char in raw:
            if char in allowed_characters: temp_list.append(char)
        joint_angles.append(float(''.join(temp_list)))
    return joint_angles


if __name__ == "__main__":

    """
    Main method for running gui for quadrupedal robot. This version 
    mirrors all limbs 1:1 and controls the robot. 

    Arguments:
        None

    Returns: 
        None
    """

    try:
        # Init Hardware
        legs = Legs()

        # Set theme and color
        customtkinter.set_appearance_mode("System")
        customtkinter.set_default_color_theme("blue")

        root = customtkinter.CTk()

        root.title('B4100 Control Panel')
        #root.iconbitmap('~/home/baloo/shared/B4100/Mblem.ico')
        root.geometry('600x350')


        # Joint Sliders
        # Hips Slider
        def j2_cmd(value):
            j2_label.configure(text=f"Hips \n{value:.2f} deg")  
            
            for idx in legs.hips:
                # Logic for joint mirroring
                if idx in legs.leg1 + legs.leg3: write = 180-value
                else: write = value
                legs.angles[legs.joints.index(idx)] = write
            legs.pose()
        
        j2_slide = customtkinter.CTkSlider(root,
            from_=0,
            to=180, 
            orientation='vertical',
            command=j2_cmd
            ) 
        j2_slide.grid(row=1, column=0)
        j2_slide.set(90)
        j2_label = customtkinter.CTkLabel(root, text='Hips \n90 deg',font=("Helvetica", 18))
        j2_label.grid(row=0, column = 0)

        # Shoulders Slider
        def j1_cmd(value):
            j1_label.configure(text=f"Shoulders \n{value:.2f} deg")
            
            for idx in legs.shoulders:
                # Logic for joint mirroring
                if idx in legs.leg0 + legs.leg1: write = 180-value
                else: write = value
                legs.angles[legs.joints.index(idx)] = write
            legs.pose()

        j1_slide = customtkinter.CTkSlider(root,
            from_=0,
            to=180, 
            orientation='vertical',
            command=j1_cmd
            ) 
        j1_slide.grid(row=1, column=1)
        j1_slide.set(90)
        j1_label = customtkinter.CTkLabel(root, text='Shoulders \n90 deg',font=("Helvetica", 18))
        j1_label.grid(row=0, column = 1)

        # Elbows Slider
        def j0_cmd(value):
            j0_label.configure(text=f"Elbows \n{value:.2f} deg")
            
            for idx in legs.elbows:
                # Logic for joint mirroring
                if idx in legs.leg0 + legs.leg1: write = 180-value
                else: write = value
                legs.angles[legs.joints.index(idx)] = write
            legs.pose()
        
        j0_slide = customtkinter.CTkSlider(root,
            from_=0,
            to=180, 
            orientation='vertical',
            command=j0_cmd
            ) 
        j0_slide.grid(row=1, column=2)
        j0_slide.set(90)
        j0_label = customtkinter.CTkLabel(root, text='Elbows \n90 deg',font=("Helvetica", 18))
        j0_label.grid(row=0, column = 2)

        def updateLabels():
            """
            Updates the gui labels based on the current values of legs.angles

            Arguments:
                None
            Returns:
                None
            """
            j0_label.configure(text=f'Elbows \n{legs.angles[0]} deg', font=("Helvetica", 18))
            j0_slide.set(legs.angles[0])
            j1_label.configure(text=f'Shoulders \n{legs.angles[1]} deg', font=("Helvetica", 18))
            j1_slide.set(legs.angles[1])
            j2_label.configure(text=f"Hips \n{legs.angles[2]} deg", font=("Helvetica", 18))
            j2_slide.set(legs.angles[2])
            return

        # GUI Buttons 
        def reset():
            legs.angles = HOME
            updateLabels()
            legs.pose()

        def stand(): 
            legs.stand()
            updateLabels()

        def printPose():
            print(legs.angles)

        def sploot():
            legs.angles = [25, 150, -2, 155, 150, -2, 25, 30, 182, 155, 30, 182]
            updateLabels()
            legs.pose()

        resetButton = customtkinter.CTkButton(root, text="Reset", command=reset)
        resetButton.grid(row=2, column=0)

        printPoseButton = customtkinter.CTkButton(root, text="Print Pose", command=printPose)
        printPoseButton.grid(row=2, column=1)

        standButton = customtkinter.CTkButton(root, text="Stand", command=stand)
        standButton.grid(row=3, column=0)

        splootButton = customtkinter.CTkButton(root, text="Sploot", command=sploot)
        splootButton.grid(row=3, column=1)

        # Modify Grid spacing
        col_count, row_count = root.grid_size()
        for col in range(col_count):
            root.grid_columnconfigure(col, minsize=150)
        

        # Execution Block: 
        while True:
            Running = input("User Input: ")
            # FIXME Sanitize input 
            
            if Running == "quit":
                raise BaseException
            
            elif Running == "pose":
                legs.angles = clean(input("[0, 1, ..., 12] = "))
                legs.pose()

            elif Running == "2step":
                walk_cycle = [
                    [75, 160, 145,  105, 120, 45,   75, 20, 35,     105, 60, 135], # 0 and 2 up, 1 and 3 stand
                    [80, 90, 45,   100, 150, 45,    80, 90, 135,    100, 30, 135], # 0 and 2 forward, 1 and 3 backward
                    [75, 120, 45,   105, 160, 145,  75, 60, 135,    105, 20, 35], # 0 and 2 stand, 1 and 3 up
                    [80, 150, 45,    100, 90, 45,   80, 30, 135,    100, 90, 135], # 0 and 2 backward, 1 and 3 forward

                    # Repeat 
                    [75, 160, 145,  105, 120, 45,   75, 20, 35,     105, 60, 135], # 0 and 2 up, 1 and 3 stand
                    [80, 90, 45,   100, 150, 45,    80, 90, 135,    100, 30, 135], # 0 and 2 forward, 1 and 3 backward
                    [75, 120, 45,   105, 160, 145,  75, 60, 135,    105, 20, 35], # 0 and 2 stand, 1 and 3 up
                    [80, 150, 45,    100, 90, 45,   80, 30, 135,    100, 90, 135], # 0 and 2 backward, 1 and 3 forward

                    # Come to rest
                    [75, 160, 145,  105, 120, 45,   75, 20, 35,     105, 60, 135], # 0 and 2 up, 1 and 3 stand
                    STAND

                    # [80, 150, 45,     100, 150, 45,   80, 30, 135,    100, 30, 135],  # All backward
                    # [80, 90, 45,      100, 90, 45,    80, 90, 135,    100, 90, 135],  # All forward
                    # [75, 160, 145,    105, 160, 145,  75, 20, 35,     105, 20, 35],   # All up
                    # [75, 120, 45,     105, 120, 45,   75, 60, 135,    105, 60, 135]   # Stand
                ]
                    
                for angles in walk_cycle:
                    legs.angles = angles
                    legs.pose()
                    t0 = time.time()
                    while True:
                        # Can add sensor checking or other stuff here
                        if time.time() - t0 > 0.2:
                            break
            
            elif Running == "altstomp":
                walk_cycle = [
                    STAND,  
                    [75, 155, 110,  105, 120, 45,   75, 25, 70,     105, 60, 135],   # Legs 0 (FL) & 2 (RR) up
                    STAND, 
                    [75, 120, 45,   105, 155, 110,  75, 60, 135,    105, 25, 70],  # Legs 1 (RL) & 3 (FR) up
                    STAND
                    # [75, 155, 110,  105, 155, 110,  75, 25, 70,     105, 25, 70]    # All up
                    # [75, 120, 45,   105, 120, 45,   75, 60, 135,    105, 60, 135]   # Stand
                ]

                for angles in walk_cycle:
                    legs.angles = angles
                    legs.pose()
                    t0 = time.time()
                    while True:
                        # Can add sensor checking or other stuff here
                        if time.time() - t0 > 0.3:
                            break

            elif Running == "wiggle":
                walk_cycle = [
                    STAND, 
                    [80, 155, 110,  100, 120, 45,   80, 60, 135,    100, 25, 70],   # Legs 0 & 3 up (Front Left & Front Right)
                    STAND, 
                    [80, 120, 45,   100, 155, 110,  80, 25, 70,     100, 60, 135],  # Legs 1 & 2 up (Rear Left & Rear Right)
                    STAND 
                ]

                for angles in walk_cycle:
                    legs.angles = angles
                    legs.pose()
                    t0 = time.time()
                    while True:
                        # Can add sensor checking or other stuff here
                        if time.time() - t0 > 0.3:
                            break

            elif Running == "4taps":
                walk_cycle = [
                    STAND, 
                    [85, 160, 145,  95, 135, 85,   85, 45, 95,    95, 45, 95],  # Leg 0 up (Front Left)
                    STAND,
                    [85, 135, 85,   95, 160, 145,  85, 45, 95,    95, 45, 95],  # Leg 1 up (Rear Left)
                    STAND,
                    [85, 135, 85,   95, 135, 85,   85, 20, 35,     95, 45, 95],  # Leg 2 up (Rear Right)
                    STAND,
                    [85, 135, 85,   95, 135, 85,   85, 45, 95,    95, 20, 35],   # Leg 3 up (Front Right)
                    STAND,
                    # [75, 160, 145,    105, 160, 145,  75, 20, 35,     105, 20, 35],   # All up
                    # [75, 120, 45,     105, 120, 45,   75, 60, 135,    105, 60, 135]   # Stand
                    # [85, 135, 85,     95, 135, 85,    85, 45, 95,     95, 45, 95]     # Low stand
                ]

                for angles in walk_cycle:
                    legs.angles = angles
                    legs.pose()
                    t0 = time.time()
                    while True:
                        # Can add sensor checking or other stuff here
                        if time.time() - t0 > 0.3:
                            break

            else:  
                # This command runs the gui loop
                root.mainloop()     
                

    except BaseException as ex:
        print("Ending due to exception: %s" % repr(ex))
        traceback.print_exc()

    finally: 
        print("Shutting down!")