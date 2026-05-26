"""
Physical Constants
All units are SI unless otherwise specified.
"""

# -----------------------
# Math constants
# -----------------------

PI = 3.14

# -----------------------
# Gravity
# -----------------------

G = 9.81  # m/s^2

# -----------------------
# Water properties (20°C)
# -----------------------

WATER_DENSITY = 998.2  # kg/m^3
WATER_DYNAMIC_VISCOSITY = 1.004e-3  # Pa·s
WATER_KINEMATIC_VISCOSITY = 1.004e-6  # m^2/s

# -----------------------
# Air properties (dry air)
# -----------------------

AIR_DENSITY = 1.225  # kg/m^3
AIR_GAS_CONSTANT = 287.05  # J/kg/K

# -----------------------
# Manning roughness (typical)
# -----------------------

MANNING_CONCRETE = 0.013
MANNING_EARTH_CHANNEL = 0.03
MANNING_NATURAL_STREAM = 0.035

# -----------------------
# Numerical settings
# -----------------------

EPS = 1e-7
MAX_ITER = 100