



def calculate_distance(x1, y1, x2, y2):
    """Calculate the distance between two points (x1, y1) and (x2, y2)."""
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
def calculate_bearing(x1, y1, x2, y2):
    """Calculate the bearing from point (x1, y1) to point (x2, y2)."""
    import math
    delta_x = x2 - x1
    delta_y = y2 - y1
    angle = math.degrees(math.atan2(delta_y, delta_x))
    return (angle + 360) % 360  # Normalize to [0, 360) degrees


    
    