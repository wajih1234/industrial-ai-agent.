import { useState } from 'react'
import { uploadDataset } from '../api'

export default function FileUpload({ onUploaded }) {
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function start() {
    setLoading(true)
    setError('')
    try {
      const data = await uploadDataset(file)
      onUploaded({
        datasetId: data.dataset_id,
        filename: data.filename,
        rows: data.rows,
        columns: data.columns,
      })
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="w-full max-w-md rounded-xl bg-white p-8 shadow">
      <h1 className="text-2xl font-bold text-slate-800">IndustrialAI</h1>
      <p className="mt-1 text-sm text-slate-500">
        Import your production data to start the analysis.
      </p>

      <label className="mt-6 flex cursor-pointer flex-col items-center rounded-lg border-2 border-dashed border-slate-300 p-8 text-center hover:border-blue-500">
        <span className="text-sm text-slate-600">
          {file ? file.name : 'Click to choose a CSV or XLSX file'}
        </span>
        <input
          type="file"
          accept=".csv,.xlsx"
          className="hidden"
          onChange={(e) => setFile(e.target.files[0] || null)}
        />
      </label>

      {error && <p className="mt-3 text-sm text-red-600">{error}</p>}

      <button
        disabled={!file || loading}
        onClick={start}
        className="mt-6 w-full rounded-lg bg-blue-600 py-2 font-medium text-white disabled:cursor-not-allowed disabled:bg-slate-300"
      >
        {loading ? 'Uploading...' : 'Start analysis'}
      </button>
    </div>
  )
}