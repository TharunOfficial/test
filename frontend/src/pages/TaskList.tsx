import React from "react";
import { getTasks } from "../api";

export default function TaskList({ open }: { open:(id:number)=>void }) {
  const [tasks, setTasks] = React.useState<any[]>([]);
  const [loading, setLoading] = React.useState(true);
  const [q, setQ] = React.useState("");

  React.useEffect(()=>{
    getTasks().then(setTasks).finally(()=>setLoading(false));
  },[]);

  const filtered = tasks.filter(t =>
    t.title.toLowerCase().includes(q.toLowerCase())
  );

  return (
    <>
      <input className="input" placeholder="Search..." value={q} onChange={e=>setQ(e.target.value)} />

      {loading && <div>Loading...</div>}

      {filtered.map(t => (
        <div className="card" key={t.id}>
          <h3>{t.title}</h3>
          <p>{t.description.slice(0,120)}...</p>
          <button className="button" onClick={()=>open(t.id)}>View</button>
        </div>
      ))}
    </>
  );
}
