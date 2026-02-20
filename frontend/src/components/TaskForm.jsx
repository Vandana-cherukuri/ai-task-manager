import { useState } from "react";
import { addTask } from "../api";
import "./TaskForm.css";

export default function TaskForm({ onTaskCreated }) {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!title.trim()) return;

    await addTask({ title, description });

    setTitle("");
    setDescription("");
    onTaskCreated();
  };

  return (
    <form className="task-form" onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="Task title"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        required
      />

      <textarea
        placeholder="Task description (AI will analyze this)"
        value={description}
        onChange={(e) => setDescription(e.target.value)}
        rows={4}
      />

      <button type="submit">➕ Add Task</button>
    </form>
  );
}