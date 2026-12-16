const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8765";

async function request(path, options) {
  let response;
  try {
    response = await fetch(`${API_URL}${path}`, options);
  } catch {
    throw new Error("Cannot reach the backend. Is FastAPI running on port 8765?");
  }
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.detail || "Something went wrong.");
  return data;
}

export const getHealth = () => request("/api/health");
export const getDocuments = () => request("/api/documents");
export const deleteDocument = (id) => request(`/api/documents/${id}`, { method: "DELETE" });
export const uploadSample = () => request("/api/documents/sample", { method: "POST" });

export const sendQuestion = (question) =>
  request("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question }),
  });

// XMLHttpRequest is used here because fetch cannot report upload progress.
export function uploadPdf(file, onProgress) {
  return new Promise((resolve, reject) => {
    const xhr = new XMLHttpRequest();
    xhr.open("POST", `${API_URL}/api/documents/upload`);
    xhr.upload.onprogress = (e) => e.lengthComputable && onProgress(Math.round((e.loaded / e.total) * 100));
    xhr.onload = () => {
      const data = JSON.parse(xhr.responseText || "{}");
      xhr.status < 300 ? resolve(data) : reject(new Error(data.detail || "Upload failed."));
    };
    xhr.onerror = () => reject(new Error("Cannot reach the backend. Is FastAPI running on port 8765?"));
    const form = new FormData();
    form.append("file", file);
    xhr.send(form);
  });
}
