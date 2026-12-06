import math

class Vector3D:
    def __init__(self, x=0.0, y=0.0, z=0.0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    def __add__(self, other):
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, scalar):
        return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)

    def __truediv__(self, scalar):
        if scalar == 0:
            raise ValueError("Division by zero")
        return Vector3D(self.x / scalar, self.y / scalar, self.z / scalar)

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other):
        return Vector3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def normalize(self):
        mag = self.magnitude()
        if mag == 0:
            return Vector3D(0, 0, 0)
        return self / mag

    def angle_between(self, other):
        m1 = self.magnitude()
        m2 = other.magnitude()
        if m1 == 0 or m2 == 0:
            raise ValueError("Cannot calculate angle with zero-magnitude vector")
        cos_theta = self.dot(other) / (m1 * m2)
        cos_theta = max(-1.0, min(1.0, cos_theta))
        return math.acos(cos_theta) * (180.0 / math.pi)

    def distance_to(self, other):
        return (self - other).magnitude()

    def __str__(self):
        return f"({self.x:.4f}, {self.y:.4f}, {self.z:.4f})"
