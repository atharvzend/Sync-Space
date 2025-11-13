import socket
import threading
from typing import Callable, Optional

class NetworkHandler:
    """Handles network communication with the server"""
    
    def __init__(self, host: str, port: int):
        self.host = host
        self.port = port
        self.sock: Optional[socket.socket] = None
        self.is_connected = False
        self.listener_thread: Optional[threading.Thread] = None
        self.message_callback: Optional[Callable[[str], None]] = None
        self.buffer = ""
        
    def connect(self, username: str) -> tuple[bool, str]:
        """
        Connect to the server and authenticate with username
        Returns: (success: bool, message: str)
        """
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.host, self.port))
            
            # Send username
            self.send_raw(username + '\n')
            
            # Wait for response
            response = self.sock.recv(1024).decode('utf-8').strip()
            
            if response.startswith('SUCCESS'):
                self.is_connected = True
                return True, "Connected successfully"
            else:
                self.disconnect()
                return False, response.split('|')[1] if '|' in response else "Connection failed"
                
        except Exception as e:
            self.disconnect()
            return False, f"Connection error: {str(e)}"
    
    def disconnect(self):
        """Disconnect from the server"""
        self.is_connected = False
        if self.sock:
            try:
                self.sock.close()
            except:
                pass
            self.sock = None
    
    def send_raw(self, message: str):
        """Send raw message to server (without adding newline)"""
        if self.sock and self.is_connected:
            try:
                self.sock.sendall(message.encode('utf-8'))
            except Exception as e:
                print(f"Error sending message: {e}")
                self.is_connected = False
    
    def send_message(self, message: str):
        """Send message to server (adds newline)"""
        self.send_raw(message + '\n')
    
    def start_listener(self, callback: Callable[[str], None]):
        """
        Start listening for messages from server
        callback: function to call with each received message
        """
        self.message_callback = callback
        self.listener_thread = threading.Thread(target=self._listen, daemon=True)
        self.listener_thread.start()
    
    def _listen(self):
        """Internal method to listen for incoming messages"""
        while self.is_connected:
            try:
                data = self.sock.recv(4096).decode('utf-8')
                if not data:
                    print("Server closed connection")
                    self.is_connected = False
                    break
                
                # Add to buffer and process complete lines
                self.buffer += data
                while '\n' in self.buffer:
                    line, self.buffer = self.buffer.split('\n', 1)
                    line = line.strip()
                    if line and self.message_callback:
                        self.message_callback(line)
                        
            except Exception as e:
                if self.is_connected:
                    print(f"Listener error: {e}")
                break
        
        # Connection lost
        if self.message_callback:
            self.message_callback("ERROR|Connection lost")
    
    def is_alive(self) -> bool:
        """Check if connection is still alive"""
        return self.is_connected and self.sock is not None


# Protocol helper functions
class Protocol:
    """Helper class for protocol message formatting"""
    
    @staticmethod
    def create_workspace(name: str, password: str) -> str:
        return f"CREATE_WORKSPACE|{name}|{password}"
    
    @staticmethod
    def join_workspace(name: str, password: str) -> str:
        return f"JOIN_WORKSPACE|{name}|{password}"
    
    @staticmethod
    def get_workspaces() -> str:
        return "GET_WORKSPACES"
    
    @staticmethod
    def send_chat(workspace: str, message: str) -> str:
        return f"CHAT|{workspace}|{message}"
    
    @staticmethod
    def send_draw(workspace: str, x: int, y: int, color: str) -> str:
        return f"DRAW|{workspace}|{x}|{y}|{color}"
    
    @staticmethod
    def clear_board(workspace: str) -> str:
        return f"CLEAR_BOARD|{workspace}"
    
    @staticmethod
    def add_task(workspace: str, name: str, assignee: str) -> str:
        return f"ADD_TASK|{workspace}|{name}|{assignee}"
    
    @staticmethod
    def toggle_task(workspace: str, task_id: str) -> str:
        return f"TOGGLE_TASK|{workspace}|{task_id}"
    
    @staticmethod
    def delete_task(workspace: str, task_id: str) -> str:
        return f"DELETE_TASK|{workspace}|{task_id}"
    
    @staticmethod
    def get_tasks(workspace: str) -> str:
        return f"GET_TASKS|{workspace}"
    
    @staticmethod
    def parse_message(message: str) -> tuple[str, list[str]]:
        """
        Parse a protocol message
        Returns: (command, parts_list)
        """
        parts = message.split('|')
        command = parts[0] if parts else ""
        return command, parts