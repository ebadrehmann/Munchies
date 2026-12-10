import { Link } from "react-router-dom";
function NavBar() {
  return (
    <>
      <nav>
        {/* container */}
        <div class="flex bg-neutral-50  justify-between p-4">
          <Link
            to="/home"
            className="font-bold hover:text-orange-400 hover:animate-comic-shake text-xl"
          >
            MUNCHIES!
          </Link>

          <div class="flex gap-4">
            <Link to="/dashboard" class="hover:text-orange-300">
              Dashboard
            </Link>
            <Link to="/queue" class="hover:text-orange-300">
              Queue
            </Link>
          </div>
        </div>
      </nav>
    </>
  );
}

export default NavBar;
