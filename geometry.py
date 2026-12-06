from vector3d import Vector3D

class Plane:
    def __init__(self, point: Vector3D, normal: Vector3D):
        self.point = point
        self.normal = normal.normalize()

class Line:
    def __init__(self, origin: Vector3D, direction: Vector3D):
        self.origin = origin
        self.direction = direction.normalize()

class Sphere:
    def __init__(self, center: Vector3D, radius: float):
        self.center = center
        self.radius = float(radius)

def line_plane_intersection(line: Line, plane: Plane):
    denominator = plane.normal.dot(line.direction)
    
    if abs(denominator) < 1e-6:
        return None, "Line is parallel to the plane (no intersection)"
    
    numerator = plane.normal.dot(plane.point - line.origin)
    t = numerator / denominator
    
    intersection_point = line.origin + (line.direction * t)
    return intersection_point, "Success"

def line_sphere_intersection(line: Line, sphere: Sphere):
    # Ray-sphere intersection
    m = line.origin - sphere.center
    b = m.dot(line.direction)
    c = m.dot(m) - sphere.radius ** 2
    
    if c > 0 and b > 0:
        return None, "Line originates outside and points away from sphere"
        
    discriminant = b ** 2 - c
    if discriminant < 0:
        return None, "No intersection with sphere"
        
    sqrt_disc = math_sqrt = math_sqrt_helper(discriminant)
    t1 = -b - sqrt_disc
    t2 = -b + sqrt_disc
    
    points = []
    if t1 >= 0:
        points.append(line.origin + line.direction * t1)
    if t2 >= 0 and t2 != t1:
        points.append(line.origin + line.direction * t2)
        
    if not points:
        return None, "Intersection is behind line origin"
        
    return points, "Success"

def math_sqrt_helper(val):
    import math
    return math.sqrt(val)
