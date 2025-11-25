async function fetchProjects() {
  try {
    const res = await fetch(process.env.NEXT_PUBLIC_API_BASE || 'http://localhost:8000/api/projects/', {
      cache: 'no-store'
    })
    if (!res.ok) return []
    return res.json()
  } catch {
    return []
  }
}

export default async function ProjectsPage() {
  const projects = await fetchProjects()
  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold">Projects</h2>
      <div className="grid gap-3">
        {projects.length === 0 && <p className="text-white/60">No projects yet.</p>}
        {projects.map((p: any) => (
          <div key={p.id} className="border border-white/10 rounded p-3">
            <div className="flex items-center justify-between">
              <div>
                <div className="font-semibold">{p.name}</div>
                <div className="text-xs text-white/60">{p.description || '—'}</div>
              </div>
              <div className="text-xs px-2 py-1 rounded bg-white/10">{p.state}</div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
