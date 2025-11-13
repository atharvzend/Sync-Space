import tkinter as tk
from tkinter import simpledialog, messagebox

class TaskTab:
    def __init__(self, parent, main_ui):
        self.parent = parent
        self.main_ui = main_ui
        self.frame = tk.Frame(parent, bg='white')
        self.tasks = {}  # task_id: {name, assignee, completed, widget}
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header = tk.Frame(self.frame, bg='white')
        header.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            header,
            text="📋 Task Board",
            font=('Arial', 16, 'bold'),
            bg='white'
        ).pack(side=tk.LEFT)
        
        add_btn = tk.Button(
            header,
            text="+ Add Task",
            font=('Arial', 11, 'bold'),
            bg='#4CAF50',
            fg='white',
            command=self.add_task_dialog
        )
        add_btn.pack(side=tk.RIGHT)
        
        # Scrollable task list
        canvas_frame = tk.Frame(self.frame, bg='white')
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        canvas = tk.Canvas(canvas_frame, bg='white', highlightthickness=0)
        scrollbar = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=canvas.yview)
        
        self.task_container = tk.Frame(canvas, bg='white')
        
        canvas.create_window((0, 0), window=self.task_container, anchor=tk.NW)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.task_container.bind(
            '<Configure>',
            lambda e: canvas.configure(scrollregion=canvas.bbox('all'))
        )
    
    def add_task_dialog(self):
        if not self.main_ui.current_workspace:
            messagebox.showwarning("Warning", "Please join a workspace first")
            return
        
        task_name = simpledialog.askstring("Add Task", "Task name:")
        if not task_name:
            return
        
        assignee = simpledialog.askstring("Add Task", "Assign to (username):")
        if not assignee:
            assignee = "Unassigned"
        
        self.main_ui.send_message(
            f"ADD_TASK|{self.main_ui.current_workspace}|{task_name}|{assignee}"
        )
    
    def add_task(self, task_id, name, assignee, completed):
        if task_id in self.tasks:
            return
        
        # Task frame
        task_frame = tk.Frame(
            self.task_container,
            bg='#FAFAFA',
            bd=1,
            relief=tk.SOLID
        )
        task_frame.pack(fill=tk.X, pady=5, padx=5)
        
        # Checkbox
        var = tk.BooleanVar(value=completed)
        checkbox = tk.Checkbutton(
            task_frame,
            variable=var,
            bg='#FAFAFA',
            command=lambda: self.toggle_task_status(task_id)
        )
        checkbox.pack(side=tk.LEFT, padx=10)
        
        # Task info
        info_frame = tk.Frame(task_frame, bg='#FAFAFA')
        info_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=10)
        
        task_label = tk.Label(
            info_frame,
            text=name,
            font=('Arial', 12, 'bold' if not completed else 'normal'),
            bg='#FAFAFA',
            anchor=tk.W,
            fg='#757575' if completed else '#212121'
        )
        task_label.pack(fill=tk.X)
        
        if completed:
            task_label.config(font=('Arial', 12, 'overstrike'))
        
        assignee_label = tk.Label(
            info_frame,
            text=f"👤 {assignee}",
            font=('Arial', 9),
            bg='#FAFAFA',
            fg='#757575',
            anchor=tk.W
        )
        assignee_label.pack(fill=tk.X)
        
        # Delete button
        delete_btn = tk.Button(
            task_frame,
            text="✖",
            bg='#F44336',
            fg='white',
            font=('Arial', 10, 'bold'),
            width=3,
            command=lambda: self.delete_task(task_id)
        )
        delete_btn.pack(side=tk.RIGHT, padx=10)
        
        # Store task info
        self.tasks[task_id] = {
            'name': name,
            'assignee': assignee,
            'completed': completed,
            'frame': task_frame,
            'label': task_label,
            'var': var
        }
    
    def toggle_task_status(self, task_id):
        if self.main_ui.current_workspace:
            self.main_ui.send_message(
                f"TOGGLE_TASK|{self.main_ui.current_workspace}|{task_id}"
            )
    
    def toggle_task(self, task_id, completed):
        if task_id in self.tasks:
            task = self.tasks[task_id]
            task['completed'] = completed
            task['var'].set(completed)
            
            if completed:
                task['label'].config(
                    font=('Arial', 12, 'overstrike'),
                    fg='#757575'
                )
            else:
                task['label'].config(
                    font=('Arial', 12, 'bold'),
                    fg='#212121'
                )
    
    def delete_task(self, task_id):
        if self.main_ui.current_workspace:
            self.main_ui.send_message(
                f"DELETE_TASK|{self.main_ui.current_workspace}|{task_id}"
            )
    
    def remove_task(self, task_id):
        if task_id in self.tasks:
            self.tasks[task_id]['frame'].destroy()
            del self.tasks[task_id]
    
    def clear(self):
        for task_id in list(self.tasks.keys()):
            self.tasks[task_id]['frame'].destroy()
        self.tasks.clear()
    
    def show(self):
        self.frame.pack(fill=tk.BOTH, expand=True)
    
    def hide(self):
        self.frame.pack_forget()