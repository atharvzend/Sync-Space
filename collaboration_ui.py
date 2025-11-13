import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import threading
from chat_tab import ChatTab
from whiteboard_tab import WhiteboardTab
from task_tab import TaskTab

class CollaborationUI:
    def __init__(self, username, sock):
        self.username = username
        self.sock = sock
        self.current_workspace = None
        self.is_leader = False
        
        self.root = tk.Tk()
        self.root.title(f"Collaboration Tool - {username}")
        self.root.geometry("1200x700")
        self.root.configure(bg='#F5F5F5')
        
        # Tabs
        self.chat_tab = None
        self.whiteboard_tab = None
        self.task_tab = None
        
        self.setup_ui()
        self.start_listener()
        
    def setup_ui(self):
        # Top bar
        top_bar = tk.Frame(self.root, bg='#2196F3', height=50)
        top_bar.pack(fill=tk.X)
        
        tk.Label(
            top_bar,
            text="🏢 Collaboration Workspace",
            font=('Arial', 16, 'bold'),
            bg='#2196F3',
            fg='white'
        ).pack(side=tk.LEFT, padx=20, pady=10)
        
        self.workspace_label = tk.Label(
            top_bar,
            text="No workspace selected",
            font=('Arial', 12),
            bg='#2196F3',
            fg='white'
        )
        self.workspace_label.pack(side=tk.RIGHT, padx=20)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#F5F5F5')
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Left sidebar
        left_sidebar = tk.Frame(main_container, bg='white', width=220)
        left_sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)
        left_sidebar.pack_propagate(False)
        
        tk.Label(
            left_sidebar,
            text="Workspaces",
            font=('Arial', 14, 'bold'),
            bg='white'
        ).pack(pady=15)
        
        # Workspace list
        self.workspace_listbox = tk.Listbox(
            left_sidebar,
            font=('Arial', 10),
            bg='white',
            selectmode=tk.SINGLE
        )
        self.workspace_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.workspace_listbox.bind('<Double-Button-1>', self.on_workspace_double_click)
        
        # Workspace buttons
        btn_frame = tk.Frame(left_sidebar, bg='white')
        btn_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(
            btn_frame,
            text="Create",
            bg='#4CAF50',
            fg='white',
            command=self.create_workspace
        ).pack(fill=tk.X, pady=2)
        
        tk.Button(
            btn_frame,
            text="Refresh",
            bg='#2196F3',
            fg='white',
            command=self.refresh_workspaces
        ).pack(fill=tk.X, pady=2)
        
        # Center area - Tabs
        center_frame = tk.Frame(main_container, bg='#F5F5F5')
        center_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab buttons
        tab_btn_frame = tk.Frame(center_frame, bg='white', height=50)
        tab_btn_frame.pack(fill=tk.X)
        tab_btn_frame.pack_propagate(False)
        
        self.chat_btn = tk.Button(
            tab_btn_frame,
            text="💬 Chat",
            font=('Arial', 11, 'bold'),
            bg='#2196F3',
            fg='white',
            width=12,
            command=lambda: self.switch_tab('chat')
        )
        self.chat_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        self.whiteboard_btn = tk.Button(
            tab_btn_frame,
            text="🎨 Whiteboard",
            font=('Arial', 11, 'bold'),
            bg='#757575',
            fg='white',
            width=12,
            command=lambda: self.switch_tab('whiteboard')
        )
        self.whiteboard_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        self.task_btn = tk.Button(
            tab_btn_frame,
            text="✅ Tasks",
            font=('Arial', 11, 'bold'),
            bg='#757575',
            fg='white',
            width=12,
            command=lambda: self.switch_tab('tasks')
        )
        self.task_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Tab content area
        self.tab_container = tk.Frame(center_frame, bg='white')
        self.tab_container.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Initialize tabs
        self.chat_tab = ChatTab(self.tab_container, self)
        self.whiteboard_tab = WhiteboardTab(self.tab_container, self)
        self.task_tab = TaskTab(self.tab_container, self)
        
        # Show chat by default
        self.current_tab = 'chat'
        self.chat_tab.show()
        
        # Right sidebar - Members
        right_sidebar = tk.Frame(main_container, bg='white', width=200)
        right_sidebar.pack(side=tk.RIGHT, fill=tk.Y, padx=5, pady=5)
        right_sidebar.pack_propagate(False)
        
        tk.Label(
            right_sidebar,
            text="Members",
            font=('Arial', 14, 'bold'),
            bg='white'
        ).pack(pady=15)
        
        self.members_listbox = tk.Listbox(
            right_sidebar,
            font=('Arial', 10),
            bg='white'
        )
        self.members_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Status bar
        status_bar = tk.Frame(self.root, bg='#E0E0E0', height=30)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = tk.Label(
            status_bar,
            text=f"Connected as: {self.username}",
            font=('Arial', 9),
            bg='#E0E0E0',
            anchor=tk.W
        )
        self.status_label.pack(fill=tk.X, padx=10, pady=5)
        
        # Load workspaces
        self.refresh_workspaces()
        
    def switch_tab(self, tab_name):
        # Hide all tabs
        self.chat_tab.hide()
        self.whiteboard_tab.hide()
        self.task_tab.hide()
        
        # Reset button colors
        self.chat_btn.config(bg='#757575')
        self.whiteboard_btn.config(bg='#757575')
        self.task_btn.config(bg='#757575')
        
        # Show selected tab
        if tab_name == 'chat':
            self.chat_tab.show()
            self.chat_btn.config(bg='#2196F3')
        elif tab_name == 'whiteboard':
            self.whiteboard_tab.show()
            self.whiteboard_btn.config(bg='#2196F3')
        elif tab_name == 'tasks':
            self.task_tab.show()
            self.task_btn.config(bg='#2196F3')
            
        self.current_tab = tab_name
    
    def create_workspace(self):
        name = simpledialog.askstring("Create Workspace", "Workspace name:")
        if not name:
            return
            
        password = simpledialog.askstring("Create Workspace", "Set password:", show='*')
        if not password:
            return
        
        self.send_message(f"CREATE_WORKSPACE|{name}|{password}")
    
    def on_workspace_double_click(self, event):
        selection = self.workspace_listbox.curselection()
        if not selection:
            return
        
        workspace_info = self.workspace_listbox.get(selection[0])
        workspace_name = workspace_info.split(' ')[0]
        
        password = simpledialog.askstring("Join Workspace", f"Password for '{workspace_name}':", show='*')
        if password:
            self.send_message(f"JOIN_WORKSPACE|{workspace_name}|{password}")
    
    def refresh_workspaces(self):
        self.send_message("GET_WORKSPACES")
    
    def send_message(self, message):
        try:
            self.sock.sendall((message + '\n').encode('utf-8'))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send message: {e}")
    
    def start_listener(self):
        listener_thread = threading.Thread(target=self.listen_to_server, daemon=True)
        listener_thread.start()
    
    def listen_to_server(self):
        buffer = ""
        while True:
            try:
                data = self.sock.recv(4096).decode('utf-8')
                if not data:
                    break
                
                buffer += data
                while '\n' in buffer:
                    line, buffer = buffer.split('\n', 1)
                    self.handle_server_message(line.strip())
                    
            except Exception as e:
                print(f"Listener error: {e}")
                break
    
    def handle_server_message(self, message):
        parts = message.split('|')
        if not parts:
            return
        
        command = parts[0]
        
        if command == 'WORKSPACE_CREATED':
            self.current_workspace = parts[1]
            self.is_leader = True
            self.workspace_label.config(text=f"📁 {self.current_workspace} (Leader)")
            self.refresh_workspaces()
            messagebox.showinfo("Success", f"Workspace '{self.current_workspace}' created!")
            
        elif command == 'WORKSPACE_JOINED':
            self.current_workspace = parts[1]
            self.is_leader = (parts[2] == self.username)
            leader_text = " (Leader)" if self.is_leader else ""
            self.workspace_label.config(text=f"📁 {self.current_workspace}{leader_text}")
            self.chat_tab.clear()
            self.whiteboard_tab.clear()
            self.send_message(f"GET_TASKS|{self.current_workspace}")
            messagebox.showinfo("Success", f"Joined workspace '{self.current_workspace}'!")
            
        elif command == 'WORKSPACE_LIST':
            self.workspace_listbox.delete(0, tk.END)
            if len(parts) > 1 and parts[1]:
                workspaces = parts[1].split(',')
                for ws in workspaces:
                    if ws:
                        ws_parts = ws.split(':')
                        if len(ws_parts) == 2:
                            self.workspace_listbox.insert(tk.END, f"{ws_parts[0]} ({ws_parts[1]} members)")
                            
        elif command == 'CHAT_MSG':
            self.chat_tab.add_message(parts[1], parts[2], parts[3])
            
        elif command == 'DRAW_POINT':
            self.whiteboard_tab.draw_point(int(parts[1]), int(parts[2]), parts[3])
            
        elif command == 'CLEAR_BOARD':
            self.whiteboard_tab.clear()
            
        elif command == 'TASK_ADDED':
            self.task_tab.add_task(parts[1], parts[2], parts[3], parts[4] == 'true')
            
        elif command == 'TASK_TOGGLED':
            self.task_tab.toggle_task(parts[1], parts[2] == 'true')
            
        elif command == 'TASK_DELETED':
            self.task_tab.remove_task(parts[1])
            
        elif command == 'ERROR':
            messagebox.showerror("Error", parts[1] if len(parts) > 1 else "Unknown error")
    
    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            try:
                self.sock.close()
            except:
                pass
            self.root.destroy()