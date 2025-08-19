import React from "react";
import { createBrowserRouter, Outlet, RouterProvider } from "react-router-dom";

function test() {
  const myRouter = createBrowserRouter([
    {
      path: "",
      element: <h1>Empty</h1>,
    },
    // {
    //   path: "/",
    //   element: <h1>Root</h1>,
    // },

    // {
    //     index: true,
    //     element: <h1>Index</h1>
    // }
  ]);

  return <RouterProvider router={myRouter} />;
}

export default test;
