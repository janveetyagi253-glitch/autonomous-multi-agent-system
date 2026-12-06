import unittest
from vector3d import Vector3D
from geometry import Plane, Line, Sphere, line_plane_intersection, line_sphere_intersection

class Test3DCalculator(unittest.TestCase):

    def test_vector_addition(self):
        v1 = Vector3D(1, 2, 3)
        v2 = Vector3D(4, 5, 6)
        res = v1 + v2
        self.assertEqual((res.x, res.y, res.z), (5.0, 7.0, 9.0))

    def test_dot_product(self):
        v1 = Vector3D(1, 2, 3)
        v2 = Vector3D(4, 5, 6)
        self.assertEqual(v1.dot(v2), 32.0)

    def test_cross_product(self):
        v1 = Vector3D(1, 0, 0)
        v2 = Vector3D(0, 1, 0)
        res = v1.cross(v2)
        self.assertEqual((res.x, res.y, res.z), (0.0, 0.0, 1.0))

    def test_magnitude_and_normalization(self):
        v = Vector3D(3, 4, 0)
        self.assertEqual(v.magnitude(), 5.0)
        n = v.normalize()
        self.assertAlmostEqual(n.magnitude(), 1.0)

    def test_distance(self):
        v1 = Vector3D(0, 0, 0)
        v2 = Vector3D(3, 4, 0)
        self.assertEqual(v1.distance_to(v2), 5.0)

    def test_line_plane_intersection(self):
        plane = Plane(Vector3D(0, 0, 5), Vector3D(0, 0, 1))
        line = Line(Vector3D(0, 0, 0), Vector3D(0, 0, 1))
        
        pt, msg = line_plane_intersection(line, plane)
        self.assertIsNotNone(pt)
        self.assertAlmostEqual(pt.z, 5.0)

    def test_line_sphere_intersection(self):
        sphere = Sphere(Vector3D(0, 0, 5), 2.0)
        line = Line(Vector3D(0, 0, 0), Vector3D(0, 0, 1))
        points, msg = line_sphere_intersection(line, sphere)
        self.assertEqual(len(points), 2)
        self.assertAlmostEqual(points[0].z, 3.0)
        self.assertAlmostEqual(points[1].z, 7.0)

if __name__ == '__main__':
    unittest.main()
