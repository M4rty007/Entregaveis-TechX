# Entregável 5 – React Router e SPA (Semana 12)

Aplicação Single Page Application (SPA) com React Router, utilizando `BrowserRouter`, `Routes`, `Route`, `NavLink`, layout padrão com `<Outlet />` e rota dinâmica `/item/:id` com `useParams`.

## Parte 4 – Reflexão (Para Pensar)

**Qual a diferença entre o roteamento tradicional do HTML (vários arquivos `.html`) e o roteamento de uma SPA (Single Page Application) com React Router?**

- **Roteamento Tradicional (Múltiplos arquivos `.html`):** A cada clique em um link, o navegador faz uma nova requisição ao servidor, baixa um documento HTML inteiro do zero e recarrega toda a página (causando um piscar na tela e perda do estado em memória).
- **Roteamento em uma SPA com React Router:** O navegador carrega apenas um único `index.html` inicial. Quando o usuário navega entre links (`Link` / `NavLink`), o React Router intercepta a mudança de URL via History API do navegador e troca **apenas os componentes internos na tela**, mantendo cabeçalhos, estados globais e proporcionando uma transição instantânea e fluida.
