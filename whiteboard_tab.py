import tkinter as tk

class WhiteboardTab:
    def __init__(self, parent, main_ui):
        self.parent = parent
        self.main_ui = main_ui
        self.frame = tk.Frame(parent, bg='white')
        
        self.current_color = '#000000'
        self.last_x = None
        self.last_y = None
        self.drawing = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Toolbar
        toolbar = tk.Frame(self.frame, bg='#E0E0E0', height=60)
        toolbar.pack(fill=tk.X, padx=10, pady=10)
        toolbar.pack_propagate(False)
        
        tk.Label(
            toolbar,
            text="Tools:",
            font=('Arial', 11, 'bold'),
            bg='#E0E0E0'
        ).pack(side=tk.LEFT, padx=10)
        
        # Color buttons
        colors = ['#000000', '#FF0000', '#00FF00', '#0000FF', '#FFFF00', '#FF00FF', '#00FFFF']
        color_names = ['Black', 'Red', 'Green', 'Blue', 'Yellow', 'Magenta', 'Cyan']
        
        for color, name in zip(colors, color_names):
            btn = tk.Button(
                toolbar,
                bg=color,
                width=3,
                height=1,
                command=lambda c=color: self.set_color(c),
                relief=tk.RAISED,
                bd=2
            )
            btn.pack(side=tk.LEFT, padx=2)
        
        # Clear button
        clear_btn = tk.Button(
            toolbar,
            text="Clear",
            font=('Arial', 10, 'bold'),
            bg='#F44336',
            fg='white',
            command=self.clear_board
        )
        clear_btn.pack(side=tk.RIGHT, padx=10)
        
        # Canvas container
        canvas_frame = tk.Frame(self.frame, bg='white')
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Canvas
        self.canvas = tk.Canvas(
            canvas_frame,
            bg='white',
            cursor='crosshair',
            bd=2,
            relief=tk.SUNKEN
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Bind mouse events
        self.canvas.bind('<Button-1>', self.on_mouse_down)
        self.canvas.bind('<B1-Motion>', self.on_mouse_drag)
        self.canvas.bind('<ButtonRelease-1>', self.on_mouse_up)
    
    def set_color(self, color):
        self.current_color = color
    
    def on_mouse_down(self, event):
        self.drawing = True
        self.last_x = event.x
        self.last_y = event.y
    
    def on_mouse_drag(self, event):
        if self.drawing and self.main_ui.current_workspace:
            x, y = event.x, event.y
            
            # Draw locally
            self.canvas.create_line(
                self.last_x, self.last_y, x, y,
                fill=self.current_color,
                width=3,
                capstyle=tk.ROUND,
                smooth=True
            )
            
            # Send to server
            self.main_ui.send_message(
                f"DRAW|{self.main_ui.current_workspace}|{x}|{y}|{self.current_color}"
            )
            
            self.last_x = x
            self.last_y = y
    
    def on_mouse_up(self, event):
        self.drawing = False
        self.last_x = None
        self.last_y = None
    
    def draw_point(self, x, y, color):
        """Draw point received from server"""
        if self.last_x is None:
            self.last_x = x
            self.last_y = y
            return
        
        self.canvas.create_line(
            self.last_x, self.last_y, x, y,
            fill=color,
            width=3,
            capstyle=tk.ROUND,
            smooth=True
        )
        
        self.last_x = x
        self.last_y = y
    
    def clear(self):
        self.canvas.delete('all')
        self.last_x = None
        self.last_y = None
    
    def clear_board(self):
        if self.main_ui.current_workspace:
            self.main_ui.send_message(f"CLEAR_BOARD|{self.main_ui.current_workspace}")
            self.clear()
    
    def show(self):
        self.frame.pack(fill=tk.BOTH, expand=True)
    
    def hide(self):
        self.frame.pack_forget()