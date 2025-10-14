
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import math
import time
from collections import deque  # перенесён сюда, используется в Task1cWindow


class Task1Window:
    def __init__(self, root: tk.Tk, parent):
        self.root = root
        self.parent = parent
        self.back_ground = parent.back_ground
        self.root.configure(bg=parent.back_ground)
        self.root.geometry("230x120+500+20")
        self.root.title("task1")

        # task1a
        self.task1a_button = tk.Button(
            root,
            text="task1a",
            command=self.task1a,
            bg="#555",
            fg="white",
            width=100,
        )
        self.task1a_button.pack(pady=5, padx=5)

        # task1b
        self.task1b_button = tk.Button(
            root,
            text="task1b",
            command=self.task1b,
            bg="#555",
            fg="white",
            width=100,
        )
        self.task1b_button.pack(pady=5, padx=5)

        # task1c
        self.task1c_button = tk.Button(
            root,
            text="task1c",
            command=self.task1c,
            bg="#555",
            fg="white",
            width=100,
        )
        self.task1c_button.pack(pady=5, padx=5)

    def task1a(self):
        child = tk.Toplevel()
        task1a_window = Task1aWindow(root=child, parent=self)

    def task1b(self):
        child = tk.Toplevel()
        task1a_window = Task1bWindow(root=child, parent=self)

    def task1c(self):
        child = tk.Toplevel()
        task1a_window = Task1cWindow(root=child, parent=self)


