/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        cartoon: {
          pink: '#FF6B9D',
          purple: '#C44AFF',
          blue: '#4A9EFF',
          green: '#4ADE80',
          yellow: '#FBBF24',
          orange: '#FB923C',
          bg: '#FFF8F0',
          card: '#FFFFFF',
          text: '#2D3436',
          'text-light': '#636E72',
        }
      },
      fontFamily: {
        cartoon: ['"ZCOOL KuaiLe"', '"Noto Sans SC"', 'sans-serif'],
      },
      borderRadius: {
        'cartoon': '16px',
      },
      animation: {
        'bounce-slow': 'bounce 2s infinite',
        'float': 'float 3s ease-in-out infinite',
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-10px)' },
        }
      }
    },
  },
  plugins: [],
}
