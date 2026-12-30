# version: Python3
import sys
from DobotEDU import *
import threading
import time

sys.path.insert(0,r"C:\Users\PC-Robot-2\Documents\DobotProject\pydobotlab-0.2.2.2")
from pydobotlab import Magician

LOADER_PORT="COM4"
SORTER_PORT="COM3"

IR_PORT=3
COLOR_PORT=1

block_placed=threading.Event()
sort_done=threading.Event()

# ENTER PICKUP COORDINATES
x2,y2,z2=() # B2
x3,y3,z3=() # B3
x4,y4,z4=() # B4

# INITIALIZATION
loader=Magician(port=LOADER_PORT,auto_start_queue=False,verbose=False)
sorter=Magician(port=SORTER_PORT,auto_start_queue=False,verbose=False)

loader.connect()
sorter.connect()

loader.set_device_withl(enable=True,version=0)

sorter.set_infrared_sensor(IR_PORT,True,1)
sorter.set_color_sensor(COLOR_PORT,True,1)
sorter.set_conveyor(0,False,0)

sorter.ptp(2,208.8,-30.7,119.2,0) # SORTER HOME


# DOBOT 1 - LOADING

def load_blocks():

    # BLOCK 1

    loader.ptp(2,259.1,0,-8.5,0) # SAFE POSITION
    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,799.5) # RAIL TO TRAY

    loader.ptp(2,259.1,0,-8.5,0) # ABPICK B1
    loader.ptp(2,259.1,0,-132.0,0) # ATPICK B1

    loader.set_endeffector_suctioncup(enable=True,on=True)
    time.sleep(1)

    loader.ptp(2,259.1,0,-8.5,0) # ABPICK

    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,992.0) # RAIL TO CONVEYOR

    loader.ptp(1,-45.8,-265.1,60.6,0) # ABPLACE
    loader.ptp(2,-45.8,-265.1,-83.5,0) # ATPLACE

    loader.set_endeffector_suctioncup(enable=True,on=False)
    time.sleep(1)

    loader.ptp(2,-45.8,-265.1,60.6,0) # ABPLACE
    loader.ptp(1,259.1,0,-8.5,0) # SAFE POSITION
    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,0) # RAIL HOME

    block_placed.set()
    sort_done.wait()
    sort_done.clear()

    # BLOCK 2

    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,799.5) # RAIL TO TRAY

    loader.ptp(2,x2,y2,-8.5,0) # ABPICK B2
    loader.ptp(2,x2,y2,z2,0) # ATPICK B2

    loader.set_endeffector_suctioncup(enable=True,on=True)
    time.sleep(1)

    loader.ptp(2,x2,y2,-8.5,0) # ABPICK
    loader.ptp(2,259.1,0,-8.5,0) # SAFE POSITION

    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,992.0) # RAIL TO CONVEYOR

    loader.ptp(1,-45.8,-265.1,60.6,0) # ABPLACE
    loader.ptp(2,-45.8,-265.1,-83.5,0) # ATPLACE

    loader.set_endeffector_suctioncup(enable=True,on=False)
    time.sleep(1)

    loader.ptp(2,-45.8,-265.1,60.6,0) # ABPLACE
    loader.ptp(1,259.1,0,-8.5,0) # SAFE POSITION
    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,0) # RAIL HOME

    block_placed.set()
    sort_done.wait()
    sort_done.clear()

    # BLOCK 3

    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,799.5) # RAIL TO TRAY

    loader.ptp(2,x3,y3,-8.5,0) # ABPICK B3
    loader.ptp(2,x3,y3,z3,0) # ATPICK B3

    loader.set_endeffector_suctioncup(enable=True,on=True)
    time.sleep(1)

    loader.ptp(2,x3,y3,-8.5,0) # ABPICK
    loader.ptp(2,259.1,0,-8.5,0) # SAFE POSITION

    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,992.0) # RAIL TO CONVEYOR

    loader.ptp(1,-45.8,-265.1,60.6,0) # ABPLACE
    loader.ptp(2,-45.8,-265.1,-83.5,0) # ATPLACE

    loader.set_endeffector_suctioncup(enable=True,on=False)
    time.sleep(1)

    loader.ptp(2,-45.8,-265.1,60.6,0) # ABPLACE
    loader.ptp(1,259.1,0,-8.5,0) # SAFE POSITION
    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,0) # RAIL HOME

    block_placed.set()
    sort_done.wait()
    sort_done.clear()

    # BLOCK 4

    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,799.5) # RAIL TO TRAY

    loader.ptp(2,x4,y4,-8.5,0) # ABPICK B4
    loader.ptp(2,x4,y4,z4,0) # ATPICK B4

    loader.set_endeffector_suctioncup(enable=True,on=True)
    time.sleep(1)

    loader.ptp(2,x4,y4,-8.5,0) # ABPICK
    loader.ptp(2,259.1,0,-8.5,0) # SAFE POSITION

    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,992.0) # RAIL TO CONVEYOR

    loader.ptp(1,-45.8,-265.1,60.6,0) # ABPLACE
    loader.ptp(2,-45.8,-265.1,-83.5,0) # ATPLACE

    loader.set_endeffector_suctioncup(enable=True,on=False)
    time.sleep(1)

    loader.ptp(2,-45.8,-265.1,60.6,0) # ABPLACE
    loader.ptp(1,259.1,0,-8.5,0) # SAFE POSITION
    loader.set_ptpwithl_cmd(2,259.1,0,-8.5,0,0) # RAIL HOME

    block_placed.set()
    sort_done.wait()
    sort_done.clear()