class Task1aWindow:
    def __init__(self, root: tk.Tk, parent):
        self.root = root
        self.parent = parent
        self.root.configure(bg=parent.back_ground)
        self.width = 800
        self.height = 600
        self.root.title("task1a - Line Fill Algorithm")
        self.root.geometry(f"{self.width}x{self.height}+500+20")

        # Prevent window from being closed during fill
        self.is_filling = False
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Control frame
        control_frame = tk.Frame(self.root, bg=parent.back_ground)
        control_frame.pack(pady=10)

        self.fill_button = tk.Button(
            control_frame,
            text="Fill Area",
            command=self.activate_fill,
            bg="#555",
            fg="white",
            width=15,
        )
        self.fill_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = tk.Button(
            control_frame,
            text="Clear",
            command=self.clear_canvas,
            bg="#555",
            fg="white",
            width=15,
        )
        self.clear_button.pack(side=tk.LEFT, padx=5)

        self.draw_mode = True
        self.border_points = set()
        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<Button-1>", self.paint)
        self.canvas.bind("<Button-3>", self.fill_area)  # Right click to fill

    def on_close(self):
        if not self.is_filling:
            self.root.destroy()

    def activate_fill(self):
        self.draw_mode = False
        self.fill_button.config(bg="green", text="Drawing...")

    def clear_canvas(self):
        if self.is_filling:
            return
        self.canvas.delete("all")
        self.border_points.clear()
        self.draw_mode = True
        self.fill_button.config(bg="#555", text="Fill Area")

    def paint(self, event):
        if not self.draw_mode or self.is_filling:
            return

        x, y = event.x, event.y
        brush_size = 8

        # Draw oval and record border points
        self.canvas.create_oval(
            x - brush_size // 2,
            y - brush_size // 2,
            x + brush_size // 2,
            y + brush_size // 2,
            fill="black",
            outline="black",
            tags="border"
        )

        # Add all points in the brush area to border set
        for dx in range(-brush_size//2, brush_size//2 + 1):
            for dy in range(-brush_size//2, brush_size//2 + 1):
                if dx*dx + dy*dy <= (brush_size//2)**2:
                    self.border_points.add((x + dx, y + dy))

    def fill_area(self, event):
        if self.draw_mode or self.is_filling:
            return

        start_time = time.time()
        x, y = event.x, event.y

        # Check if starting point is on border
        if (x, y) in self.border_points:
            print("Cannot fill from border point")
            return

        self.is_filling = True
        self.fill_button.config(bg="red", text="Filling...")
        self.root.config(cursor="watch")

        try:
            self.line_fill(x, y)
            print(f"Fill completed in {time.time() - start_time:.2f} seconds")
        except Exception as e:
            print(f"Fill error: {e}")
        finally:
            self.is_filling = False
            self.fill_button.config(bg="#555", text="Fill Area")
            self.root.config(cursor="")

    def is_valid_fill_point(self, x, y, filled):
        """Check if point can be filled"""
        return (0 <= x < self.width and 0 <= y < self.height and
                (x, y) not in self.border_points and
                (x, y) not in filled)

    def line_fill(self, x_start, y_start):
        """Filling"""
        filled = set()
        stack = [(x_start, y_start)]
        update_interval = 1000
        pixel_count = 0
        w, h = self.width, self.height

        while stack:
            x, y = stack.pop()

            if not (0 <= x < w and 0 <= y < h):
                continue
            if (x, y) in filled or (x, y) in self.border_points:
                continue

            # Найти левую границу непрерывного сегмента
            lx = x
            while lx - 1 >= 0 and (lx - 1, y) not in self.border_points and (lx - 1, y) not in filled:
                lx -= 1

            # Найти правую границу
            rx = x
            while rx + 1 < w and (rx + 1, y) not in self.border_points and (rx + 1, y) not in filled:
                rx += 1

            # Заполнить сегмент [lx, rx]
            for fx in range(lx, rx + 1):
                self.canvas.create_rectangle(fx, y, fx + 1, y + 1, fill="red", outline="red", tags="fill")
                filled.add((fx, y))
                pixel_count += 1
                if pixel_count % update_interval == 0:
                    self.root.update()

            # Для строк выше и ниже: найти непрерывные пустые сегменты и добавить семена (центры сегментов)
            for ny in (y - 1, y + 1):
                if ny < 0 or ny >= h:
                    continue
                sx = lx
                while sx <= rx:
                    # пропустить уже заполненные или граничные пиксели
                    while sx <= rx and ((sx, ny) in filled or (sx, ny) in self.border_points):
                        sx += 1
                    if sx > rx:
                        break
                    seg_start = sx
                    while sx <= rx and ((sx, ny) not in filled and (sx, ny) not in self.border_points):
                        sx += 1
                    seg_end = sx - 1
                    # добавляем центр сегмента как семя
                    seed_x = (seg_start + seg_end) // 2
                    stack.append((seed_x, ny))


class Task1bWindow:
    def __init__(self, root: tk.Tk, parent):
        self.root = root
        self.parent = parent
        self.root.configure(bg=parent.back_ground)
        self.width = 800
        self.height = 600
        self.root.title("task1b - Texture Fill")
        self.root.geometry(f"{self.width}x{self.height}+500+20")

        # Prevent window from being closed during fill
        self.is_filling = False
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Control frame
        control_frame = tk.Frame(self.root, bg=parent.back_ground)
        control_frame.pack(pady=10)

        self.browse_button = tk.Button(
            control_frame,
            text="Load Texture",
            command=self.browse_file,
            bg="#555",
            fg="white",
            width=15,
        )
        self.browse_button.pack(side=tk.LEFT, padx=5)

        self.fill_button = tk.Button(
            control_frame,
            text="Fill Area",
            command=self.activate_fill,
            bg="#555",
            fg="white",
            width=15,
        )
        self.fill_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = tk.Button(
            control_frame,
            text="Clear",
            command=self.clear_canvas,
            bg="#555",
            fg="white",
            width=15,
        )
        self.clear_button.pack(side=tk.LEFT, padx=5)

        self.draw_mode = True
        self.border_points = set()
        self.texture_image = None
        self.texture_width = 0
        self.texture_height = 0

        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<Button-1>", self.paint)
        self.canvas.bind("<Button-3>", self.fill_area)

    def on_close(self):
        if not self.is_filling:
            self.root.destroy()

    def browse_file(self):
        if self.is_filling:
            return
        filename = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.gif;*.bmp")]
        )
        if filename:
            self.texture_image = Image.open(filename)
            self.texture_width, self.texture_height = self.texture_image.size
            print(f"Texture loaded: {self.texture_width}x{self.texture_height}")

    def activate_fill(self):
        if self.texture_image is None:
            print("Please load a texture first")
            return
        self.draw_mode = False
        self.fill_button.config(bg="green", text="Drawing...")

    def clear_canvas(self):
        if self.is_filling:
            return
        self.canvas.delete("all")
        self.border_points.clear()
        self.draw_mode = True
        self.fill_button.config(bg="#555", text="Fill Area")

    def paint(self, event):
        if not self.draw_mode or self.is_filling:
            return

        x, y = event.x, event.y
        brush_size = 8

        self.canvas.create_oval(
            x - brush_size // 2,
            y - brush_size // 2,
            x + brush_size // 2,
            y + brush_size // 2,
            fill="black",
            outline="black",
            tags="border"
        )

        for dx in range(-brush_size//2, brush_size//2 + 1):
            for dy in range(-brush_size//2, brush_size//2 + 1):
                if dx*dx + dy*dy <= (brush_size//2)**2:
                    self.border_points.add((x + dx, y + dy))

    def fill_area(self, event):
        if self.draw_mode or self.is_filling or self.texture_image is None:
            return

        x, y = event.x, event.y

        if (x, y) in self.border_points:
            print("Cannot fill from border point")
            return

        self.is_filling = True
        self.fill_button.config(bg="red", text="Filling...")
        self.root.config(cursor="watch")

        try:
            self.texture_fill(x, y)
        except Exception as e:
            print(f"Fill error: {e}")
        finally:
            self.is_filling = False
            self.fill_button.config(bg="#555", text="Fill Area")
            self.root.config(cursor="")

    def is_valid_fill_point(self, x, y, filled):
        """Check if point can be filled"""
        return (0 <= x < self.width and 0 <= y < self.height and
                (x, y) not in self.border_points and
                (x, y) not in filled)

    def get_texture_color(self, x, y):
        """Get color from texture with tiling. Returns (r,g,b) 0..255 tuple."""
        if self.texture_image is None:
            return (0, 0, 0)
        # Safety: ensure width/height > 0
        if self.texture_width == 0 or self.texture_height == 0:
            return (0, 0, 0)
        tex_x = x % self.texture_width
        tex_y = y % self.texture_height
        color = self.texture_image.getpixel((tex_x, tex_y))
        # color may be int (grayscale), tuple (R,G,B) or (R,G,B,A)
        if isinstance(color, int):
            return (color, color, color)
        if len(color) >= 3:
            return (color[0], color[1], color[2])
        # fallback
        return (0, 0, 0)

    def texture_fill(self, x_start, y_start):
        """Texture fill using corrected line-based algorithm (seed-line).
        Заполняет область текстурой (с тайлингом) аналогично исправленному line_fill."""
        if self.texture_image is None:
            return

        filled = set()
        stack = [(x_start, y_start)]
        update_interval = 1000
        pixel_count = 0
        w, h = self.width, self.height

        while stack:
            x, y = stack.pop()

            if not (0 <= x < w and 0 <= y < h):
                continue
            if (x, y) in filled or (x, y) in self.border_points:
                continue

            # Найти левую границу сегмента
            lx = x
            while lx - 1 >= 0 and (lx - 1, y) not in self.border_points and (lx - 1, y) not in filled:
                lx -= 1

            # Найти правую границу сегмента
            rx = x
            while rx + 1 < w and (rx + 1, y) not in self.border_points and (rx + 1, y) not in filled:
                rx += 1

            # Заполнить сегмент [lx, rx] текстурой
            for fx in range(lx, rx + 1):
                if 0 <= fx < w and 0 <= y < h:
                    color = self.get_texture_color(fx, y)
                    # color is (r,g,b) 0..255
                    hex_color = f"#{int(color[0]):02x}{int(color[1]):02x}{int(color[2]):02x}"
                    self.canvas.create_rectangle(fx, y, fx + 1, y + 1,
                                                 fill=hex_color, outline=hex_color, tags="texture_fill")
                    filled.add((fx, y))
                    pixel_count += 1
                    if pixel_count % update_interval == 0:
                        self.root.update()

            # Для строк выше и ниже: найти непрерывные пустые сегменты и добавить семена (центры сегментов)
            for ny in (y - 1, y + 1):
                if ny < 0 or ny >= h:
                    continue
                sx = lx
                while sx <= rx:
                    # Пропускаем уже заполненные или граничные пиксели
                    while sx <= rx and ((sx, ny) in filled or (sx, ny) in self.border_points):
                        sx += 1
                    if sx > rx:
                        break
                    seg_start = sx
                    while sx <= rx and ((sx, ny) not in filled and (sx, ny) not in self.border_points):
                        sx += 1
                    seg_end = sx - 1
                    # Добавляем центр сегмента как семя
                    seed_x = (seg_start + seg_end) // 2
                    stack.append((seed_x, ny))


class Task1cWindow:
    def __init__(self, root: tk.Tk, parent):
        self.root = root
        self.parent = parent
        self.root.configure(bg=parent.back_ground)
        self.width = 600
        self.height = 600
        self.root.title("task1c - Boundary Detection")
        self.root.geometry(f"{self.width}x{self.height}+500+20")

        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Control frame
        control_frame = tk.Frame(self.root, bg=parent.back_ground)
        control_frame.pack(pady=10)

        self.browse_button = tk.Button(
            control_frame,
            text="Load Image",
            command=self.browse_file,
            bg="#555",
            fg="white",
            width=15,
        )
        self.browse_button.pack(side=tk.LEFT, padx=5)

        self.detect_button = tk.Button(
            control_frame,
            text="Detect Boundary",
            command=self.activate_detection,
            bg="#555",
            fg="white",
            width=15,
        )
        self.detect_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = tk.Button(
            control_frame,
            text="Clear",
            command=self.clear_canvas,
            bg="#555",
            fg="white",
            width=15,
        )
        self.clear_button.pack(side=tk.LEFT, padx=5)

        self.image = None
        self.original_image = None
        self.detection_mode = False
        self.boundary_color = "#FF0000"  # Red for boundary

        self.canvas.bind("<Button-1>", self.start_boundary_detection)

    def browse_file(self):
        filename = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.gif;*.bmp")]
        )
        if filename:
            self.original_image = Image.open(filename)
            # Resize if too large
            if self.original_image.width > self.width or self.original_image.height > self.height:
                self.original_image.thumbnail((self.width, self.height), Image.LANCZOS)

            self.image = self.original_image.copy()
            self.display_image()

    def display_image(self):
        if self.image:
            self.tk_image = ImageTk.PhotoImage(self.image)
            self.canvas.create_image(0, 0, anchor="nw", image=self.tk_image)
            self.canvas.image = self.tk_image

    def activate_detection(self):
        if self.image is None:
            print("Please load an image first")
            return
        self.detection_mode = True
        self.detect_button.config(bg="green")
        print("Click on a boundary point to start detection")

    def clear_canvas(self):
        self.canvas.delete("all")
        self.detection_mode = False
        self.detect_button.config(bg="#555")
        if self.original_image:
            self.image = self.original_image.copy()
            self.display_image()

    def start_boundary_detection(self, event):
        if not self.detection_mode or self.image is None:
            return

        x, y = event.x, event.y
        if 0 <= x < self.image.width and 0 <= y < self.image.height:
            boundary_points = self.trace_boundary(x, y)
            self.draw_boundary(boundary_points)

    def trace_boundary(self, start_x, start_y):
        """Корректная трассировка границы связной области (Moore-neighborhood).
        Если стартовая точка внутри области, сначала ищем ближайшую граничную точку BFS'ом."""
        if not (0 <= start_x < self.image.width and 0 <= start_y < self.image.height):
            return []

        target_color = self.image.getpixel((start_x, start_y))

        width, height = self.image.width, self.image.height

        # Вспомог: проверить, является ли пиксель граничным (есть сосед с другим цветом)
        def is_boundary(px, py):
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    nx, ny = px + dx, py + dy
                    if 0 <= nx < width and 0 <= ny < height:
                        if self.image.getpixel((nx, ny)) != target_color:
                            return True
            return False

        # Если стартовая точка не граничная, найти ближайшую граничную точку BFS по компоненте
        if not is_boundary(start_x, start_y):
            q = deque()
            visited = set()
            q.append((start_x, start_y))
            visited.add((start_x, start_y))
            found = None
            while q:
                px, py = q.popleft()
                if is_boundary(px, py):
                    found = (px, py)
                    break
                for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    nx, ny = px + dx, py + dy
                    if 0 <= nx < width and 0 <= ny < height and (nx, ny) not in visited:
                        if self.image.getpixel((nx, ny)) == target_color:
                            visited.add((nx, ny))
                            q.append((nx, ny))
            if found is None:
                print("Не удалось найти границу из указанной точки")
                return []
            start = found
        else:
            start = (start_x, start_y)

        # Moore-neighborhood tracing
        nbrs = [(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1)]

        boundary = []
        current = start
        back = (current[0] - 1, current[1])

        def nbr_index(cx, cy, px, py):
            dx = px - cx
            dy = py - cy
            try:
                return nbrs.index((dx, dy))
            except ValueError:
                return 0

        max_iters = width * height * 2
        iters = 0

        while True:
            iters += 1
            if iters > max_iters:
                print("Превышен предел итераций при трассировке границы")
                break

            start_idx = nbr_index(current[0], current[1], back[0], back[1])
            found_next = False
            for i in range(1, 9):
                idx = (start_idx + i) % 8
                dx, dy = nbrs[idx]
                nx, ny = current[0] + dx, current[1] + dy
                if 0 <= nx < width and 0 <= ny < height:
                    if self.image.getpixel((nx, ny)) == target_color:
                        boundary.append((nx, ny))
                        back_dx, back_dy = nbrs[(idx - 1) % 8]
                        back = (nx + back_dx, ny + back_dy)
                        current = (nx, ny)
                        found_next = True
                        break

            if not found_next:
                break

            if current == start and len(boundary) > 1:
                break

        return boundary

    def draw_boundary(self, boundary_points):
        """Draw detected boundary on canvas"""
        if not boundary_points:
            print("No boundary detected")
            return

        print(f"Detected boundary with {len(boundary_points)} points")

        # Redraw original image
        self.display_image()

        # Draw boundary points
        for x, y in boundary_points:
            self.canvas.create_oval(
                x - 2, y - 2, x + 2, y + 2,
                fill=self.boundary_color, outline=self.boundary_color, width=1
            )

        self.detection_mode = False
        self.detect_button.config(bg="#555")