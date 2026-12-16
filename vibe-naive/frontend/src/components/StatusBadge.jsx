export default function StatusBadge({ ok, label }) {
  return <span className={`badge ${ok ? "ok" : "bad"}`}>{label}</span>;
}
