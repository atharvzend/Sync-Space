import java.io.*;
import java.net.*;
import java.util.*;
import java.util.concurrent.*;

public class CollabServer {
    private static final int PORT = 5000;
    private static Map<String, ClientHandler> onlineUsers = new ConcurrentHashMap<>();
    private static Map<String, Workspace> workspaces = new ConcurrentHashMap<>();
    
    public static void main(String[] args) {
        System.out.println("╔════════════════════════════════════════╗");
        System.out.println("║  COLLABORATION SERVER STARTED          ║");
        System.out.println("║  Port: " + PORT + "                              ║");
        System.out.println("╚════════════════════════════════════════╝");
        
        try (ServerSocket serverSocket = new ServerSocket(PORT)) {
            System.out.println("\n[SERVER] Waiting for connections...\n");
            
            while (true) {
                Socket clientSocket = serverSocket.accept();
                ClientHandler handler = new ClientHandler(clientSocket);
                new Thread(handler).start();
            }
        } catch (IOException e) {
            System.err.println("[ERROR] Server error: " + e.getMessage());
            e.printStackTrace();
        }
    }
    
    public static synchronized void addUser(String username, ClientHandler handler) {
        onlineUsers.put(username, handler);
        System.out.println("[+] " + username + " connected (Total users: " + onlineUsers.size() + ")");
    }
    
    public static synchronized void removeUser(String username) {
        onlineUsers.remove(username);
        System.out.println("[-] " + username + " disconnected (Total users: " + onlineUsers.size() + ")");
        
        // Remove user from all workspaces
        for (Workspace workspace : workspaces.values()) {
            workspace.removeMember(username);
        }
    }
    
    public static Workspace getWorkspace(String name) {
        return workspaces.get(name);
    }
    
    public static synchronized void addWorkspace(String name, Workspace workspace) {
        workspaces.put(name, workspace);
    }
    
    public static synchronized void removeWorkspace(String name) {
        workspaces.remove(name);
        System.out.println("[WORKSPACE] Removed: " + name);
    }
    
    public static Collection<Workspace> getAllWorkspaces() {
        return new ArrayList<>(workspaces.values());
    }
    
    public static ClientHandler getUser(String username) {
        return onlineUsers.get(username);
    }
    
    public static int getUserCount() {
        return onlineUsers.size();
    }
    
    public static int getWorkspaceCount() {
        return workspaces.size();
    }
    
    public static Set<String> getOnlineUsernames() {
        return new HashSet<>(onlineUsers.keySet());
    }
}