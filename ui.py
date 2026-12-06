import tkinter as tk
from tkinter import ttk, messagebox
from vector3d import Vector3D
from geometry import Plane, Line, Sphere, line_plane_intersection, line_sphere_intersection
from renderer3d import Renderer3D

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Advanced 3D Calculator & Visualizer")
        self.root.geometry("900, 650")
        self.root.minsize(750, 550)

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True)

        self.init_vector_tab()
        self.init_geometry_tab()
        self.init_visualizer_tab()
        self.init_matrix_tab()

    def init_vector_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Vector Operations")

        # Vector A
        frame_a = ttk.LabelFrame(tab, text="Vector A")
        frame_a.pack(fill="x", padx=10, pady=5)
        self.ax = self.create_entry_row(frame_a, "X:", "1")
        self.ay = self.create_entry_row(frame_a, "Y:", "2")
        self.az = self.create_entry_row(frame_a, "Z:", "3")

        # Vector B
        frame_b = ttk.LabelFrame(tab, text="Vector B")
        frame_b.pack(fill="x", padx=10, pady=5)
        self.bx = self.create_entry_row(frame_b, "X:", "4")
        self.by = self.create_entry_row(frame_b, "Y:", "5")
        self.bz = self.create_entry_row(frame_b, "Z:", "6")

        # Operations buttons
        btn_frame = ttk.Frame(tab)
        btn_frame.pack(fill="x", padx=10, pady=10)
        
        ttk.Button(btn_frame, text="A + B", command=lambda: self.calc_vectors("add")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="A - B", command=lambda: self.calc_vectors("sub")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Dot Product", command=lambda: self.calc_vectors("dot")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Cross Product", command=lambda: self.calc_vectors("cross")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Angle (A, B)", command=lambda: self.calc_vectors("angle")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Magnitude A", command=lambda: self.calc_vectors("mag_a")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Distance(A, B)", command=lambda: self.calc_vectors("dist")).pack(side="left", padx=2)
        ttk.Button(btn_frame, text="Normalize A", command=lambda: self.calc_vectors("norm_a")).pack(side="left", padx=2)

        # Results
        frame_res = ttk.LabelFrame(tab, text="Result")
        frame_res.pack(fill="both", expand=True, padx=10, pady=5)
        self.vec_result_lbl = ttk.Label(frame_res, text="Perform an operation above.", font=("Courier", 12))
        self.vec_result_lbl.pack(padx=10, pady=10, anchor="nw")

    def init_geometry_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Intersections")

        # Line
        f_line = ttk.LabelFrame(tab, text="Line (Origin and Direction)")
        f_line.pack(fill="x", padx=10, pady=5)
        self.lx = self.create_entry_row(f_line, "Origin X:", "0")
        self.ly = self.create_entry_row(f_line, "Origin Y:", "0")
        self.lz = self.create_entry_row(f_line, "Origin Z:", "0")
        self.ldx = self.create_entry_row(f_line, "Dir X:", "1")
        self.ldy = self.create_entry_row(f_line, "Dir Y:", "1")
        self.ldz = self.create_entry_row(f_line, "Dir Z:", "1")

        # Plane
        f_plane = ttk.LabelFrame(tab, text="Plane (Point on plane and Normal vector)")
        f_plane.pack(fill="x", padx=10, pady=5)
        self.px = self.create_entry_row(f_plane, "Point X:", "0")
        self.py = self.create_entry_row(f_plane, "Point Y:", "0")
        self.pz = self.create_entry_row(f_plane, "Point Z:", "5")
        self.pdx = self.create_entry_row(f_plane, "Normal X:", "0")
        self.pdy = self.create_entry_row(f_plane, "Normal Y:", "0")
        self.pdz = self.create_entry_row(f_plane, "Normal Z:", "1")

        # Sphere
        f_sphere = ttk.LabelFrame(tab, text="Sphere (Center and Radius)")
        f_sphere.pack(fill="x", padx=10, pady=5)
        self.sx = self.create_entry_row(f_sphere, "Center X:", "0")
        self.sy = self.create_entry_row(f_sphere, "Center Y:", "0")
        self.sz = self.create_entry_row(f_sphere, "Center Z:", "5")
        self.sr = self.create_entry_row(f_sphere, "Radius:", "2")

        btn_frame = ttk.Frame(tab)
        btn_frame.pack(padx=10, pady=10)
        ttk.Button(btn_frame, text="Line-Plane Intersection", command=self.calc_plane_intersection).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Line-Sphere Intersection", command=self.calc_sphere_intersection).pack(side="left", padx=5)

        f_res = ttk.LabelFrame(tab, text="Intersection Result")
        f_res.pack(fill="both", expand=True, padx=10, pady=5)
        self.geo_result_lbl = ttk.Label(f_res, text="Run calculation to find intersection.", font=("Courier", 12))
        self.geo_result_lbl.pack(padx=10, pady=10, anchor="nw")

    def init_visualizer_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="3D Visualizer")

        control_frame = ttk.Frame(tab)
        control_frame.pack(side="left", fill="y", padx=10, pady=10)

        ttk.Label(control_frame, text="Shape:").pack(anchor="w")
        self.shape_var = tk.StringVar(value="Cube")
        ttk.Radiobutton(control_frame, text="Cube", variable=self.shape_var, value="Cube", command=self.redraw).pack(anchor="w")
        ttk.Radiobutton(control_frame, text="Pyramid", variable=self.shape_var, value="Pyramid", command=self.redraw).pack(anchor="w")
        ttk.Radiobutton(control_frame, text="Octahedron", variable=self.shape_var, value="Octahedron", command=self.redraw).pack(anchor="w")

        ttk.Separator(control_frame, orient="horizontal").pack(fill="x", pady=10)
        
        ttk.Button(control_frame, text="Rotate Left (+Y)", command=lambda: self.rotate_view(0, 15, 0)).pack(fill="x", pady=2)
        ttk.Button(control_frame, text="Rotate Right (-Y)", command=lambda: self.rotate_view(0, -15, 0)).pack(fill="x", pady=2)
        ttk.Button(control_frame, text="Rotate Up (-X)", command=lambda: self.rotate_view(-15, 0, 0)).pack(fill="x", pady=2)
        ttk.Button(control_frame, text="Rotate Down (+X)", command=lambda: self.rotate_view(15, 0, 0)).pack(fill="x", pady=2)
        ttk.Button(control_frame, text="Roll Left (+Z)", command=lambda: self.rotate_view(0, 0, 15)).pack(fill="x", pady=2)
        ttk.Button(control_frame, text="Roll Right (-Z)", command=lambda: self.rotate_view(0, 0, -15)).pack(fill="x", pady=2)

        ttk.Separator(control_frame, orient="horizontal").pack(fill="x", pady=10)
        ttk.Button(control_frame, text="Zoom In", command=lambda: self.zoom_view(1.2)).pack(fill="x", pady=2)
        ttk.Button(control_frame, text="Zoom Out", command=lambda: self.zoom_view(0.8)).pack(fill="x", pady=2)

        self.renderer = Renderer3D(width=500, height=500)
        self.canvas = tk.Canvas(tab, width=500, height=500, bg="white")
        self.canvas.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.redraw()

    def init_matrix_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Matrix 3x3")

        f_mat = ttk.LabelFrame(tab, text="Enter 3x3 Matrix")
        f_mat.pack(fill="x", padx=10, pady=10)

        self.m_entries = []
        for r in range(3):
            row_entries = []
            row_f = ttk.Frame(f_mat)
            row_f.pack(pady=2)
            for c in range(3):
                e = ttk.Entry(row_f, width=6)
                default_val = "1" if r == c else "0"
                e.insert(0, default_val)
                e.pack(side="left", padx=3)
                row_entries.append(e)
            self.m_entries.append(row_entries)

        btn_frame = ttk.Frame(tab)
        btn_frame.pack(padx=10, pady=10)
        ttk.Button(btn_frame, text="Calculate Determinant", command=self.calc_matrix_det).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Calculate Trace", command=self.calc_matrix_trace).pack(side="left", padx=5)

        f_res = ttk.LabelFrame(tab, text="Matrix Result")
        f_res.pack(fill="both", expand=True, padx=10, pady=5)
        self.mat_result_lbl = ttk.Label(f_res, text="Perform an operation above.", font=("Courier", 12))
        self.mat_result_lbl.pack(padx=10, pady=10, anchor="nw")

    def create_entry_row(self, parent, label_text, default_val):
        f = ttk.Frame(parent)
        f.pack(side="left", padx=5, pady=2)
        ttk.Label(f, text=label_text).pack(side="left", padx=2)
        e = ttk.Entry(f, width=6)
        e.insert(0, default_val)
        e.pack(side="left", padx=2)
        return e

    def get_vec_from_entries(self, x_e, y_e, z_e):
        return Vector3D(float(x_e.get()), float(y_e.get()), float(z_e.get()))

    def calc_vectors(self, op):
        try:
            a = self.get_vec_from_entries(self.ax, self.ay, self.az)
            b = self.get_vec_from_entries(self.bx, self.by, self.bz)
            
            if op == "add":
                res = a + b
                text = f"A + B = {res}"
            elif op == "sub":
                res = a - b
                text = f"A - B = {res}"
            elif op == "dot":
                res = a.dot(b)
                text = f"A • B = {res:.4f}"
            elif op == "cross":
                res = a.cross(b)
                text = f"A × B = {res}"
            elif op == "angle":
                res = a.angle_between(b)
                text = f"Angle(A, B) = {res:.2f}°"
            elif op == "mag_a":
                res = a.magnitude()
                text = f"|A| = {res:.4f}"
            elif op == "dist":
                res = a.distance_to(b)
                text = f"Distance(A, B) = {res:.4f}"
            elif op == "norm_a":
                res = a.normalize()
                text = f"Normalized(A) = {res}"
            else:
                text = "Unknown operation"
            
            self.vec_result_lbl.config(text=text)
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def calc_plane_intersection(self):
        try:
            line_orig = self.get_vec_from_entries(self.lx, self.ly, self.lz)
            line_dir = self.get_vec_from_entries(self.ldx, self.ldy, self.ldz)
            plane_pt = self.get_vec_from_entries(self.px, self.py, self.pz)
            plane_norm = self.get_vec_from_entries(self.pdx, self.pdy, self.pdz)

            line = Line(line_orig, line_dir)
            plane = Plane(plane_pt, plane_norm)

            pt, msg = line_plane_intersection(line, plane)
            if pt:
                self.geo_result_lbl.config(text=f"Plane Intersection found at:\n{pt}")
            else:
                self.geo_result_lbl.config(text=f"No Plane Intersection:\n{msg}")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def calc_sphere_intersection(self):
        try:
            line_orig = self.get_vec_from_entries(self.lx, self.ly, self.lz)
            line_dir = self.get_vec_from_entries(self.ldx, self.ldy, self.ldz)
            sphere_center = self.get_vec_from_entries(self.sx, self.sy, self.sz)
            radius = float(self.sr.get())

            line = Line(line_orig, line_dir)
            sphere = Sphere(sphere_center, radius)

            points, msg = line_sphere_intersection(line, sphere)
            if points:
                res_str = "Sphere Intersection(s) found at:\n"
                for i, p in enumerate(points):
                    res_str += f"  Point {i+1}: {p}\n"
                self.geo_result_lbl.config(text=res_str)
            else:
                self.geo_result_lbl.config(text=f"No Sphere Intersection:\n{msg}")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def calc_matrix_det(self):
        try:
            m = [[float(self.m_entries[r][c].get()) for c in range(3)] for r in range(3)]
            # Calculate determinant of 3x3 matrix
            det = (
                m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) -
                m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) +
                m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
            )
            self.mat_result_lbl.config(text=f"Determinant = {det:.4f}")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def calc_matrix_trace(self):
        try:
            m = [[float(self.m_entries[r][c].get()) for c in range(3)] for r in range(3)]
            trace = m[0][0] + m[1][1] + m[2][2]
            self.mat_result_lbl.config(text=f"Trace = {trace:.4f}")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def rotate_view(self, dx, dy, dz):
        self.renderer.angle_x += dx
        self.renderer.angle_y += dy
        self.renderer.angle_z += dz
        self.redraw()

    def zoom_view(self, factor):
        self.renderer.zoom *= factor
        self.redraw()

    def redraw(self):
        self.canvas.delete("all")
        shape = self.shape_var.get()
        if shape == "Cube":
            vertices, edges = self.renderer.get_cube_wireframe(size=2.0)
        elif shape == "Pyramid":
            vertices, edges = self.renderer.get_pyramid_wireframe(size=2.0)
        else:
            vertices, edges = self.renderer.get_octahedron_wireframe(size=2.0)

        projected_verts = [self.renderer.project(v) for v in vertices]

        for edge in edges:
            p1 = projected_verts[edge[0]]
            p2 = projected_verts[edge[1]]
            self.canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill="blue", width=2)

        for i, p in enumerate(projected_verts):
            self.canvas.create_oval(p[0]-3, p[1]-3, p[0]+3, p[1]+3, fill="red")
