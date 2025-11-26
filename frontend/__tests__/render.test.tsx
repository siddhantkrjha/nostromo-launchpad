import { render, screen } from '@testing-library/react'
import Home from '../app/page'

test('renders overview', async () => {
  const ui = await Home()
  render(ui as any)
  expect(screen.getByText(/Overview/)).toBeInTheDocument()
})
