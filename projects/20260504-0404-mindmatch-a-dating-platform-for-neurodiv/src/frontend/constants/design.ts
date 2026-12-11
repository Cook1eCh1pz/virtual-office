/**
 * MindMatch Design System
 *
 * Identity: "Twilight" — warm, safe, inviting.
 * Dark purple-black base with warm violet gradients and amber accents.
 * Designed for neurodivergent users: high contrast, large tap targets,
 * reduced visual noise, calming color temperature.
 */

export const Colors = {
  // Backgrounds — warm dark purple, never pure black
  bg: '#0c0a1a',
  bgElevated: '#150f2a',
  bgCard: '#1e1838',
  bgCardHover: '#271f45',
  bgInput: '#1a1430',
  bgOverlay: 'rgba(12, 10, 26, 0.85)',

  // Primary — warm violet spectrum
  primary: '#9374f0',
  primaryLight: '#b8a4f8',
  primaryMuted: '#6b5aad',
  primaryDark: '#5b3ec9',
  primaryGlow: 'rgba(147, 116, 240, 0.15)',

  // Secondary — soft amber/gold (warmth + trust)
  secondary: '#f0b254',
  secondaryLight: '#f7cc82',
  secondaryMuted: '#b8893f',

  // Accent — warm coral for love/match moments
  accent: '#ff6f7d',
  accentSoft: 'rgba(255, 111, 125, 0.15)',
  accentGlow: 'rgba(255, 111, 125, 0.25)',

  // Teal — calming, used for safety/wellness features
  calm: '#4fd1c5',
  calmSoft: 'rgba(79, 209, 197, 0.12)',
  calmMuted: '#38a89d',

  // Text
  textPrimary: '#f0ecf9',
  textSecondary: '#a99dc4',
  textMuted: '#6b5f85',
  textInverse: '#0c0a1a',

  // Status
  success: '#6ee7b7',
  warning: '#fbbf24',
  error: '#f87171',
  info: '#93c5fd',

  // Borders
  border: '#2a2245',
  borderLight: '#352d52',
  borderFocus: '#9374f0',

  // Gradient pairs
  gradientPrimary: ['#7c3aed', '#c084fc'] as const,
  gradientWarm: ['#f59e0b', '#fb923c'] as const,
  gradientLove: ['#f43f5e', '#fb7185'] as const,
  gradientCalm: ['#14b8a6', '#5eead4'] as const,
  gradientCard: ['#1e1838', '#150f2a'] as const,
} as const;

export const Spacing = {
  xxs: 2,
  xs: 4,
  sm: 8,
  md: 12,
  lg: 16,
  xl: 24,
  '2xl': 32,
  '3xl': 40,
  '4xl': 48,
  '5xl': 64,
} as const;

export const Radius = {
  sm: 8,
  md: 12,
  lg: 16,
  xl: 20,
  '2xl': 24,
  full: 999,
} as const;

export const Font = {
  // Sizes — generous for readability
  xs: 12,
  sm: 14,
  md: 16,
  lg: 18,
  xl: 22,
  '2xl': 28,
  '3xl': 34,
  '4xl': 42,
  display: 52,

  // Weights
  regular: '400' as const,
  medium: '500' as const,
  semibold: '600' as const,
  bold: '700' as const,
} as const;

export const Shadow = {
  sm: {
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.15,
    shadowRadius: 4,
    elevation: 2,
  },
  md: {
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 4 },
    shadowOpacity: 0.2,
    shadowRadius: 8,
    elevation: 4,
  },
  lg: {
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 8 },
    shadowOpacity: 0.25,
    shadowRadius: 16,
    elevation: 8,
  },
  glow: (color: string) => ({
    shadowColor: color,
    shadowOffset: { width: 0, height: 0 },
    shadowOpacity: 0.4,
    shadowRadius: 20,
    elevation: 8,
  }),
} as const;

// Minimum touch target size (44pt per Apple HIG, we go larger for ND users)
export const TAP_TARGET = 48;

// Animation durations (can be set to 0 via accessibility context)
export const Motion = {
  fast: 150,
  normal: 300,
  slow: 500,
} as const;
