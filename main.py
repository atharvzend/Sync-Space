import tkinter as tk
from tkinter import messagebox, simpledialog
import socket
import threading
from collaboration_ui import CollaborationUI

SERVER_HOST = 'localhost'
SERVER_PORT = 5000

class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Collaboration Tool - Login")
        self.root.geometry("400x300")
        self.root.configure(bg='#2196F3')
        
        self.username = None
        self.sock = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title = tk.Label(
            self.root,
            text="Collaboration Tool",
            font=('Arial', 24, 'bold'),
            bg='#2196F3',
            fg='white'
        )
        title.pack(pady=40)
        
        # Subtitle
        subtitle = tk.Label(
            self.root,
            text="Work Together in Real-Time",
            font=('Arial', 12),
            bg='#2196F3',
            fg='white'
        )
        subtitle.pack(pady=10)
        
        # Username frame
        frame = tk.Frame(self.root, bg='#2196F3')
        frame.pack(pady=30)
        
        tk.Label(
            frame,
            text="Username:",
            font=('Arial', 12),
            bg='#2196F3',
            fg='white'
        ).pack(side=tk.LEFT, padx=5)
        
        self.username_entry = tk.Entry(frame, font=('Arial', 12), width=20)
        self.username_entry.pack(side=tk.LEFT, padx=5)
        self.username_entry.bind('<Return>', lambda e: self.login())
        
        # Login button
        login_btn = tk.Button(
            self.root,
            text="Connect",
            font=('Arial', 14, 'bold'),
            bg='#4CAF50',
            fg='white',
            width=15,
            command=self.login,
            cursor='hand2'
        )
        login_btn.pack(pady=20)
        
        # Server info
        server_info = tk.Label(
            self.root,
            text=f"Server: {SERVER_HOST}:{SERVER_PORT}",
            font=('Arial', 9),
            bg='#2196F3',
            fg='white'
        )
        server_info.pack(side=tk.BOTTOM, pady=10)
        
        self.username_entry.focus()
        
    def login(self):
        username = self.username_entry.get().strip()
        
        if not username:
            messagebox.showerror("Error", "Please enter a username")
            return
        
        # Try to connect to server
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((SERVER_HOST, SERVER_PORT))
            
            # Send username
            self.sock.sendall((username + '\n').encode('utf-8'))
            
            # Wait for response
            response = self.sock.recv(1024).decode('utf-8').strip()
            
            if response.startswith('SUCCESS'):
                self.username = username
                self.root.destroy()
                self.launch_main_app()
            else:
                messagebox.showerror("Error", "Username already taken or connection failed")
                self.sock.close()
                
        except Exception as e:
            messagebox.showerror("Connection Error", f"Cannot connect to server:\n{str(e)}")
            if self.sock:
                self.sock.close()
    
    def launch_main_app(self):
        app = CollaborationUI(self.username, self.sock)
        app.run()
    
    def run(self):
        self.root.mainloop()

if __name__ == '__main__':
    login = LoginWindow()
    login.run()