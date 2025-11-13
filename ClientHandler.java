import java.io.*;
import java.net.*;
import java.util.*;

public class ClientHandler implements Runnable {
    private Socket socket;
    private PrintWriter out;
    private BufferedReader in;
    private String username;
    
    public ClientHandler(Socket socket) {
        this.socket = socket;
    }
    
    @Override
    public void run() {
        try {
            in = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            out = new PrintWriter(socket.getOutputStream(), true);
            
            // Get username
            username = in.readLine();
            if (username == null || username.trim().isEmpty()) {
                out.println("ERROR|Invalid username");
                socket.close();
                return;
            }
            
            // Check if username already taken
            if (CollabServer.getUser(username) != null) {
                out.println("ERROR|Username already taken");
                socket.close();
                return;
            }
            
            CollabServer.addUser(username, this);
            out.println("SUCCESS|Welcome " + username);
            
            // Handle messages
            String message;
            while ((message = in.readLine()) != null) {
                handleMessage(message);
            }
            
        } catch (IOException e) {
            System.out.println("Client disconnected: " + username);
        } finally {
            cleanup();
        }
    }
    
    private void handleMessage(String message) {
        String[] parts = message.split("\\|", 5);
        if (parts.length == 0) return;
        
        String command = parts[0];
        
        try {
            switch (command) {
                case "CREATE_WORKSPACE":
                    if (parts.length >= 3) {
                        createWorkspace(parts[1], parts[2]);
                    }
                    break;
                    
                case "JOIN_WORKSPACE":
                    if (parts.length >= 3) {
                        joinWorkspace(parts[1], parts[2]);
                    }
                    break;
                    
                case "GET_WORKSPACES":
                    sendWorkspaceList();
                    break;
                    
                case "CHAT":
                    if (parts.length >= 3) {
                        handleChat(parts[1], parts[2]);
                    }
                    break;
                    
                case "DRAW":
                    if (parts.length >= 5) {
                        handleDraw(parts[1], parts[2], parts[3], parts[4]);
                    }
                    break;
                    
                case "CLEAR_BOARD":
                    if (parts.length >= 2) {
                        clearWhiteboard(parts[1]);
                    }
                    break;
                    
                case "ADD_TASK":
                    if (parts.length >= 4) {
                        addTask(parts[1], parts[2], parts[3]);
                    }
                    break;
                    
                case "TOGGLE_TASK":
                    if (parts.length >= 3) {
                        toggleTask(parts[1], parts[2]);
                    }
                    break;
                    
                case "DELETE_TASK":
                    if (parts.length >= 3) {
                        deleteTask(parts[1], parts[2]);
                    }
                    break;
                    
                case "GET_TASKS":
                    if (parts.length >= 2) {
                        sendTasks(parts[1]);
                    }
                    break;
            }
        } catch (Exception e) {
            out.println("ERROR|" + e.getMessage());
            e.printStackTrace();
        }
    }
    
    private void createWorkspace(String name, String password) {
        if (CollabServer.getWorkspace(name) != null) {
            out.println("ERROR|Workspace already exists");
            return;
        }
        
        Workspace workspace = new Workspace(name, password, username);
        CollabServer.addWorkspace(name, workspace);
        workspace.addMember(username);
        out.println("WORKSPACE_CREATED|" + name);
        System.out.println("[WORKSPACE] Created: " + name + " by " + username);
    }
    
    private void joinWorkspace(String name, String password) {
        Workspace workspace = CollabServer.getWorkspace(name);
        
        if (workspace == null) {
            out.println("ERROR|Workspace does not exist");
            return;
        }
        
        if (!workspace.checkPassword(password)) {
            out.println("ERROR|Incorrect password");
            return;
        }
        
        workspace.addMember(username);
        out.println("WORKSPACE_JOINED|" + name + "|" + workspace.getLeader());
        
        // Send existing drawing
        for (String stroke : workspace.getDrawingStrokes()) {
            out.println(stroke);
        }
        
        // Send existing tasks
        for (String task : workspace.getTasks()) {
            out.println(task);
        }
        
        // Notify others
        broadcastToWorkspace(name, "MEMBER_JOINED|" + username, username);
        System.out.println("[WORKSPACE] " + username + " joined: " + name);
    }
    
