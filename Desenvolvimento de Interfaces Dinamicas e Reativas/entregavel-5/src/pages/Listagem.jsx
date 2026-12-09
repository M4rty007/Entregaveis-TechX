import { Link } from 'react-router-dom';

const ITENS = [
  { id: '101', nome: 'Curso de React Fundamentos', categoria: 'Frontend' },
  { id: '202', nome: 'Design System com Tailwind CSS', categoria: 'UI/UX' },
  { id: '303', nome: 'Arquitetura de SPAs com React Router', categoria: 'Rotas' },
];

export default function Listagem() {
  return (
    <div className="bg-white p-8 rounded-xl shadow-sm border border-slate-200">
      <h1 className="text-2xl font-bold text-slate-900 mb-4">Listagem de Itens</h1>
      <div className="space-y-3">
        {ITENS.map((item) => (
          <div key={item.id} className="p-4 border border-slate-200 rounded-lg flex justify-between items-center">
            <div>
              <h2 className="font-semibold text-slate-800">{item.nome}</h2>
              <span className="text-xs text-slate-500">{item.categoria}</span>
            </div>
            <Link
              to={`/item/${item.id}`}
              className="px-4 py-2 bg-slate-900 text-white text-sm rounded-lg hover:bg-slate-700"
            >
              Ver Detalhes (ID: {item.id})
            </Link>
          </div>
        ))}
      </div>
    </div>
  );
}
