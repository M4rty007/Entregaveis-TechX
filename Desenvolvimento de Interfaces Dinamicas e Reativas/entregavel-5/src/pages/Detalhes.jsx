import { useParams, Link } from 'react-router-dom';

export default function Detalhes() {
  const { id } = useParams();

  return (
    <div className="bg-white p-8 rounded-xl shadow-sm border border-slate-200">
      <span className="inline-block px-3 py-1 bg-blue-100 text-blue-800 text-xs font-semibold rounded-full mb-3">
        Rota Dinâmica (/item/:id)
      </span>
      <h1 className="text-2xl font-bold text-slate-900 mb-2">Página de Detalhes do Item</h1>
      <p className="text-slate-600 mb-6">
        ID capturado da URL via hook <code className="bg-slate-100 px-2 py-0.5 rounded">useParams()</code>:{' '}
        <strong className="text-blue-600 text-xl">{id}</strong>
      </p>
      <Link to="/listagem" className="text-blue-600 font-medium hover:underline">
        ← Voltar para a Listagem
      </Link>
    </div>
  );
}
