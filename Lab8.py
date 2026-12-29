#version: Python3

from DobotEDU import *
import time

# 5 block pickup positions [x, y, z]
pick_positions = [
    [196.17, -129.00, -35.7],
    [196.17, -100.00, -35.7],
    [196.17, -71.00, -35.7],
    [196.17, -42.00, -35.7],
    [196.17, -13.00, -35.7]
]

# 5 block placement positions [x, y, z]
place_positions = [
    [235.87, -22.54, -35.7],
    [235.87, 0.00, -35.7],
    [235.87, 22.54, -35.7],
    [235.87, 45.08, -35.7],
    [235.87, 67.62, -35.7]
]

safe_z = 11.98

for i in range(5):

    px, py, pz = pick_positions[i]
    dx, dy, dz = place_positions[i]

    # Move above pickup position
    magician.ptp(mode=0, x=px, y=py, z=safe_z, r=0)

    # Move down to block
    magician.ptp(mode=0, x=px, y=py, z=pz, r=0)

    # Turn ON suction cup
    magician.set_endeffector_suctioncup(enable=True, on=True)

    # Wait for suction
    time.sleep(1.0)

    # Lift block
    magician.ptp(mode=0, x=px, y=py, z=safe_z, r=0)

    # Move above placement position
    magician.ptp(mode=0, x=dx, y=dy, z=safe_z, r=0)

    # Move down to place block
    magician.ptp(mode=0, x=dx, y=dy, z=dz, r=0)

    # Turn OFF suction cup
    magician.set_endeffector_suctioncup(enable=True, on=False)

    # Wait for release
    time.sleep(0.5)

    # Move up
    magician.ptp(mode=0, x=dx, y=dy, z=safe_z, r=0)

    # Small delay before next block
    time.sleep(0.5)