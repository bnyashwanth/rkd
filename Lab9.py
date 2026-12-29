import sys
from DobotEDU import *
import threading
import time

# Allow DobotLab to locate the adapted pydobotlab package
sys.path.insert(
    0,
    r"C:\Users\PC-Robot-2\Documents\DobotProject\pydobotlab-0.2.2.2"
)

from pydobotlab import Magician


# ROBOT PORTS - UNCHANGED
LOADER_PORT = "COM4"
SORTER_PORT = "COM3"

# SENSOR PORTS - UNCHANGED
IR_PORT = 3
COLOR_PORT = 1


# SHARED EVENTS - UNCHANGED
block_placed = threading.Event()
sort_done = threading.Event()


# LOADER COORDINATES - UNCHANGED
L_HOME = (259.1, 0.0, -8.5, 0.0)
L_PICK = (259.1, 0.0, -132.0, 0.0)
L_APPROACH = (-45.8, -265.1, 60.6, 0.0)
L_PLACE = (-45.8, -265.1, -83.5, 0.0)


# SORTER COORDINATES - UNCHANGED
S_HOME = (208.8, -30.7, 119.2, 0.0)

PICK_APPROACH = (185.2, 94.8, 79.6, 0.0)
PICK = (185.2, 94.8, 12.3, 0.0)

COLOR_APPROACH = (270.7, -7.8, 79.7, 0.0)
COLOR_READ = (270.7, -7.8, 14.3, 0.0)


# SORTING BINS - UNCHANGED
BINS = [
    ((128.0, -238.6, 79.7, 0.0),
     (128.0, -234.0, -43.8, 0.0), 2),

    ((73.1, -234.0, 93.5, 0.0),
     (73.1, -234.0, -42.5, 0.0), 1),

    ((-0.1, -234.0, 97.9, 0.0),
     (-0.1, -234.0, -42.5, 0.0), 1),

    ((60.9, -272.1, 90.4, 0.0),
     (60.9, -272.1, -42.8, 0.0), 2)
]


def move(robot, mode, point):
    robot.ptp(mode, *point)


# LOADER THREAD
def load_blocks():

    robot = Magician(
        port=LOADER_PORT,
        auto_start_queue=False,
        verbose=False
    )

    robot.connect()

    robot.set_device_withl(enable=True, version=0)

    while True:

        robot.set_ptpwithl_cmd(2, *L_HOME, 799.5)

        move(robot, 2, L_PICK)

        robot.set_endeffector_suctioncup(
            enable=True,
            on=True
        )

        move(robot, 2, L_HOME)

        robot.set_ptpwithl_cmd(2, *L_HOME, 992.0)

        move(robot, 1, L_APPROACH)

        move(robot, 2, L_PLACE)

        robot.set_endeffector_suctioncup(
            enable=True,
            on=False
        )

        move(robot, 2, L_APPROACH)

        move(robot, 1, L_HOME)

        block_placed.set()

        sort_done.wait()

        sort_done.clear()
        block_placed.clear()


# SORTER THREAD
def sort_blocks():

    robot = Magician(
        port=SORTER_PORT,
        auto_start_queue=False,
        verbose=False
    )

    robot.connect()

    robot.clear_alarm()

    robot.set_infrared_sensor(IR_PORT, True, 1)

    robot.set_color_sensor(COLOR_PORT, True, 1)

    move(robot, 2, S_HOME)

    while True:

        block_placed.wait()

        block_placed.clear()

        time.sleep(0.5)

        robot.set_conveyor(0, True, -9000)

        while robot.get_infrared_sensor(IR_PORT) != 1:
            time.sleep(0.1)

        robot.set_conveyor(0, False, 0)

        move(robot, 1, PICK_APPROACH)

        move(robot, 2, PICK)

        robot.set_endeffector_suctioncup(
            enable=True,
            on=True
        )

        move(robot, 2, PICK_APPROACH)

        move(robot, 2, COLOR_APPROACH)

        move(robot, 2, COLOR_READ)

        time.sleep(1)

        red, green, blue = robot.get_color_sensor()

        bin_number = (
            0 if red > green and red > blue else
            1 if green > red and green > blue else
            2 if blue > red and blue > green else 3
        )

        approach, drop, mode = BINS[bin_number]

        move(robot, 2, COLOR_APPROACH)

        move(robot, 1, approach)

        move(robot, mode, drop)

        robot.set_endeffector_suctioncup(
            enable=True,
            on=False
        )

        move(robot, 2, approach)

        move(robot, 1, S_HOME)

        sort_done.set()


# START BOTH THREADS - ORIGINAL ARCHITECTURE
threading.Thread(
    target=sort_blocks,
    daemon=True
).start()

load_blocks()