    private void sendWorkspaceList() {
        StringBuilder list = new StringBuilder("WORKSPACE_LIST|");
        for (Workspace ws : CollabServer.getAllWorkspaces()) {
            list.append(ws.getName()).append(":").append(ws.getMemberCount()).append(",");
        }
        out.println(list.toString());
    }
    
    private void handleChat(String workspace, String message) {
        String timestamp = new java.text.SimpleDateFormat("HH:mm:ss").format(new Date());
        String formatted = "CHAT_MSG|" + username + "|" + message + "|" + timestamp;
        broadcastToWorkspace(workspace, formatted, null);
        System.out.println("[CHAT] " + workspace + " - " + username + ": " + message);
    }
    
    private void handleDraw(String workspace, String x, String y, String color) {
        Workspace ws = CollabServer.getWorkspace(workspace);
        if (ws != null) {
            String drawData = "DRAW_POINT|" + x + "|" + y + "|" + color;
            ws.addDrawingStroke(drawData);
            broadcastToWorkspace(workspace, drawData, username);
        }
    }
    
    private void clearWhiteboard(String workspace) {
        Workspace ws = CollabServer.getWorkspace(workspace);
        if (ws != null) {
            ws.clearDrawing();
            broadcastToWorkspace(workspace, "CLEAR_BOARD|", null);
            System.out.println("[WHITEBOARD] Cleared: " + workspace);
        }
    }
    
    private void addTask(String workspace, String taskName, String assignee) {
        Workspace ws = CollabServer.getWorkspace(workspace);
        if (ws != null) {
            String taskId = UUID.randomUUID().toString().substring(0, 8);
            ws.addTask(taskId, taskName, assignee);
            broadcastToWorkspace(workspace, "TASK_ADDED|" + taskId + "|" + taskName + "|" + assignee + "|false", null);
            System.out.println("[TASK] Added to " + workspace + ": " + taskName);
        }
    }
    
    private void toggleTask(String workspace, String taskId) {
        Workspace ws = CollabServer.getWorkspace(workspace);
        if (ws != null) {
            boolean completed = ws.toggleTask(taskId);
            broadcastToWorkspace(workspace, "TASK_TOGGLED|" + taskId + "|" + completed, null);
            System.out.println("[TASK] Toggled in " + workspace + ": " + taskId + " -> " + completed);
        }
    }
    
    private void deleteTask(String workspace, String taskId) {
        Workspace ws = CollabServer.getWorkspace(workspace);
        if (ws != null) {
            ws.deleteTask(taskId);
            broadcastToWorkspace(workspace, "TASK_DELETED|" + taskId, null);
            System.out.println("[TASK] Deleted from " + workspace + ": " + taskId);
        }
    }
    
    private void sendTasks(String workspace) {
        Workspace ws = CollabServer.getWorkspace(workspace);
        if (ws != null) {
            for (String task : ws.getTasks()) {
                out.println(task);
            }
        }
    }
    
    private void broadcastToWorkspace(String workspaceName, String message, String exclude) {
        Workspace workspace = CollabServer.getWorkspace(workspaceName);
        if (workspace == null) return;
        
        for (String member : workspace.getMembers()) {
            if (exclude != null && member.equals(exclude)) continue;
            
            ClientHandler handler = CollabServer.getUser(member);
            if (handler != null) {
                handler.send(message);
            }
        }
    }
    
    public void send(String message) {
        if (out != null) {
            out.println(message);
        }
    }
    
    public String getUsername() {
        return username;
    }
    
    private void cleanup() {
        if (username != null) {
            CollabServer.removeUser(username);
        }
        try {
            if (socket != null && !socket.isClosed()) {
                socket.close();
            }
        } catch (IOException e) {
            // Ignore
        }
    }
}