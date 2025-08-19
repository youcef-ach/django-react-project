import React, { useEffect, useState } from "react";
import { api } from "./api";

function Home() {
  const [notes, setNotes] = useState([]);
  const [content, setContent] = useState("");
  const [title, setTitle] = useState("");

  const getNotes = () => {
    try {
      api.get("/api/notes").then((res) => {
        setNotes(res.data);
        console.log(res.data);
      });
    } catch (err) {
      console.log(err);
    }
  };

  useEffect(getNotes, []);

  const deletNote = (id) => {
    api
      .delete(`/api/notes/delete/${id}`)
      .then((res) => {
        if (res.status == 204) {
          alert("sucess");
          getNotes();
        } else alert("failed");
      })
      .catch((err) => alert(err));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    console.log(content, " ", title);
    api
      .post("/api/notes/", { content, title })
      .then((res) => {
        if (res.status == 201) {
          alert("note created");
          getNotes();
        } else alert("failed");
      })
      .catch((err) => alert(err));
  };

  const noteElements = notes.map((note) => (
    <div key={note.created_at}>
      <h1>{note.title}</h1>
      <h2>{note.content}</h2>
    </div>
  ));

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <label htmlFor="content">content</label>
        <input
          onChange={(e) => setContent(e.target.value)}
          type="text"
          name="content"
          id="content"
        />
        <label htmlFor="title">title</label>
        <input
          onChange={(e) => setTitle(e.target.value)}
          type="text"
          name="title"
          id="title"
        />
        <button>submit</button>
      </form>
      {noteElements}
    </div>
  );
}

export default Home;
