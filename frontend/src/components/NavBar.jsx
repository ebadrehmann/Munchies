import { Link } from "react-router-dom";
function NavBar() {
  return (
    <>
      <nav>
        {/* container */}
        <div className="flex bg-neutral-50 justify-between p-4">
          <Link
            to="/login"
            className="font-bold text-orange-400 hover:animate-comic-shake text-xl transition-transform duration-100 active:scale-95"
          >
            MUNCHIES!
          </Link>

          <div className="flex gap-4">
            <Link to="/dashboard" className="hover:text-orange-300 transition-transform duration-100 active:scale-95">
              Dashboard
            </Link>
            <Link to="/queue" className="hover:text-orange-300 transition-transform duration-100 active:scale-95">
              Queue
            </Link>
          </div>
        </div>
      </nav>
    </>
  );
}

export default NavBar;
