import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Nostromo Launchpad',
  description: 'Official launchpad for the Qubic Network',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="min-h-screen">
          <header className="border-b border-white/10">
            <div className="max-w-6xl mx-auto p-4 flex items-center justify-between">
              <h1 className="font-semibold">Nostromo Launchpad</h1>
              <nav className="space-x-4 text-sm">
                <a href="/" className="hover:text-[var(--accent)]">Dashboard</a>
                <a href="/projects" className="hover:text-[var(--accent)]">Projects</a>
              </nav>
            </div>
          </header>
          <main className="max-w-6xl mx-auto p-4">{children}</main>
        </div>
      </body>
    </html>
  )
}
