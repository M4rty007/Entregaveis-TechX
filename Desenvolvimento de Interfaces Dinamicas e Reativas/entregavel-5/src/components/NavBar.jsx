import { NavLink } from 'react-router-dom';

export default function NavBar() {
  const classeLink = ({ isActive }) =>
    `px-4 py-2 rounded-lg font-medium transition-colors ${
      isActive ? 'bg-blue-600 text-white' : 'text-slate-200 hover:bg-slate-800'
    }`;

  return (
    <nav className="fixed top-0 left-0 right-0 bg-slate-900 text-white shadow-md z-10">
      <div className="max-w-4xl mx-auto px-6 h-16 flex items-center justify-between">
        <span className="font-bold text-lg">ReactSPA Semana 12</span>
        <div className="flex gap-2">
          <NavLink to="/" className={classeLink} end>
            Home
          </NavLink>
          <NavLink to="/listagem" className={classeLink}>
            Listagem
          </NavLink>
          <NavLink to="/item/101" className={classeLink}>
            Detalhes (#101)
          </NavLink>
        </div>
      </div>
    </nav>
  );
}
