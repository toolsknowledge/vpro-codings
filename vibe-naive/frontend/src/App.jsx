import { useCallback, useEffect, useState } from "react";
import Sidebar from "./components/Sidebar.jsx";
import Toast from "./components/Toast.jsx";
import Dashboard from "./pages/Dashboard.jsx";
import Documents from "./pages/Documents.jsx";
import Chat from "./pages/Chat.jsx";
import { getDocuments, getHealth } from "./services/api.js";

export default function App() {
  const [page, setPage] = useState("dashboard");
  const [health, setHealth] = useState(null);
  const [documents, setDocuments] = useState([]);
  const [totalChunks, setTotalChunks] = useState(0);
  const [messages, setMessages] = useState([]);
  const [toast, setToast] = useState(null);

  const notify = useCallback((message, type = "success") => {
    setToast({ message, type });
    setTimeout(() => setToast(null), 3500);
  }, []);

  const refresh = useCallback(async () => {
    try {
      setHealth(await getHealth());
      const data = await getDocuments();
      setDocuments(data.documents);
      setTotalChunks(data.total_chunks);
    } catch {
      setHealth(null);
    }
  }, []);

  useEffect(() => {
    refresh();
    const timer = setInterval(refresh, 15000);
    return () => clearInterval(timer);
  }, [refresh]);

  return (
    <div className="layout">
      <Sidebar page={page} onNavigate={setPage} />
      <main className="content">
        {page === "dashboard" && <Dashboard health={health} documents={documents} totalChunks={totalChunks} onNavigate={setPage} />}
        {page === "documents" && <Documents documents={documents} onChanged={refresh} notify={notify} />}
        {page === "chat" && <Chat messages={messages} setMessages={setMessages} hasDocuments={documents.length > 0} />}
      </main>
      <Toast toast={toast} />
    </div>
  );
}
