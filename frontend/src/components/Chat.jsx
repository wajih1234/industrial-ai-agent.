import { useState } from 'react'
import { sendMessage } from '../api'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
export default function Chat({ datasetId, onResults }) {
  const [messages, setMessages] = useState([
    { role: 'agent', text: 'Hello! Ask me a question about your production data.' },
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)

  async function send() {
    const text = input.trim()
    if (!text || loading) return

    setMessages((prev) => [...prev, { role: 'user', text }])
    setInput('')
    setLoading(true)

    try {
    const data = await sendMessage(text, datasetId)
      setMessages((prev) => [...prev, { role: 'agent', text: data.answer }])
      onResults(data.tool_results || {})
    } catch (e) {
      setMessages((prev) => [...prev, { role: 'agent', text: `Error: ${e.message}` }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex h-full flex-col">
      <div className="flex-1 space-y-3 overflow-auto pr-1">
        {messages.map((m, i) => (
          <div
            key={i}
            className={`max-w-[85%] whitespace-pre-wrap rounded-lg px-3 py-2 text-sm ${
              m.role === 'user'
                ? 'ml-auto bg-blue-600 text-white'
                : 'bg-slate-100 text-slate-800'
            }`}
          >
            {m.role === 'agent' ? (
  <div className="space-y-2 [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:list-decimal [&_ol]:pl-5 [&_strong]:font-semibold [&_table]:w-full [&_th]:border [&_th]:px-2 [&_th]:py-1 [&_td]:border [&_td]:px-2 [&_td]:py-1">
    <ReactMarkdown remarkPlugins={[remarkGfm]}>{m.text}</ReactMarkdown>
  </div>
) : (
  m.text
)}
          </div>
        ))}
        {loading && (
          <div className="max-w-[85%] rounded-lg bg-slate-100 px-3 py-2 text-sm text-slate-500">
            The agent is thinking...
          </div>
        )}
      </div>

      <div className="mt-3 flex gap-2">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && send()}
          placeholder="Ask a question..."
          className="flex-1 rounded-lg border border-slate-300 px-3 py-2 text-sm outline-none focus:border-blue-500"
        />
        <button
          onClick={send}
          disabled={loading}
          className="rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white hover:bg-blue-700 disabled:bg-slate-300"
        >
          Send
        </button>
      </div>
    </div>
  )
}