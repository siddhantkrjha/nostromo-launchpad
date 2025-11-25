import type { Config } from tailwindcss

const config: Config = {
  content: [
    ./app/**/*.js,
    ./components/**/*.js
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
export default config
