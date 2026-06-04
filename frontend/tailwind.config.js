/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{vue,js}'],
  theme: {
    extend: {
      colors: {
        ink: {
          black: '#2d2d2d',
          dark: '#595959',
          gray: '#8a8a8a',
          light: '#d4d4d4',
          wash1: 'rgba(45,45,45,0.05)',
          wash3: 'rgba(45,45,45,0.12)',
          wash5: 'rgba(45,45,45,0.25)',
        },
        rice: {
          DEFAULT: '#f5f0e8',
          light: '#faf7f2',
          dark: '#ede5d6',
        },
        seal: {
          red: '#c43a31',
          light: '#e8a098',
        },
        celadon: '#8ba888',
        indigo: '#4a6fa5',
      },
      fontFamily: {
        serif: ['"Cormorant Garamond"', '"Noto Serif SC"', 'Georgia', 'serif'],
        sans: ['Geist', 'Inter', 'system-ui', 'sans-serif'],
        calligraphy: ['"Ma Shan Zheng"', 'cursive'],
        mono: ['"JetBrains Mono"', 'monospace'],
      },
      maxWidth: {
        ink: '960px',
      },
    },
  },
  plugins: [],
}
