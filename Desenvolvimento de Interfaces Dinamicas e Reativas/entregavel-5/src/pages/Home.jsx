import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div className="bg-white p-8 rounded-xl shadow-sm border border-slate-200">
      <h1 className="text-3xl font-bold text-slate-900 mb-3">Bem-vindo à Aplicação Multi-Página (SPA)</h1>
      <p className="text-slate-600 mb-6">
        Navegue entre as rotas usando a NavBar acima sem recarregar o navegador.
      </p>
      <Link
        to="/listagem"
        className="inline-block px-5 py-2.5 bg-blue-600 text-white font-medium rounded-lg hover:bg-blue-700"
      >
        Ver Catálogo de Itens
      </Link>
    </div>
  );
}
