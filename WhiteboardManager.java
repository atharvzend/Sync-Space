import java.util.*;
import java.util.concurreent.*;

public class WhiteboardManager {
    private List<String> strokes;
    private int maxStrokes;
    
    public WhiteboardManager() {
        this.strokes = Collections.synchronizedList(new ArrayList<>());
        this.maxStrokes = 10000; // Limit to prevent memory issues
    }
    
    public WhiteboardManager(int maxStrokes) {
        this.strokes = Collections.synchronizedList(new ArrayList<>());
        this.maxStrokes = maxStrokes;
    }
    
    public void addStroke(String stroke) {
        synchronized(strokes) {
            // If we've reached the max, remove oldest strokes
            if (strokes.size() >= maxStrokes) {
                strokes.remove(0);
            }
            strokes.add(stroke);
        }
    }
    
    public List<String> getStrokes() {
        synchronized(strokes) {
            return new ArrayList<>(strokes);
        }
    }
    
    public void clear() {
        synchronized(strokes) {
            strokes.clear();
        }
    }
    
    public int getStrokeCount() {
        return strokes.size();
    }
    
    public boolean isEmpty() {
        return strokes.isEmpty();
    }
    
    public void setMaxStrokes(int maxStrokes) {
        this.maxStrokes = maxStrokes;
        // Trim if necessary
        synchronized(strokes) {
            while (strokes.size() > maxStrokes) {
                strokes.remove(0);
            }
        }
    }
    
    public int getMaxStrokes() {
        return maxStrokes;
    }
}