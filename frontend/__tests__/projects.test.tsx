import { render, screen, waitFor } from '@testing-library/react'
import Projects from '../app/projects/page'

beforeAll(() => {
  // point to a non-existing backend; fetch will return []
  process.env.NEXT_PUBLIC_API_BASE = 'http://127.0.0.1:59999'
})

test('renders empty state when no projects', async () => {
  const ui = await Projects()
  render(ui as any)
  await waitFor(() => {
    expect(screen.getByText(/No projects yet/i)).toBeInTheDocument()
  })
})
