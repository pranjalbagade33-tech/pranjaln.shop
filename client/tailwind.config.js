export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      fontFamily: {
        display: ['Inter', 'system-ui', 'sans-serif'],
        body: ['Inter', 'system-ui', 'sans-serif'],
      },
      boxShadow: {
        glow: '0 0 40px rgba(125, 100, 255, 0.18)',
        glass: '0 12px 50px rgba(0,0,0,0.25)',
      },
      backgroundImage: {
        'hero-gradient': 'radial-gradient(circle at top, rgba(96, 165, 250, 0.16), transparent 40%), radial-gradient(circle at 20% 20%, rgba(168, 85, 247, 0.18), transparent 25%), linear-gradient(180deg, #07080f 0%, #070b17 100%)',
      },
      colors: {
        surface: '#0b0f1f',
        surface2: '#111827',
        accent: '#8b5cf6',
        accentSoft: '#7c3aed',
      },
    },
  },
  plugins: [],
};
