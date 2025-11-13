import tkinter as tk
from tkinter import scrolledtext

class ChatTab:
    def __init__(self, parent, main_ui):
        self.parent = parent
        self.main_ui = main_ui
        self.frame = tk.Frame(parent, bg='white')
        
        self.setup_ui()
        
    def setup_ui(self):
        # Chat display area
        self.chat_area = scrolledtext.ScrolledText(
            self.frame,
            font=('Arial', 11),
            bg='#FAFAFA',
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Configure tags for styling
        self.chat_area.tag_config('timestamp', foreground='#757575', font=('Arial', 9))
        self.chat_area.tag_config('username', foreground='#2196F3', font=('Arial', 11, 'bold'))
        self.chat_area.tag_config('message', foreground='#212121', font=('Arial', 11))
        self.chat_area.tag_config('system', foreground='#FF5722', font=('Arial', 10, 'italic'))
        
        # Message input area
        input_frame = tk.Frame(self.frame, bg='white')
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.message_entry = tk.Entry(
            input_frame,
            font=('Arial', 12),
            bg='#FAFAFA'
        )
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.message_entry.bind('<Return>', lambda e: self.send_message())
        
        send_btn = tk.Button(
            input_frame,
            text="Send",
            font=('Arial', 11, 'bold'),
            bg='#4CAF50',
            fg='white',
            width=10,
            command=self.send_message
        )
        send_btn.pack(side=tk.RIGHT)
        
    def send_message(self):
        message = self.message_entry.get().strip()
        if not message or not self.main_ui.current_workspace:
            return
        
        self.main_ui.send_message(f"CHAT|{self.main_ui.current_workspace}|{message}")
        
        # Display own message
        import time
        timestamp = time.strftime('%H:%M:%S')
        self.add_message(self.main_ui.username, message, timestamp)
        
        self.message_entry.delete(0, tk.END)
    
    def add_message(self, username, message, timestamp):
        self.chat_area.config(state=tk.NORMAL)
        
        self.chat_area.insert(tk.END, f"[{timestamp}] ", 'timestamp')
        self.chat_area.insert(tk.END, f"{username}: ", 'username')
        self.chat_area.insert(tk.END, f"{message}\n", 'message')
        
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.see(tk.END)
    
    def clear(self):
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.delete(1.0, tk.END)
        self.chat_area.config(state=tk.DISABLED)
    
    def show(self):
        self.frame.pack(fill=tk.BOTH, expand=True)
    
    def hide(self):
        self.frame.pack_forget()