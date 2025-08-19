import { jwtDecode } from "jwt-decode";
import { useNavigate, Navigate, Outlet } from "react-router-dom";
import { api } from "./api";
import { useEffect, useState } from "react";

export default function ProtectedRoute() {
  const [auth, setAuth] = useState(null);

  const refreshToken = async () => {
    const refresh = localStorage.getItem("refresh-token");
    const res = await api.post("http://localhost:8000/api/token/refresh", {
      refresh,
    });
    if (res.status == 200) {
      console.log(res);
      localStorage.setItem("access-token", res.data.access);
      setAuth(true);
    } else setAuth(false);
  };

  const accessToken = async () => {
    if (localStorage.getItem("access-token")) {
      const token = jwtDecode(localStorage.getItem("access-token"));
      console.log(token);
      if (token.exp < Date.now() / 1000) {
        console.log('expired')
        await refreshToken();
      }
      else {
        setAuth(true);
        console.log("not expired")
    }
    } else setAuth(false);
  };

  useEffect(() => {
    accessToken();
  }, []);

  const navigate = useNavigate();

  if (auth === null) return <h1>Loading...</h1>;
  else return auth ? <Outlet /> : <Navigate to="/login" />;

}