import React from "react";
import TaskList from "./pages/TaskList";
import TaskDetail from "./pages/TaskDetail";

export default function App() {
  const [page, setPage] = React.useState<{p: "list"|"detail", id?: number}>({p:"list"});

  return (
    <div className="container">
      <h1>Task Catalog</h1>
      {page.p === "detail" && (
        <button className="button" onClick={() => setPage({p:"list"})}>Back</button>
      )}

      {page.p === "list" && <TaskList open={(id)=>setPage({p:"detail", id})} />}
      {page.p === "detail" && <TaskDetail id={page.id!} />}
    </div>
  );
}
