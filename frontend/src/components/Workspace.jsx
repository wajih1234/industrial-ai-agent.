import Chat from './Chat'
import Results from './Results'
import { useState } from 'react'
export default function Workspace({ dataset, onReset }) {
    const [results, setResults] = useState({})
  const addResults = (newResults) => setResults((prev) => ({ ...prev, ...newResults }))
  return (
    <div className="flex h-screen w-full flex-col bg-slate-100">
      <header className="flex items-center justify-between bg-white px-6 py-3 shadow-sm">
        <h1 className="text-lg font-bold text-slate-800">IndustrialAI</h1>
        <div className="flex items-center gap-4 text-sm text-slate-600">
          <span>File: {dataset.filename}</span>
          <button onClick={onReset} className="text-blue-600 hover:underline">
            Change file
          </button>
        </div>
      </header>

      <main className="grid min-h-0 flex-1 grid-cols-1 grid-rows-[minmax(0,1fr)] gap-4 overflow-hidden p-4 md:grid-cols-2">
        <section className="min-h-0 rounded-xl bg-white p-4 shadow">
         <Chat datasetId={dataset.datasetId} onResults={addResults} />
        </section>
        <section className="overflow-auto rounded-xl bg-white p-4 shadow">
          <Results results={results} />
        </section>
      </main>
    </div>
  )
}