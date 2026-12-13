import { Link } from "react-router-dom";

function Login() {
  return (
    <>
      <div className="flex flex-1 items-center justify-center flex-col">
        <div className="flex flex-col gap-5 min-w-2xs scale-125 items-top">
          <p className="font-bold text-2xl">Log In</p>
          <div className="flex flex-col">
            <label htmlFor="" className="text-xs mb-1">
              Email
            </label>
            <input type="text" className="bg-neutral-50 rounded-xs py-1" />
          </div>

          <div className="flex flex-col">
            <label htmlFor="" className="text-xs mb-1">
              Password
            </label>
            <input type="text" className="bg-neutral-50 rounded-xs py-1" />
          </div>

          <button className="bg-orange-400 text-white rounded-xs text-xs py-2 transition-transform duration-100 active:scale-99">
            Log In
          </button>
          <p className="text-xs mb-1">
            Don't have an account?{" "}
            <Link to="/register" className="text-orange-400 underline">
              Register
            </Link>
          </p>
        </div>
      </div>
    </>
  );
}

export default Login;
