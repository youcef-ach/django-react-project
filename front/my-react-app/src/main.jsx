import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import { Navigate, RouterProvider, createBrowserRouter } from "react-router-dom";
import ProtectedRoute from "./ProtectedRoute.jsx";
import Home from "./Home.jsx";
import Login from "./login.jsx";
import Register from "./Register.jsx";
import NotFound from "./NotFound.jsx";

function Logout() {
  localStorage.clear()
  return <Navigate to="/login" />
}



const myRouter = createBrowserRouter([
  {
    path: "/",
    element: <ProtectedRoute />,
    children: [
      {
        index: true,
        element: <Home />
      }
    ]
  },
  {
    path: "/login",
    element: <Login />
  },
  {
    path: "/Register",
    element: <Register />
  },
  {
    path: "/logout",
    element: <Logout />
  },
  {
    path: "*",
    element: <NotFound />
  },
]);

createRoot(document.getElementById("root")).render(
  <RouterProvider router={myRouter} />
);