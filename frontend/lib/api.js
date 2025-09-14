export async function fetchFiles() {
  const res = await fetch("http://127.0.0.1:8000/files");
  if (!res.ok) throw new Error("Failed to fetch files");
  return res.json();
}
