"use client";

import { useState, useEffect } from "react";
import { useSession, signIn, signOut } from "next-auth/react";

export default function Home() {
  const { data: session } = useSession();
  const [filesTree, setFilesTree] = useState({});
  const [selectedFile, setSelectedFile] = useState(null);
  const [folder, setFolder] = useState("");

  // Fetch files from backend
  const fetchFiles = async () => {
    try {
      const res = await fetch("http://localhost:8000/files/", {
        credentials: "include", // 🔹 send session cookie
      });
      const data = await res.json();
      setFilesTree(data.files || {});
    } catch (err) {
      console.error("Error fetching files:", err);
    }
  };

  useEffect(() => {
    if (session) {
      fetchFiles();
    }
  }, [session]);

  // Upload file
  const handleUpload = async () => {
    if (!selectedFile) return alert("Select a file first!");
    const formData = new FormData();
    formData.append("file", selectedFile);

    const folderParam = folder ? `?folder=${folder}` : "";
    const res = await fetch(`http://localhost:8000/files/upload${folderParam}`, {
      method: "POST",
      body: formData,
      credentials: "include", // 🔹 send session cookie
    });

    if (res.ok) {
      alert("File uploaded!");
      setSelectedFile(null);
      setFolder("");
      fetchFiles();
    } else {
      const errorData = await res.text();
      console.error("Upload failed:", errorData);
      alert("Upload failed");
    }
  };

  // Delete file
  const handleDelete = async (filename) => {
    const res = await fetch(`http://localhost:8000/files/${filename}`, {
      method: "DELETE",
      credentials: "include", // 🔹 send session cookie
    });
    if (res.ok) fetchFiles();
    else console.error("Delete failed:", await res.text());
  };

  // Download file
  const handleDownload = async (filename) => {
    const res = await fetch(`http://localhost:8000/files/${filename}`, {
      credentials: "include", // 🔹 send session cookie
    });
    if (!res.ok) return alert("Download failed");

    const blob = await res.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    a.click();
    a.remove();
  };

  const handleSummarize = async (filename) => {
    try {
      const res = await fetch(`http://localhost:8000/files/summarize/${filename}`, {
        credentials: "include", // send session cookie
      });
      if (!res.ok) {
        const errorData = await res.text();
        console.error("Summarization failed:", errorData);
        return alert("Summarization failed");
      }
      const data = await res.json();
      alert(`Summary for ${filename}:\n\n${data.summary}`);
    } catch (err) {
      console.error("Error summarizing file:", err);
      alert("Summarization error");
    }
  };

  // 🔹 UI
  return (
    <div style={{ padding: "30px", fontFamily: "Arial, sans-serif", backgroundColor: "#f9f9f9", minHeight: "100vh" }}>
      {!session ? (
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", height: "100vh", backgroundColor: "#f2f2f2" }}>
          <h1 style={{ color: "#333" }}>Welcome to My Drive</h1>
          <button
            style={{ marginTop: "20px", padding: "10px 25px", backgroundColor: "#4285F4", color: "white", border: "none", borderRadius: "5px", cursor: "pointer", fontSize: "16px" }}
            onClick={() => signIn("google")}
          >
            Login with Google
          </button>
        </div>
      ) : (
        <>
          {/* Header */}
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "25px" }}>
            <h1 style={{ color: "#333" }}>My Drive</h1>
            <div>
              <span style={{ marginRight: "15px" }}>Hi, {session.user?.name}</span>
              <button
                onClick={() => signOut()}
                style={{ padding: "7px 15px", backgroundColor: "#f44336", color: "white", border: "none", borderRadius: "5px", cursor: "pointer" }}
              >
                Logout
              </button>
            </div>
          </div>

          {/* Upload Section */}
          <div style={{ display: "flex", alignItems: "center", marginBottom: "25px", gap: "10px" }}>
            <input
              type="text"
              placeholder="Folder (optional)"
              value={folder}
              onChange={(e) => setFolder(e.target.value)}
              style={{ padding: "7px", borderRadius: "5px", border: "1px solid #ccc", flex: "1" }}
            />
            <input type="file" onChange={(e) => setSelectedFile(e.target.files[0])} />
            <button
              onClick={handleUpload}
              style={{ padding: "8px 20px", backgroundColor: "#4CAF50", color: "white", border: "none", borderRadius: "5px", cursor: "pointer" }}
            >
              Upload
            </button>
          </div>

          {/* Folder Tree */}
          <FolderTree tree={filesTree} onDownload={handleDownload} onDelete={handleDelete} />
        </>
      )}
    </div>
  );
}

// 🔹 Recursive FolderTree Component
function FolderTree({ tree, pathPrefix = "", onDownload, onDelete }) {
  return (
    <ul style={{ listStyleType: "none", paddingLeft: "20px" }}>
      {Object.keys(tree).map((key) => {
        const currentPath = pathPrefix ? `${pathPrefix}/${key}` : key;
        const isFolder = typeof tree[key] === "object" && Object.keys(tree[key]).length > 0;

        return (
          <li key={currentPath} style={{ marginBottom: "8px" }}>
            {isFolder ? (
              <b style={{ color: "#555" }}>{key}</b>
            ) : (
              <>
                {key}
                <button
                  style={{ marginLeft: "10px", padding: "4px 10px", backgroundColor: "#008CBA", color: "white", border: "none", borderRadius: "5px", cursor: "pointer" }}
                  onClick={() => onDownload(currentPath)}
                >
                  Download
                </button>
                <button
                  style={{ marginLeft: "5px", padding: "4px 10px", backgroundColor: "#f44336", color: "white", border: "none", borderRadius: "5px", cursor: "pointer" }}
                  onClick={() => onDelete(currentPath)}
                >
                  Delete
                </button>
                {/* <button
                  style={{ marginLeft: "5px", padding: "4px 10px", backgroundColor: "#FF9800", color: "white", border: "none", borderRadius: "5px", cursor: "pointer" }}
                  onClick={async () => {
                    const res = await fetch(`http://localhost:8000/files/summarize/${currentPath}`, {
                      credentials: "include",
                    });
                    if (res.ok) {
                      const data = await res.json();
                      alert("Summary:\n" + data.summary);
                    } else {
                      alert("Failed to summarize file");
                    }
                  }}
                >
                  Summarize
                </button> */}
              </>
            )}
            {isFolder && <FolderTree tree={tree[key]} pathPrefix={currentPath} onDownload={onDownload} onDelete={onDelete} />}
          </li>
        );
      })}
    </ul>
  );
}
