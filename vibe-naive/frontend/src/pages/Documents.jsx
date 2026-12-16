import { useRef, useState } from "react";
import { deleteDocument, uploadPdf, uploadSample } from "../services/api.js";

const formatSize = (bytes) => (bytes < 1024 * 1024 ? `${(bytes / 1024).toFixed(1)} KB` : `${(bytes / 1024 / 1024).toFixed(2)} MB`);

export default function Documents({ documents, onChanged, notify }) {
  const inputRef = useRef(null);
  const [dragging, setDragging] = useState(false);
  const [uploads, setUploads] = useState([]); // files currently being sent

  const updateUpload = (name, changes) =>
    setUploads((list) => list.map((u) => (u.name === name ? { ...u, ...changes } : u)));

  async function uploadFile(file) {
    if (!file.name.toLowerCase().endsWith(".pdf")) {
      notify(`${file.name} is not a PDF.`, "error");
      return;
    }
    setUploads((list) => [...list, { name: file.name, size: file.size, progress: 0, stage: "Uploading" }]);
    try {
      await uploadPdf(file, (progress) =>
        updateUpload(file.name, { progress, stage: progress === 100 ? "Processing & indexing" : "Uploading" })
      );
      notify(`${file.name} indexed successfully.`);
      await onChanged();
    } catch (error) {
      notify(error.message, "error");
    }
    setUploads((list) => list.filter((u) => u.name !== file.name));
  }

  const uploadFiles = (files) => Array.from(files).forEach(uploadFile);

  async function handleSample() {
    setUploads((list) => [...list, { name: "sample_rag_knowledge.pdf", size: 0, progress: 100, stage: "Processing & indexing" }]);
    try {
      await uploadSample();
      notify("Sample PDF indexed successfully.");
      await onChanged();
    } catch (error) {
      notify(error.message, "error");
    }
    setUploads((list) => list.filter((u) => u.name !== "sample_rag_knowledge.pdf"));
  }

  async function handleDelete(doc) {
    try {
      await deleteDocument(doc.id);
      notify(`${doc.filename} deleted.`);
      await onChanged();
    } catch (error) {
      notify(error.message, "error");
    }
  }

  return (
    <section>
      <h1>Documents</h1>
      <p className="subtitle">Upload PDFs to build your knowledge base.</p>

      <div
        className={`dropzone ${dragging ? "dragging" : ""}`}
        onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
        onDragLeave={() => setDragging(false)}
        onDrop={(e) => { e.preventDefault(); setDragging(false); uploadFiles(e.dataTransfer.files); }}
      >
        <div className="dropzone-icon">⇪</div>
        <p>Drag & drop PDF files here</p>
        <div className="actions">
          <button className="btn primary" onClick={() => inputRef.current.click()}>Browse files</button>
          <button className="btn" onClick={handleSample}>Use sample PDF</button>
        </div>
        <input ref={inputRef} type="file" accept="application/pdf" multiple hidden
          onChange={(e) => { uploadFiles(e.target.files); e.target.value = ""; }} />
      </div>

      {uploads.map((u) => (
        <div className="card upload-row" key={u.name}>
          <div className="row-top">
            <strong>{u.name}</strong>
            <span>{u.size ? formatSize(u.size) : ""}</span>
          </div>
          <div className="progress"><div className="progress-bar" style={{ width: `${u.progress}%` }} /></div>
          <small className="muted">{u.stage}{u.stage === "Uploading" ? ` ${u.progress}%` : "..."}</small>
        </div>
      ))}

      <h2>Uploaded documents</h2>
      {documents.length === 0 ? (
        <div className="card empty"><p>No documents uploaded yet.</p></div>
      ) : (
        <div className="card table-wrap">
          <table>
            <thead>
              <tr><th>Name</th><th>Size</th><th>Chunks</th><th>Status</th><th></th></tr>
            </thead>
            <tbody>
              {documents.map((doc) => (
                <tr key={doc.id}>
                  <td className="doc-name">{doc.filename}</td>
                  <td>{formatSize(doc.size)}</td>
                  <td>{doc.chunks}</td>
                  <td><span className="badge ok">Indexed</span></td>
                  <td><button className="btn danger" onClick={() => handleDelete(doc)}>Delete</button></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
