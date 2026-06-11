// import { useState } from "react";
// import API from "../services/api";

// function Login() {
//   const [email, setEmail] = useState("");

//   const [password, setPassword] = useState("");

//   const handleLogin = async (e) => {
//     e.preventDefault();

//     try {
//       const formData = new FormData();

//       formData.append("username", email);

//       formData.append("password", password);

//       const response = await API.post("/auth/login", formData);

//       localStorage.setItem("token", response.data.access_token);

//       alert("Login successful");

//       window.location.href = "/dashboard";
//     } catch (error) {
//       console.log(error);

//       alert("Login failed");
//     }
//   };

//   return (
//     <div className="min-h-screen flex items-center justify-center bg-gray-100">
//       <form
//         onSubmit={handleLogin}
//         className="bg-white p-10 rounded-2xl shadow-lg w-[400px]"
//       >
//         <h1 className="text-3xl font-bold mb-6 text-center text-blue-600">
//           Login
//         </h1>

//         <input
//           type="email"
//           placeholder="Email"
//           className="w-full border p-3 rounded-lg mb-4"
//           value={email}
//           onChange={(e) => setEmail(e.target.value)}
//         />

//         <input
//           type="password"
//           placeholder="Password"
//           className="w-full border p-3 rounded-lg mb-6"
//           value={password}
//           onChange={(e) => setPassword(e.target.value)}
//         />

//         <button className="w-full bg-blue-600 text-white p-3 rounded-lg hover:bg-blue-700">
//           Login
//         </button>
//       </form>
//     </div>
//   );
// }

// export default Login;

import { useState } from "react";

import { useNavigate } from "react-router-dom";

import API from "../services/api";

function Login() {
  const navigate = useNavigate();

  const [email, setEmail] = useState("");

  const [password, setPassword] = useState("");

  const [loading, setLoading] = useState(false);

  const handleLogin = async (e) => {
    e.preventDefault();

    try {
      setLoading(true);

      const response = await API.post("/auth/login", {
        email: email,
        password: password,
      });

      console.log("LOGIN RESPONSE:", response.data);

      localStorage.setItem("token", response.data.access_token);

      alert("Login successful");

      navigate("/dashboard");
    } catch (error) {
      console.log("LOGIN ERROR:", error);

      if (error.response) {
        alert(JSON.stringify(error.response.data, null, 2));
      } else {
        alert("Login failed");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      className="
      min-h-screen
      flex
      items-center
      justify-center
      bg-gradient-to-br
      from-blue-100
      to-blue-300
    "
    >
      <form
        onSubmit={handleLogin}
        className="
          bg-white
          p-10
          rounded-3xl
          shadow-2xl
          w-[420px]
        "
      >
        <h1
          className="
          text-4xl
          font-bold
          mb-2
          text-center
          text-blue-700
        "
        >
          AI Business Brain
        </h1>

        <p
          className="
          text-center
          text-gray-500
          mb-8
        "
        >
          Login to your analytics dashboard
        </p>

        {/* Email */}

        <div className="mb-5">
          <label
            className="
            block
            mb-2
            font-medium
          "
          >
            Email
          </label>

          <input
            type="email"
            placeholder="Enter your email"
            className="
              w-full
              border
              border-gray-300
              p-3
              rounded-xl
              focus:outline-none
              focus:ring-2
              focus:ring-blue-400
            "
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
        </div>

        {/* Password */}

        <div className="mb-8">
          <label
            className="
            block
            mb-2
            font-medium
          "
          >
            Password
          </label>

          <input
            type="password"
            placeholder="Enter your password"
            className="
              w-full
              border
              border-gray-300
              p-3
              rounded-xl
              focus:outline-none
              focus:ring-2
              focus:ring-blue-400
            "
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
        </div>

        {/* Login Button */}

        <button
          type="submit"
          disabled={loading}
          className="
            w-full
            bg-blue-600
            text-white
            p-3
            rounded-xl
            hover:bg-blue-700
            transition
            disabled:bg-gray-400
            flex
            items-center
            justify-center
            gap-3
          "
        >
          {loading ? (
            <>
              <div
                className="
                  w-5
                  h-5
                  border-2
                  border-white
                  border-t-transparent
                  rounded-full
                  animate-spin
                "
              ></div>
              Logging in...
            </>
          ) : (
            "Login"
          )}
        </button>
      </form>
    </div>
  );
}

export default Login;