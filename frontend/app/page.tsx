export default async function Page() {
  return (
    <div className="space-y-6">
      <section>
        <h2 className="text-xl font-semibold">Overview</h2>
        <p className="text-white/70 mt-2">
          End-to-end launchpad on Qubic. Backend at :8000, frontend at :3000.
        </p>
      </section>
      <section className="grid md:grid-cols-2 gap-4">
        <div className="rounded-lg border border-white/10 p-4">
          <h3 className="font-semibold mb-2">Health</h3>
          <pre className="text-sm text-white/80">Backend: /healthz</pre>
        </div>
        <div className="rounded-lg border border-white/10 p-4">
          <h3 className="font-semibold mb-2">Quick Links</h3>
          <ul className="list-disc list-inside text-sm text-white/80">
            <li><a className="underline" href="/projects">Projects</a></li>
          </ul>
        </div>
      </section>
    </div>
  )
}
