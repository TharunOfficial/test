import React from "react";
import { getTask, submitTask } from "../api";

export default function TaskDetail({ id }:{id:number}) {
  const [task, setTask] = React.useState<any>(null);
  const [loading, setLoading] = React.useState(true);

  const [name,setName] = React.useState("");
  const [email,setEmail] = React.useState("");
  const [message,setMessage] = React.useState("");
  const [result,setResult] = React.useState("");

  React.useEffect(()=>{
    getTask(id).then(setTask).finally(()=>setLoading(false));
  },[id]);

  async function handleSubmit(e:any) {
    e.preventDefault();
    try {
      const res = await submitTask(id,{name,email,message});
      setResult("Success: " + res.submission_id);
      setName(""); setEmail(""); setMessage("");
      setTask(await getTask(id));
    } catch (err:any) {
      setResult("Error: "+err.message);
    }
  }

  if (loading) return <div>Loading...</div>;

  return (
    <>
      <div className="card">
        <h2>{task.title}</h2>
        <p>{task.description}</p>
        <div className="small">
          {task.submissions_count}/{task.max_submissions}
        </div>
      </div>

      <div className="card">
        <h3>Submit</h3>
        <form onSubmit={handleSubmit}>
          <input className="input" placeholder="Name" value={name} onChange={e=>setName(e.target.value)} required />
          <input className="input" placeholder="Email" type="email" value={email} onChange={e=>setEmail(e.target.value)} required />
          <textarea className="input" rows={3} placeholder="Message" value={message} onChange={e=>setMessage(e.target.value)}></textarea>
          <button className="button">Submit</button>
        </form>
        {result && <div style={{marginTop:10}}>{result}</div>}
      </div>
    </>
  );
}
