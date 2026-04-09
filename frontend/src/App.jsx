import { useState, useEffect } from "react";
import "./App.css";

const API = "http://localhost:5000";

function App() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [priority, setPriority] = useState("medium");
  const [error, setError] = useState("");

  useEffect(() => {
    fetch(API + "/tasks")
      .then(res => res.json())
      .then(data => setTasks(data))
      .catch(() => setError("Could not reach the server."));
  }, []);

  function addTask() {
    setError("");
    if (title.trim() === "") { setError("Please enter a title."); return; }
    fetch(API + "/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, priority })
    })
      .then(res => res.json())
      .then(newTask => { setTasks([newTask, ...tasks]); setTitle(""); })
      .catch(() => setError("Could not add task."));
  }

  function toggleTask(id) {
    fetch(API + "/tasks/" + id, { method: "PATCH" })
      .then(res => res.json())
      .then(updated => setTasks(tasks.map(t => t.id === id ? updated : t)));
  }

  function deleteTask(id) {
    fetch(API + "/tasks/" + id, { method: "DELETE" })
      .then(() => setTasks(tasks.filter(t => t.id !== id)));
  }

  const done = tasks.filter(t => t.done).length;
  const percent = tasks.length === 0 ? 0 : Math.round((done / tasks.length) * 100);

  return (
    <div className="page">
      <div className="glow glow-1" />
      <div className="glow glow-2" />

      <div className="container">
        <div className="header">
          <p className="eyebrow">Good day ✦</p>
          <h1 className="title">My Tasks</h1>
          <p className="subtitle">{done} of {tasks.length} completed</p>

          <div className="progress-bar-bg">
            <div className="progress-bar-fill" style={{ width: percent + "%" }} />
          </div>
        </div>

        <div className="form-area">
          <input
            className="input"
            type="text"
            placeholder="What needs to be done?"
            value={title}
            onChange={e => setTitle(e.target.value)}
            onKeyDown={e => e.key === "Enter" && addTask()}
          />
          <div className="form-row">
            <select className="select" value={priority} onChange={e => setPriority(e.target.value)}>
              <option value="low">🟢 Low</option>
              <option value="medium">🟡 Medium</option>
              <option value="high">🔴 High</option>
            </select>
            <button className="add-btn" onClick={addTask}>
              <span>Add Task</span>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
            </button>
          </div>
        </div>

        {error && <p className="error">⚠ {error}</p>}

        <div className="task-list">
          {tasks.length === 0 && (
            <div className="empty">
              <div className="empty-icon">🌸</div>
              <p>Nothing here yet.</p>
              <span>Add your first task above!</span>
            </div>
          )}
          {tasks.map(task => (
            <div key={task.id} className={`task-item ${task.done ? "done" : ""} priority-${task.priority}`}>
              <button className={`circle ${task.done ? "circle-done" : ""}`} onClick={() => toggleTask(task.id)}>
                {task.done && (
                  <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="3"><polyline points="20 6 9 17 4 12"/></svg>
                )}
              </button>
              <span className="task-title">{task.title}</span>
              <span className={`badge badge-${task.priority}`}>{task.priority}</span>
              <button className="delete-btn" onClick={() => deleteTask(task.id)}>
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
              </button>
            </div>
          ))}
        </div>

        {tasks.length > 0 && (
          <p className="footer-note">{percent}% done — keep going 🚀</p>
        )}
      </div>
    </div>
  );
}

export default App;