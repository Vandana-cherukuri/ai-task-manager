import { useEffect, useState } from "react";
import TaskForm from "./components/TaskForm";
import TaskList from "./components/TaskList";
import { getTasks } from "./api";
import "./App.css";

export default function App() {
  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    const data = await getTasks();
    setTasks(data);
  };

  return (
    <div className="app-container">
      <h1>🧠 AI Task Manager</h1>

      <TaskForm onTaskCreated={fetchTasks} />

      <TaskList tasks={tasks} onUpdate={fetchTasks} />
    </div>
  );
}