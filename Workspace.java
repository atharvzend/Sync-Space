import java.util.*;
import java.util.concurrent.*;

public class Workspace {
    private String name;
    private String password;
    private String leader;
    private Set<String> members;
    private WhiteboardManager whiteboardManager;
    private TaskManager taskManager;
    
    public Workspace(String name, String password, String leader) {
        this.name = name;
        this.password = password;
        this.leader = leader;
        this.members = ConcurrentHashMap.newKeySet();
        this.whiteboardManager = new WhiteboardManager();
        this.taskManager = new TaskManager();
    }
    
    // Basic getters
    public String getName() { 
        return name; 
    }
    
    public String getLeader() { 
        return leader; 
    }
    
    public boolean checkPassword(String pwd) { 
        return password.equals(pwd); 
    }
    
    // Member management
    public void addMember(String username) {
        members.add(username);
    }
    
    public void removeMember(String username) {
        members.remove(username);
    }
    
    public Set<String> getMembers() {
        return new HashSet<>(members);
    }
    
    public int getMemberCount() {
        return members.size();
    }
    
    public boolean hasMember(String username) {
        return members.contains(username);
    }
    
    // Whiteboard delegation
    public void addDrawingStroke(String stroke) {
        whiteboardManager.addStroke(stroke);
    }
    
    public List<String> getDrawingStrokes() {
        return whiteboardManager.getStrokes();
    }
    
    public void clearDrawing() {
        whiteboardManager.clear();
    }
    
    // Task delegation
    public void addTask(String id, String name, String assignee) {
        taskManager.addTask(id, name, assignee);
    }
    
    public boolean toggleTask(String id) {
        return taskManager.toggleTask(id);
    }
    
    public void deleteTask(String id) {
        taskManager.deleteTask(id);
    }
    
    public List<String> getTasks() {
        return taskManager.getTaskList();
    }
    
    @Override
    public String toString() {
        return "Workspace{name='" + name + "', members=" + members.size() + ", leader='" + leader + "'}";
    }
}