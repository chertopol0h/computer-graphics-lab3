
import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import warnings

# Suppress matplotlib warnings
warnings.filterwarnings("ignore")


class Task3Window:
    def __init__(self, root: tk.Tk, parent):
        self.root = root
        self.parent = parent
        self.root.configure(bg=parent.back_ground)
        self.root.geometry("700x700+500+20")
        self.root.title("task3 - Gradient Triangle")

        # Input frame
        input_frame = tk.Frame(self.root, bg=parent.back_ground)
        input_frame.pack(pady=10, fill=tk.X)

        # Vertex coordinates
        tk.Label(input_frame, text="Vertex Coordinates (0-400):",
                 bg=parent.back_ground, fg="white").grid(row=0, column=0, columnspan=6, pady=5)

        self.vertex_entries = []
        vertex_labels = ["A", "B", "C"]

        for i in range(3):
            tk.Label(input_frame, text=f"Vertex {vertex_labels[i]}:",
                     bg=parent.back_ground, fg="white").grid(row=1, column=i*2, padx=5)

            frame = tk.Frame(input_frame, bg=parent.back_ground)
            frame.grid(row=2, column=i*2, columnspan=2, padx=5, pady=2)

            tk.Label(frame, text="X:", bg=parent.back_ground, fg="white").pack(side=tk.LEFT)
            entry_x = tk.Entry(frame, width=5)
            entry_x.pack(side=tk.LEFT, padx=2)
            entry_x.insert(0, str(100 + i*150))  # Default x values

            tk.Label(frame, text="Y:", bg=parent.back_ground, fg="white").pack(side=tk.LEFT)
            entry_y = tk.Entry(frame, width=5)
            entry_y.pack(side=tk.LEFT, padx=2)
            entry_y.insert(0, "100" if i != 1 else "300")  # Default y values

            self.vertex_entries.append((entry_x, entry_y))

        # Colors
        tk.Label(input_frame, text="Vertex Colors (RGB 0-1):",
                 bg=parent.back_ground, fg="white").grid(row=3, column=0, columnspan=6, pady=5)

        self.color_entries = []
        default_colors = [
            ("1.0", "0.0", "0.0"),    # Red
            ("0.0", "1.0", "0.0"),    # Green
            ("0.0", "0.0", "1.0")     # Blue
        ]

        for i in range(3):
            tk.Label(input_frame, text=f"Color {vertex_labels[i]}:",
                     bg=parent.back_ground, fg="white").grid(row=4, column=i*2, padx=5)

            frame = tk.Frame(input_frame, bg=parent.back_ground)
            frame.grid(row=5, column=i*2, columnspan=2, padx=5, pady=2)

            tk.Label(frame, text="R:", bg=parent.back_ground, fg="white").pack(side=tk.LEFT)
            entry_r = tk.Entry(frame, width=4)
            entry_r.pack(side=tk.LEFT, padx=1)
            entry_r.insert(0, default_colors[i][0])

            tk.Label(frame, text="G:", bg=parent.back_ground, fg="white").pack(side=tk.LEFT)
            entry_g = tk.Entry(frame, width=4)
            entry_g.pack(side=tk.LEFT, padx=1)
            entry_g.insert(0, default_colors[i][1])

            tk.Label(frame, text="B:", bg=parent.back_ground, fg="white").pack(side=tk.LEFT)
            entry_b = tk.Entry(frame, width=4)
            entry_b.pack(side=tk.LEFT, padx=1)
            entry_b.insert(0, default_colors[i][2])

            # Color preview
            preview = tk.Frame(frame, width=20, height=15,
                               bg=self.rgb_to_hex(default_colors[i]))
            preview.pack(side=tk.LEFT, padx=5)

            self.color_entries.append((entry_r, entry_g, entry_b))

        # Button
        self.gradient_button = tk.Button(
            input_frame,
            text="Draw Gradient Triangle",
            command=self.draw_gradient_triangle,
            bg="#555",
            fg="white",
            width=20,
        )
        self.gradient_button.grid(row=6, column=1, columnspan=4, pady=10)

        # Canvas frame
        self.canvas_frame = tk.Frame(self.root)
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def rgb_to_hex(self, color_tuple):
        """Convert RGB tuple (0-1) to hex color"""
        try:
            r = int(float(color_tuple[0]) * 255)
            g = int(float(color_tuple[1]) * 255)
            b = int(float(color_tuple[2]) * 255)
            return f"#{r:02x}{g:02x}{b:02x}"
        except:
            return "#000000"

    def draw_gradient_triangle(self):
        try:
            # Parse vertex coordinates
            triangle = np.zeros((3, 2))
            for i, (entry_x, entry_y) in enumerate(self.vertex_entries):
                triangle[i, 0] = float(entry_x.get())
                triangle[i, 1] = float(entry_y.get())

            # Parse vertex colors
            vertex_colors = np.zeros((3, 3))
            for i, (entry_r, entry_g, entry_b) in enumerate(self.color_entries):
                vertex_colors[i, 0] = float(entry_r.get())  # R
                vertex_colors[i, 1] = float(entry_g.get())  # G
                vertex_colors[i, 2] = float(entry_b.get())  # B

                # Validate color range
                if not all(0 <= c <= 1 for c in vertex_colors[i]):
                    raise ValueError("Color values must be between 0 and 1")

            # Validate coordinates
            if not all(0 <= x <= 400 and 0 <= y <= 400 for x, y in triangle):
                raise ValueError("Coordinates must be between 0 and 400")

        except ValueError as e:
            messagebox.showerror("Input Error", f"Invalid input: {e}")
            return

        # Create figure
        fig = Figure(figsize=(6, 6), dpi=100)
        ax = fig.add_subplot(111)
        ax.set_xlim(0, 400)
        ax.set_ylim(0, 400)
        ax.set_aspect('equal')
        ax.invert_yaxis()  # Match computer graphics coordinate system
        ax.axis('off')
        ax.set_title("Gradient Triangle", pad=20)

        # Efficient triangle rasterization using barycentric coordinates
        self.rasterize_triangle(ax, triangle, vertex_colors)

        # Draw triangle edges
        for i in range(3):
            start = triangle[i]
            end = triangle[(i + 1) % 3]
            ax.plot([start[0], end[0]], [start[1], end[1]], 'k-', linewidth=1)

        # Draw vertices with their colors
        for i, (vertex, color) in enumerate(zip(triangle, vertex_colors)):
            ax.plot(vertex[0], vertex[1], 'o', markersize=8,
                    color=(float(color[0]), float(color[1]), float(color[2])),
                    markeredgecolor='black', markeredgewidth=1)

        # Update canvas
        for widget in self.canvas_frame.winfo_children():
            widget.destroy()

        canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def rasterize_triangle(self, ax, triangle, vertex_colors):
        """Rasterize triangle with barycentric coords и eps-допуском."""
        def barycentric_coords(p, a, b, c):
            v0 = b - a
            v1 = c - a
            v2 = p - a
            d00 = np.dot(v0, v0)
            d01 = np.dot(v0, v1)
            d11 = np.dot(v1, v1)
            d20 = np.dot(v2, v0)
            d21 = np.dot(v2, v1)
            denom = d00 * d11 - d01 * d01
            if abs(denom) < 1e-12:
                return None  # вырожденный треугольник
            v = (d11 * d20 - d01 * d21) / denom
            w = (d00 * d21 - d01 * d20) / denom
            u = 1.0 - v - w
            return u, v, w

        # Bounding box
        min_x = int(np.floor(np.min(triangle[:, 0])))
        max_x = int(np.ceil(np.max(triangle[:, 0])))
        min_y = int(np.floor(np.min(triangle[:, 1])))
        max_y = int(np.ceil(np.max(triangle[:, 1])))

        min_x = max(0, min_x)
        max_x = min(400, max_x)
        min_y = max(0, min_y)
        max_y = min(400, max_y)

        points_x = []
        points_y = []
        colors = []

        a, b, c = triangle
        eps = -1e-6  # допускаем небольшое отрицательное значение для численной устойчивости

        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                coords = barycentric_coords(np.array([x, y]), a, b, c)
                if coords is None:
                    continue
                u, v, w = coords
                if u >= eps and v >= eps and w >= eps:
                    color = (u * vertex_colors[0] + v * vertex_colors[1] + w * vertex_colors[2])
                    points_x.append(x)
                    points_y.append(y)
                    colors.append(tuple(color))

        if points_x:
            colors_array = np.array(colors, dtype=float)
            # На всякий случай ограничим значения в допустимом диапазоне [0,1]
            colors_array = np.clip(colors_array, 0.0, 1.0)
            # marker 's' и s=1 имитирует пиксель
            ax.scatter(points_x, points_y, c=colors_array, s=1, marker='s', edgecolors='none', alpha=1.0)