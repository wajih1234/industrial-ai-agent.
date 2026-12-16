const API_URL = 'http://127.0.0.1:8000'

export async function uploadDataset(file) {
  const formData = new FormData()
  formData.append('file', file)

  const response = await fetch(`${API_URL}/datasets`, {
    method: 'POST',
    body: formData,
  })

  if (!response.ok) {
    const error = await response.json().catch(() => ({}))
    throw new Error(error.detail || 'Upload failed')
  }
  return response.json()
}
export async function sendMessage(message, datasetId) {
  const response = await fetch(`${API_URL}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, dataset_id: datasetId }),
  })

  if (!response.ok) {
    throw new Error('The agent could not answer')
  }
  return response.json()
}