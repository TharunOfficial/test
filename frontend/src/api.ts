const API = "http://127.0.0.1:8000";

export async function getTasks() {
  return fetch(API + "/tasks").then(r => r.json());
}

export async function getTask(id: number) {
  return fetch(API + "/tasks/" + id).then(r => r.json());
}

export async function submitTask(id: number, data: any) {
  const res = await fetch(API + "/tasks/" + id + "/submit", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  });
  const json = await res.json();
  if (!res.ok) throw new Error(json.detail || "Error");
  return json;
}
