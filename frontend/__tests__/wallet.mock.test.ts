import { render } from '@testing-library/react'

test('wallet mock connect', () => {
  const connect = jest.fn(() => ({ address: '0xabc', connected: true }))
  const res = connect()
  expect(res.connected).toBe(true)
  expect(res.address).toBe('0xabc')
})
