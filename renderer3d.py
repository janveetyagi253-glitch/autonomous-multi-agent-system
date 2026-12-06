import math
from vector3d import Vector3D

class Renderer3D:
    def __init__(self, width=400, height=400):
        self.width = width
        self.height = height
        self.angle_x = 0.0
        self.angle_y = 0.0
        self.angle_z = 0.0
        self.zoom = 200.0
        
    def rotate_point(self, p: Vector3D):
        # Rotate around X
        rad_x = math.radians(self.angle_x)
        cos_x, sin_x = math.cos(rad_x), math.sin(rad_x)
        y1 = p.y * cos_x - p.z * sin_x
        z1 = p.y * sin_x + p.z * cos_x
        x1 = p.x
        
        # Rotate around Y
        rad_y = math.radians(self.angle_y)
        cos_y, sin_y = math.cos(rad_y), math.sin(rad_y)
        x2 = x1 * cos_y + z1 * sin_y
        z2 = -x1 * sin_y + z1 * cos_y
        y2 = y1

        # Rotate around Z
        rad_z = math.radians(self.angle_z)
        cos_z, sin_z = math.cos(rad_z), math.sin(rad_z)
        x3 = x2 * cos_z - y2 * sin_z
        y3 = x2 * sin_z + y2 * cos_z
        z3 = z2
        
        return Vector3D(x3, y3, z3)

    def project(self, p: Vector3D):
        rotated = self.rotate_point(p)
        # Simple perspective projection
        distance = 5.0
        factor = self.zoom / (distance + rotated.z)
        x_proj = int(self.width / 2 + rotated.x * factor)
        y_proj = int(self.height / 2 - rotated.y * factor)
        return x_proj, y_proj

    def get_cube_wireframe(self, size=1.0):
        s = size / 2
        vertices = [
            Vector3D(-s, -s, -s), Vector3D(s, -s, -s),
            Vector3D(s, s, -s), Vector3D(-s, s, -s),
            Vector3D(-s, -s, s), Vector3D(s, -s, s),
            Vector3D(s, s, s), Vector3D(-s, s, s)
        ]
        edges = [
            (0,1), (1,2), (2,3), (3,0),
            (4,5), (5,6), (6,7), (7,4),
            (0,4), (1,5), (2,6), (3,7)
        ]
        return vertices, edges

    def get_pyramid_wireframe(self, size=1.0):
        s = size / 2
        vertices = [
            Vector3D(-s, -s, -s), Vector3D(s, -s, -s),
            Vector3D(s, -s, s), Vector3D(-s, -s, s),
            Vector3D(0.0, s, 0.0) # Apex
        ]
        edges = [
            (0,1), (1,2), (2,3), (3,0),
            (0,4), (1,4), (2,4), (3,4)
        ]
        return vertices, edges

    def get_octahedron_wireframe(self, size=1.0):
        s = size / 2
        vertices = [
            Vector3D(0, s, 0),   # Top
            Vector3D(0, -s, 0),  # Bottom
            Vector3D(s, 0, 0),   # Right
            Vector3D(-s, 0, 0),  # Left
            Vector3D(0, 0, s),   # Front
            Vector3D(0, 0, -s)   # Back
        ]
        edges = [
            (0,2), (0,3), (0,4), (0,5),
            (1,2), (1,3), (1,4), (1,5),
            (2,4), (4,3), (3,5), (5,2)
        ]
        return vertices, edges
