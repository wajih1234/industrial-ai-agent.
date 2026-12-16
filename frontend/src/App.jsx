import { useState } from 'react'
import FileUpload from './components/FileUpload'
import Workspace from './components/Workspace'

export default function App() {
  const [dataset, setDataset] = useState(null)

  if (!dataset) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-slate-100 p-4">
        <FileUpload onUploaded={setDataset} />
      </div>
    )
  }

  return <Workspace dataset={dataset} onReset={() => setDataset(null)} />
}