import { useEffect, useRef, useState } from "react";
import { sendQuestion } from "../services/api.js";

export default function Chat({ messages, setMessages, hasDocuments }) {
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function handleSend(e) {
    e.preventDefault();
    const text = question.trim();
    if (!text || loading) return;
    setQuestion("");
    setMessages((list) => [...list, { role: "user", text }]);
    setLoading(true);
    try {
      const result = await sendQuestion(text);
      setMessages((list) => [...list, { role: "ai", text: result.answer, sources: result.sources }]);
    } catch (error) {
      setMessages((list) => [...list, { role: "ai", text: error.message, isError: true }]);
    }
    setLoading(false);
  }

  return (
    <section className="chat">
      <div className="chat-header">
        <div>
          <h1>Chat</h1>
          <p className="subtitle">Answers are based only on your uploaded documents.</p>
        </div>
        {messages.length > 0 && <button className="btn" onClick={() => setMessages([])}>Clear conversation</button>}
      </div>

      <div className="messages">
        {messages.length === 0 && (
          <div className="card empty">
            <p>{hasDocuments ? "Ask a question about your documents." : "Upload a document first, then ask questions here."}</p>
          </div>
        )}
        {messages.map((m, i) => (
          <div key={i} className={`message ${m.role} ${m.isError ? "error" : ""}`}>
            <div className="bubble">{m.text}</div>
            {m.sources?.length > 0 && (
              <details className="sources">
                <summary>{m.sources.length} sources used</summary>
                {m.sources.map((s, j) => (
                  <div className="source" key={j}>
                    <strong>{s.filename} · page {s.page}</strong>
                    <p>{s.text}</p>
                  </div>
                ))}
              </details>
            )}
          </div>
        ))}
        {loading && <div className="message ai"><div className="bubble typing"><span /><span /><span /></div></div>}
        <div ref={bottomRef} />
      </div>

      <form className="chat-input" onSubmit={handleSend}>
        <input value={question} onChange={(e) => setQuestion(e.target.value)} placeholder="Ask something about your documents..." />
        <button className="btn primary" disabled={loading || !question.trim()}>Send</button>
      </form>
    </section>
  );
}
