import sys, threading, time
from DobotEDU import *

sys.path.insert(0, r"C:\Users\PC-Robot-2\Documents\DobotProject\pydobotlab-0.2.2.2")
from pydobotlab import Magician

LOADER_PORT, SORTER_PORT, IR_PORT, COLOR_PORT = "COM4", "COM3", 3, 1
block_placed, sort_done = threading.Event(), threading.Event()

L_HOME, L_PICK = (259.1, 0.0, -8.5, 0.0), (259.1, 0.0, -132.0, 0.0)
L_APPROACH, L_PLACE = (-45.8, -265.1, 60.6, 0.0), (-45.8, -265.1, -83.5, 0.0)

S_HOME = (208.8, -30.7, 119.2, 0.0)
PICK_APP, PICK = (185.2, 94.8, 79.6, 0.0), (185.2, 94.8, 12.3, 0.0)
COL_APP, COL_READ = (270.7, -7.8, 79.7, 0.0), (270.7, -7.8, 14.3, 0.0)
BINS = [
    ((128.0, -238.6, 79.7, 0.0), (128.0, -234.0, -43.8, 0.0), 2),
    ((73.1, -234.0, 93.5, 0.0),  (73.1, -234.0, -42.5, 0.0),  1),
    ((-0.1, -234.0, 97.9, 0.0),  (-0.1, -234.0, -42.5, 0.0),  1),
    ((60.9, -272.1, 90.4, 0.0),  (60.9, -272.1, -42.8, 0.0),  2),
]

def connect(port):
    r = Magician(port=port, auto_start_queue=False, verbose=False)
    r.connect()
    return r

def go(r, *moves):
    for mode, pt in moves:
        r.ptp(mode, *pt)

def load_blocks():
    r = connect(LOADER_PORT)
    r.set_device_withl(enable=True, version=0)
    while True:
        r.set_ptpwithl_cmd(2, *L_HOME, 799.5)
        go(r, (2, L_PICK))
        r.set_endeffector_suctioncup(enable=True, on=True)
        go(r, (2, L_HOME))
        r.set_ptpwithl_cmd(2, *L_HOME, 992.0)
        go(r, (1, L_APPROACH), (2, L_PLACE))
        r.set_endeffector_suctioncup(enable=True, on=False)
        go(r, (2, L_APPROACH), (1, L_HOME))
        block_placed.set()
        sort_done.wait()
        sort_done.clear(); block_placed.clear()

def sort_blocks():
    r = connect(SORTER_PORT)
    r.clear_alarm()
    r.set_infrared_sensor(IR_PORT, True, 1)
    r.set_color_sensor(COLOR_PORT, True, 1)
    go(r, (2, S_HOME))
    while True:
        block_placed.wait(); block_placed.clear()
        time.sleep(0.5)
        r.set_conveyor(0, True, -9000)
        while r.get_infrared_sensor(IR_PORT) != 1:
            time.sleep(0.1)
        r.set_conveyor(0, False, 0)
        go(r, (1, PICK_APP), (2, PICK))
        r.set_endeffector_suctioncup(enable=True, on=True)
        go(r, (2, PICK_APP), (2, COL_APP), (2, COL_READ))
        time.sleep(1)
        red, green, blue = r.get_color_sensor()
        idx = 0 if red > green and red > blue else 1 if green > red and green > blue else 2 if blue > red and blue > green else 3
        app, drop, mode = BINS[idx]
        go(r, (2, COL_APP), (1, app), (mode, drop))
        r.set_endeffector_suctioncup(enable=True, on=False)
        go(r, (2, app), (1, S_HOME))
        sort_done.set()

threading.Thread(target=sort_blocks, daemon=True).start()
load_blocks()