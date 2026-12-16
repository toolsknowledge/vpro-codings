const PAGES = [
  { id: "dashboard", label: "Dashboard", icon: "▦" },
  { id: "documents", label: "Documents", icon: "▤" },
  { id: "chat", label: "Chat", icon: "✦" },
];

export default function Sidebar({ page, onNavigate }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <span className="brand-logo">v</span>
        <span className="brand-name">vibe-naive</span>
      </div>
      <nav>
        {PAGES.map((p) => (
          <button key={p.id} className={`nav-item ${page === p.id ? "active" : ""}`} onClick={() => onNavigate(p.id)}>
            <span className="nav-icon">{p.icon}</span>
            <span className="nav-label">{p.label}</span>
          </button>
        ))}
      </nav>
    </aside>
  );
}
