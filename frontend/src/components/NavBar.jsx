import { Link } from "react-router-dom";
function NavBar() {
  return (
    <>
      <nav>
        {/* container */}
        <div class="flex bg-neutral-50  justify-between p-4">
          <Link
            to="/home"
            className="font-bold hover:text-orange-400 hover:animate-comic-shake text-xl transition-transform duration-100 active:scale-95"
          >
            MUNCHIES!
          </Link>

          <div class="flex gap-4">
            <Link to="/dashboard" class="hover:text-orange-300 transition-transform duration-100 active:scale-95">
              Dashboard
            </Link>
            <Link to="/queue" class="hover:text-orange-300 transition-transform duration-100 active:scale-95">
              Queue
            </Link>
          </div>
        </div>
      </nav>
    </>
  );
}

export default NavBar;
