import StatusBadge from "../components/StatusBadge.jsx";

export default function Dashboard({ health, documents, totalChunks, onNavigate }) {
  const backendUp = health?.fastapi === "ok";
  const chromaUp = health?.chromadb === "connected";
  const ollamaUp = health?.ollama === "connected";
  const cards = [
    { label: "Documents", value: documents.length },
    { label: "Indexed chunks", value: totalChunks },
    { label: "Vector database", value: <StatusBadge ok={chromaUp} label={chromaUp ? "Connected" : "Offline"} /> },
    {
      label: "Chat",
      value: <StatusBadge ok={ollamaUp} label={ollamaUp ? "Ready" : "Ollama unavailable"} />,
    },
  ];

  return (
    <section>
      <h1>Welcome to vibe-naive</h1>
      <p className="subtitle">A simple Naive RAG app: upload PDFs, then ask questions about them.</p>
      {!backendUp && <div className="banner error">Backend is not reachable. Start FastAPI on port 8765.</div>}
      <div className="card-grid">
        {cards.map((card) => (
          <div className="card stat" key={card.label}>
            <span className="stat-label">{card.label}</span>
            <span className="stat-value">{card.value}</span>
          </div>
        ))}
      </div>
      {documents.length === 0 && (
        <div className="card empty">
          <p>No documents yet. Upload a PDF or try the sample to get started.</p>
          <button className="btn primary" onClick={() => onNavigate("documents")}>Go to Documents</button>
        </div>
      )}
    </section>
  );
}
