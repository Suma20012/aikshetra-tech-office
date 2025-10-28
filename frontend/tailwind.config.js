/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        netflix: {
          black: '#141414',
          dark: '#181818',
          gray: '#2F2F2F',
          red: '#E50914',
          'red-dark': '#B81D24',
          text: '#FFFFFF'
        }
      },
      fontFamily: {
        sans: ['Helvetica Neue', 'Arial', 'sans-serif'],
      },
      backgroundImage: {
        'netflix-gradient': 'linear-gradient(to bottom, rgba(20,20,20,0.4) 0%, rgba(20,20,20,0.8) 60%, rgba(20,20,20,1) 100%)',
        'red-gradient': 'linear-gradient(135deg, #E50914 0%, #B81D24 100%)'
      },
      animation: {
        'fade-in': 'fadeIn 0.5s ease-in-out',
        'slide-up': 'slideUp 0.3s ease-out',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { transform: 'translateY(10px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
      }
    },
  },
  plugins: [],
}