import { Outlet } from 'react-router-dom';
import NavBar from './NavBar';

export default function Layout() {
  return (
    <div className="min-h-screen bg-slate-50 flex flex-col pt-20">
      <NavBar />
      <main className="flex-1 max-w-4xl w-full mx-auto p-6">
        <Outlet />
      </main>
      <footer className="bg-white border-t border-slate-200 text-center py-4 text-sm text-slate-500">
        Desenvolvido por NetoOsants - Semana 12 (React Router e SPA)
      </footer>
    </div>
  );
}
