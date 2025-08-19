import { useState } from "react";
import { api } from "./api";
import { useNavigate } from "react-router-dom";

function Register() {
  const [username, setUserName] = useState("");
  const [password, setPassword] = useState("");
  const navigate = useNavigate();

  async function handleSubmit(e) {
    e.preventDefault();
    console.log(username, password);
    try {
      let res = await api.post("/api/user/register", {
        username,
        password,
      });
      console.log(res ? res : "undefined");
      navigate("/login");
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
      <label htmlFor="password">password</label>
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

export default Register;