# DOBOT 2 - COLOUR SORTING

def sort_blocks():

    for i in range(4):

        # WAIT FOR BLOCK
        block_placed.wait()
        block_placed.clear()

        # CONVEYOR ON
        sorter.set_conveyor(0,True,-9000)

        # PROXIMITY DETECTION
        while True:
            if sorter.get_infrared_sensor(IR_PORT)==1:
                sorter.set_conveyor(0,False,0) # CONVEYOR OFF
                break
            time.sleep(0.1)

        # PICK FROM CONVEYOR

        sorter.ptp(1,185.2,94.8,79.6,0) # ABPICK
        sorter.ptp(2,185.2,94.8,12.3,0) # ATPICK

        sorter.set_endeffector_suctioncup(enable=True,on=True)
        time.sleep(1)

        sorter.ptp(2,185.2,94.8,79.6,0) # ABPICK

        # PLACE AT COLOUR SENSOR

        sorter.ptp(2,270.7,-7.8,79.7,0) # ABPLACE
        sorter.ptp(2,270.7,-7.8,14.3,0) # ATPLACE

        sorter.set_endeffector_suctioncup(enable=True,on=False)
        time.sleep(1)

        sorter.ptp(2,270.7,-7.8,79.7,0) # ABPLACE

        # COLOUR DETECTION

        time.sleep(2)
        red,green,blue=sorter.get_color_sensor()

        # PICK FROM COLOUR SENSOR

        sorter.ptp(2,270.7,-7.8,14.3,0) # ATPICK

        sorter.set_endeffector_suctioncup(enable=True,on=True)
        time.sleep(1)

        sorter.ptp(2,270.7,-7.8,79.7,0) # ABPICK

        # RED BIN

        if red>green and red>blue:

            sorter.ptp(1,128.0,-238.6,79.7,0) # ABPLACE
            sorter.ptp(2,128.0,-234.0,-43.8,0) # ATPLACE

            sorter.set_endeffector_suctioncup(enable=True,on=False)
            time.sleep(1)

            sorter.ptp(2,128.0,-238.6,79.7,0) # ABPLACE

        # GREEN BIN

        elif green>red and green>blue:

            sorter.ptp(1,73.1,-234.0,93.5,0) # ABPLACE
            sorter.ptp(2,73.1,-234.0,-42.5,0) # ATPLACE

            sorter.set_endeffector_suctioncup(enable=True,on=False)
            time.sleep(1)

            sorter.ptp(2,73.1,-234.0,93.5,0) # ABPLACE

        # BLUE BIN

        elif blue>red and blue>green:

            sorter.ptp(1,-0.1,-234.0,97.9,0) # ABPLACE
            sorter.ptp(2,-0.1,-234.0,-42.5,0) # ATPLACE

            sorter.set_endeffector_suctioncup(enable=True,on=False)
            time.sleep(1)

            sorter.ptp(2,-0.1,-234.0,97.9,0) # ABPLACE

        # REJECT BIN

        else:

            sorter.ptp(1,60.9,-272.1,90.4,0) # ABPLACE
            sorter.ptp(2,60.9,-272.1,-42.8,0) # ATPLACE

            sorter.set_endeffector_suctioncup(enable=True,on=False)
            time.sleep(1)

            sorter.ptp(2,60.9,-272.1,90.4,0) # ABPLACE

        sorter.ptp(1,208.8,-30.7,119.2,0) # HOME

        sort_done.set()

        print("Block",i+1,"completed")


# START BOTH ROBOTS

sorter_thread=threading.Thread(target=sort_blocks)
sorter_thread.start()

load_blocks()

sorter_thread.join()

print("Sorting completed")