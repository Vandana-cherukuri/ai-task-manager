const BASE_URL = "http://127.0.0.1:5000";

export const getTasks = async () => {
  const res = await fetch(`${BASE_URL}/tasks`);
  return res.json();
};

export const addTask = async (task) => {
  const res = await fetch(`${BASE_URL}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(task),
  });
  return res.json();
};

export const completeTask = async (id) => {
  const res = await fetch(`${BASE_URL}/tasks/${id}`, {
    method: "PUT",
  });
  return res.json();
};