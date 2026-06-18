export default {
  content: ['./index.html', './src/**/*.{vue,js}'],
  theme: {
    extend: {
      colors: { sptr: { 700: '#84B179', 500: '#A2CB8B', 300: '#C7EABB', 100: '#E8F5BD', dark: '#1B3A2D' } },
      fontFamily: { sans: ['Plus Jakarta Sans', 'sans-serif'], display: ['Playfair Display', 'serif'] },
      screens: { xs: '375px' }
    }
  },
  plugins: []
}
