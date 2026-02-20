import { completeTask } from "../api";
import "./TaskList.css";

export default function TaskList({ tasks, onUpdate }) {
  const handleComplete = async (id) => {
    await completeTask(id);
    onUpdate();
  };

  return (
    <div className="task-list">
      <h2>Tasks</h2>

      {tasks.length === 0 && (
        <p className="empty">No tasks yet. Add one above 👆</p>
      )}

      {tasks.map((task) => (
        <div className="task-card" key={task.id}>
          <div className="task-header">
            <h3 className={task.status === "Completed" ? "done" : ""}>
              {task.title}
            </h3>

            <span className={`priority ${task.priority?.toLowerCase()}`}>
              {task.priority}
            </span>
          </div>

          <p className="task-desc">{task.description}</p>

          <div className="task-footer">
            <span className="status">Status: {task.status}</span>

            {task.status !== "Completed" && (
              <button onClick={() => handleComplete(task.id)}>
                ✅ Mark Completed
              </button>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}