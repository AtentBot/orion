"""Gerador frontend React 18 + TypeScript + Tailwind."""
from orion.models import GeneratedFile, ProjectPlan, EntityDefinition

def generate_frontend_files(plan: ProjectPlan) -> list[GeneratedFile]:
    files = [
        GeneratedFile(path="frontend/package.json", language="json", content=f'{{"name":"{plan.project_name}","private":true,"version":"1.0.0","type":"module","scripts":{{"dev":"vite","build":"vite build"}},"dependencies":{{"react":"^18.3.0","react-dom":"^18.3.0","react-router-dom":"^6.22.0","axios":"^1.6.0","react-hook-form":"^7.50.0","zod":"^3.22.0","@hookform/resolvers":"^3.3.0","zustand":"^4.5.0","recharts":"^2.12.0"}},"devDependencies":{{"@types/react":"^18.3.0","@types/react-dom":"^18.3.0","@vitejs/plugin-react":"^4.2.0","autoprefixer":"^10.4.0","postcss":"^8.4.0","tailwindcss":"^3.4.0","typescript":"^5.4.0","vite":"^5.2.0"}}}}'),
        GeneratedFile(path="frontend/tsconfig.json", language="json", content='{{"compilerOptions":{{"target":"ES2020","lib":["ES2020","DOM"],"module":"ESNext","jsx":"react-jsx","strict":true,"moduleResolution":"bundler","noEmit":true}},"include":["src"]}}'),
        GeneratedFile(path="frontend/vite.config.ts", language="typescript", content="import{{defineConfig}}from'vite'\nimport react from'@vitejs/plugin-react'\nexport default defineConfig({{plugins:[react()],server:{{port:3000,proxy:{{'/api':{{target:'http://localhost:8000',changeOrigin:true}}}}}}}})"),
        GeneratedFile(path="frontend/tailwind.config.js", language="javascript", content="export default{{content:['./index.html','./src/**/*.{{js,ts,jsx,tsx}}'],theme:{{extend:{{}}}},plugins:[]}}"),
        GeneratedFile(path="frontend/postcss.config.js", language="javascript", content="export default{{plugins:{{tailwindcss:{{}},autoprefixer:{{}}}}}}"),
        GeneratedFile(path="frontend/index.html", language="html", content=f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/><title>{plan.display_name or plan.project_name}</title></head><body><div id="root"></div><script type="module" src="/src/main.tsx"></script></body></html>'),
        GeneratedFile(path="frontend/src/main.tsx", language="typescript", content="import React from'react'\nimport ReactDOM from'react-dom/client'\nimport{{BrowserRouter}}from'react-router-dom'\nimport App from'./App'\nimport'./styles/globals.css'\nReactDOM.createRoot(document.getElementById('root')!).render(<React.StrictMode><BrowserRouter><App/></BrowserRouter></React.StrictMode>)"),
        GeneratedFile(path="frontend/src/styles/globals.css", language="css", content="@tailwind base;\n@tailwind components;\n@tailwind utilities;\n"),
        GeneratedFile(path="frontend/src/services/api.ts", language="typescript", content=_api_ts()),
        GeneratedFile(path="frontend/src/services/auth.ts", language="typescript", content=_auth_ts()),
        GeneratedFile(path="frontend/src/hooks/useAuth.ts", language="typescript", content=_use_auth()),
        GeneratedFile(path="frontend/src/pages/LoginPage.tsx", language="typescript", content=_login()),
        GeneratedFile(path="frontend/src/components/Layout.tsx", language="typescript", content=_layout(plan)),
        GeneratedFile(path="frontend/src/App.tsx", language="typescript", content=_app(plan)),
        GeneratedFile(path="frontend/Dockerfile", language="dockerfile", content="FROM node:20-alpine AS build\nWORKDIR /app\nCOPY package*.json ./\nRUN npm install\nCOPY . .\nRUN npm run build\n\nFROM nginx:alpine\nCOPY --from=build /app/dist /usr/share/nginx/html\nCOPY nginx.conf /etc/nginx/conf.d/default.conf\nEXPOSE 80\nCMD [\"nginx\",\"-g\",\"daemon off;\"]"),
        GeneratedFile(path="frontend/nginx.conf", content="server{listen 80;location /{root /usr/share/nginx/html;index index.html;try_files $uri $uri/ /index.html;}location /api{proxy_pass http://backend:8000;proxy_set_header Host $host;}}"),
    ]
    for e in plan.entities:
        files.append(GeneratedFile(path=f"frontend/src/pages/{e.name.replace(' ','')}Page.tsx", language="typescript", content=_entity_page(e)))
    return files

def _api_ts() -> str:
    return "import axios from'axios'\nconst api=axios.create({baseURL:'/api'})\napi.interceptors.request.use(c=>{const t=localStorage.getItem('token');if(t)c.headers.Authorization=`Bearer ${t}`;return c})\napi.interceptors.response.use(r=>r,e=>{if(e.response?.status===401){localStorage.removeItem('token');window.location.href='/'}return Promise.reject(e)})\nexport default api"

def _auth_ts() -> str:
    return "import api from'./api'\nexport const login=async(email:string,password:string)=>{const f=new URLSearchParams();f.append('username',email);f.append('password',password);const{data}=await api.post('/auth/login',f);localStorage.setItem('token',data.access_token);return data}\nexport const register=async(email:string,password:string,name:string)=>{const{data}=await api.post('/auth/register',{email,password,full_name:name});return data}\nexport const logout=()=>{localStorage.removeItem('token');window.location.href='/'}"

def _use_auth() -> str:
    return "import{useState,useEffect}from'react'\nimport api from'../services/api'\nexport function useAuth(){const[user,setUser]=useState<any>(null);const[loading,setLoading]=useState(true);useEffect(()=>{api.get('/auth/me').then(r=>setUser(r.data)).catch(()=>setUser(null)).finally(()=>setLoading(false))},[]);return{user,loading,isAuthenticated:!!user}}"

def _login() -> str:
    return """import{useState}from'react'
import{login}from'../services/auth'
export default function LoginPage(){
  const[email,setEmail]=useState('');const[pw,setPw]=useState('');const[err,setErr]=useState('')
  const go=async(e:React.FormEvent)=>{e.preventDefault();setErr('');try{await login(email,pw);window.location.href='/'}catch{setErr('Credenciais inválidas')}}
  return(<div className="min-h-screen flex items-center justify-center bg-gray-50"><div className="max-w-md w-full bg-white rounded-xl shadow-lg p-8">
    <h1 className="text-2xl font-bold text-center mb-6">Login</h1>
    {err&&<p className="text-red-500 text-sm mb-4">{err}</p>}
    <form onSubmit={go} className="space-y-4">
      <input type="email" placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} className="w-full px-4 py-2 border rounded-lg" required/>
      <input type="password" placeholder="Senha" value={pw} onChange={e=>setPw(e.target.value)} className="w-full px-4 py-2 border rounded-lg" required/>
      <button type="submit" className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700">Entrar</button>
    </form></div></div>)}"""

def _layout(plan: ProjectPlan) -> str:
    links = "\\n        ".join(f'<a href="/{e.name.lower().replace(" ","-")}s" className="block px-4 py-2 rounded-lg hover:bg-gray-100">{e.name}s</a>' for e in plan.entities)
    n = plan.display_name or plan.project_name
    return f"""import{{ReactNode}}from'react'
import{{logout}}from'../services/auth'
export default function Layout({{children}}:{{children:ReactNode}}){{
  return(<div className="min-h-screen flex bg-gray-50">
    <aside className="w-64 bg-white border-r p-6">
      <h2 className="text-lg font-bold mb-6">{n}</h2>
      <nav className="space-y-1">{links}</nav>
      <button onClick={{logout}} className="mt-8 text-sm text-red-500 hover:underline">Sair</button>
    </aside>
    <main className="flex-1">{{children}}</main>
  </div>)}}"""

def _app(plan: ProjectPlan) -> str:
    imps = "\n".join(f"import {e.name.replace(' ','')}Page from'./pages/{e.name.replace(' ','')}Page'" for e in plan.entities)
    routes = "\n        ".join(f'<Route path="/{e.name.lower().replace(" ","-")}s" element={{<{e.name.replace(" ","")}Page/>}}/>' for e in plan.entities)
    first = "/" + plan.entities[0].name.lower().replace(" ","-") + "s" if plan.entities else "/"
    return f"""import{{Routes,Route,Navigate}}from'react-router-dom'
import LoginPage from'./pages/LoginPage'
import Layout from'./components/Layout'
{imps}
export default function App(){{
  const t=localStorage.getItem('token')
  if(!t)return<Routes><Route path="*" element={{<LoginPage/>}}/></Routes>
  return(<Layout><Routes>
        {routes}
        <Route path="*" element={{<Navigate to="{first}"/>}}/>
  </Routes></Layout>)}}"""

def _entity_page(entity: EntityDefinition) -> str:
    cn = entity.name.replace(" ",""); slug = entity.name.lower().replace(" ","_")
    ths = "\\n              ".join(f'<th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase">{f.name}</th>' for f in entity.fields[:5])
    tds = "\\n              ".join(f'<td className="px-4 py-3 text-sm">{{item.{f.name}}}</td>' for f in entity.fields[:5])
    return f"""import{{useState,useEffect}}from'react'
import api from'../services/api'
export default function {cn}Page(){{
  const[items,setItems]=useState<any[]>([]);const[loading,setLoading]=useState(true)
  useEffect(()=>{{api.get('/{slug}s').then(r=>setItems(r.data.items||[])).finally(()=>setLoading(false))}},[])
  if(loading)return<div className="p-6">Carregando...</div>
  return(<div className="p-6">
    <div className="flex justify-between items-center mb-6">
      <h1 className="text-2xl font-bold">{entity.name}s</h1>
      <button className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700">Novo</button>
    </div>
    <div className="bg-white rounded-xl shadow overflow-hidden">
      <table className="min-w-full divide-y divide-gray-200">
        <thead className="bg-gray-50"><tr>{ths}<th className="px-4 py-3">Ações</th></tr></thead>
        <tbody className="divide-y divide-gray-200">
          {{items.map(item=>(<tr key={{item.id}}>{tds}
            <td className="px-4 py-3 text-sm space-x-2"><button className="text-blue-600">Editar</button><button className="text-red-600">Excluir</button></td></tr>))}}
        </tbody>
      </table>
      {{items.length===0&&<p className="p-6 text-center text-gray-400">Nenhum registro.</p>}}
    </div></div>)}}"""
