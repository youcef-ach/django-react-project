import { useState } from "react";
import { api } from "./api";
import { useNavigate } from "react-router-dom";

function login() {
  const [username, setUserName] = useState("");
  const [password, setPassword] = useState("");
  const navigate = useNavigate();

  async function handleSubmit(e) {
    e.preventDefault();
    try {
      const res = await api.post("/api/token", {
        username,
        password,
      });
      console.log(res);
      localStorage.setItem("access-token", res.data.access);
      localStorage.setItem("refresh-token", res.data.refresh);
      navigate("/");
    } catch (err) {
      alert(err);
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      <label htmlFor="username">username</label>
      <input
        onChange={(e) => setUserName(e.target.value)}
        type="text"
        name="username"
        id="username"
      />
      <label htmlFor="password">username</label>
      <input
        onChange={(e) => setPassword(e.target.value)}
        type="password"
        name="password"
        id="password"
      />
      <button>submit</button>
    </form>
  );
}

export default login;