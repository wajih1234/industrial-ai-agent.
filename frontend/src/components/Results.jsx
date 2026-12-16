function KpiCard({ label, value }) {
  return (
    <div className="rounded-lg border border-slate-200 p-4">
      <p className="text-xs uppercase tracking-wide text-slate-500">{label}</p>
      <p className="mt-1 text-2xl font-bold text-slate-800">{value}</p>
    </div>
  )
}

function FactorsTable({ factors }) {
  return (
    <div className="mt-6">
      <h2 className="mb-3 text-sm font-semibold text-slate-700">
        Variables associated with defects
      </h2>
      <table className="w-full text-left text-sm">
        <thead className="text-xs uppercase text-slate-500">
          <tr>
            <th className="py-2">Variable</th>
            <th className="py-2">Score</th>
            <th className="py-2">Defective mean</th>
            <th className="py-2">Conforming mean</th>
          </tr>
        </thead>
        <tbody>
          {factors.map((f) => (
            <tr key={f.variable} className="border-t border-slate-100">
              <td className="py-2 font-medium text-slate-800">{f.variable}</td>
              <td className="py-2">{f.score}</td>
              <td className="py-2">{f.defective_mean}</td>
              <td className="py-2">{f.conforming_mean}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <p className="mt-2 text-xs text-slate-500">
        Association only, not proof of causation.
      </p>
    </div>
  )
}

export default function Results({ results }) {
  const kpis = results.calculate_quality_metrics
  const factors = results.find_defect_factors?.top_factors

  const hasKpis = kpis && !kpis.error
  const hasFactors = factors && factors.length > 0

  if (!hasKpis && !hasFactors) {
    return (
      <p className="text-sm text-slate-500">
        Ask a question about your data: the numbers will appear here.
      </p>
    )
  }

  return (
    <div>
      {hasKpis && (
        <>
          <h2 className="mb-3 text-sm font-semibold text-slate-700">Quality KPIs</h2>
          <div className="grid grid-cols-2 gap-3">
            <KpiCard label="Total products" value={kpis.total} />
            <KpiCard label="Conforming" value={kpis.conforming} />
            <KpiCard label="Defective" value={kpis.defective} />
            <KpiCard label="Defect rate" value={`${kpis.defect_rate_pct} %`} />
          </div>
        </>
      )}
      {hasFactors && <FactorsTable factors={factors} />}
    </div>
  )
}