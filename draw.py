import math
from DobotEDU import *

CX, CY = 220.0, 0.0   # Center of hexagon on paper
R = 40.0              # Side length in mm
Z_DRAW = -45.0        # Replace with your pen-touch Z value
Z_UP = Z_DRAW + 20.0  # Safe lift height

# 6 corners + back to corner 0 to close the shape
pts = [
    (CX + R * math.cos(math.radians(a)), CY + R * math.sin(math.radians(a)))
    for a in range(0, 361, 60)
]

magician.ptp(mode=2, x=pts[0][0], y=pts[0][1], z=Z_UP, r=0)    # Approach above P1
for x, y in pts:
    magician.ptp(mode=2, x=x, y=y, z=Z_DRAW, r=0)              # Draw straight edges (mode=2 = MOVL)
magician.ptp(mode=2, x=pts[0][0], y=pts[0][1], z=Z_UP, r=0)    # Lift pen safely