import java.util.*;
import java.util.concurrent.*;

public class TaskManager {
    private Map<String, Task> tasks;
    
    public TaskManager() {
        this.tasks = new ConcurrentHashMap<>();
    }
    
    public void addTask(String id, String name, String assignee) {
        Task task = new Task(id, name, assignee);
        tasks.put(id, task);
    }
    
    public boolean toggleTask(String id) {
        Task task = tasks.get(id);
        if (task != null) {
            task.toggleCompleted();
            return task.isCompleted();
        }
        return false;
    }
    
    public void deleteTask(String id) {
        tasks.remove(id);
    }
    
    public Task getTask(String id) {
        return tasks.get(id);
    }
    
    public List<String> getTaskList() {
        List<String> taskList = new ArrayList<>();
        for (Task task : tasks.values()) {
            taskList.add(task.toProtocolString());
        }
        return taskList;
    }
    
    public int getTaskCount() {
        return tasks.size();
    }
    
    public int getCompletedTaskCount() {
        return (int) tasks.values().stream()
            .filter(Task::isCompleted)
            .count();
    }
    
    public void clear() {
        tasks.clear();
    }
    
    // Inner Task class
    public static class Task {
        private String id;
        private String name;
        private String assignee;
        private boolean completed;
        private long createdTime;
        
        public Task(String id, String name, String assignee) {
            this.id = id;
            this.name = name;
            this.assignee = assignee;
            this.completed = false;
            this.createdTime = System.currentTimeMillis();
        }
        
        public String getId() {
            return id;
        }
        
        public String getName() {
            return name;
        }
        
        public String getAssignee() {
            return assignee;
        }
        
        public boolean isCompleted() {
            return completed;
        }
        
        public void setCompleted(boolean completed) {
            this.completed = completed;
        }
        
        public void toggleCompleted() {
            this.completed = !this.completed;
        }
        
        public long getCreatedTime() {
            return createdTime;
        }
        
        public String toProtocolString() {
            return "TASK_ADDED|" + id + "|" + name + "|" + assignee + "|" + completed;
        }
        
        @Override
        public String toString() {
            return "Task{id='" + id + "', name='" + name + "', assignee='" + assignee + 
                   "', completed=" + completed + "}";
        }
    }
}