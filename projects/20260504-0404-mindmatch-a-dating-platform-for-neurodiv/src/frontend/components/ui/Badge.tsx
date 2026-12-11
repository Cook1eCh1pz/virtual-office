import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { Colors, Font, Radius, Spacing } from '@/constants/design';

type Variant = 'primary' | 'accent' | 'calm' | 'secondary' | 'warning';

interface Props {
  label: string;
  variant?: Variant;
  size?: 'sm' | 'md';
}

const variantColors: Record<Variant, { bg: string; text: string }> = {
  primary: { bg: Colors.primaryGlow, text: Colors.primaryLight },
  accent: { bg: Colors.accentSoft, text: Colors.accent },
  calm: { bg: Colors.calmSoft, text: Colors.calm },
  secondary: { bg: Colors.bgCard, text: Colors.textSecondary },
  warning: { bg: 'rgba(251,191,36,0.12)', text: Colors.warning },
};

export function Badge({ label, variant = 'primary', size = 'sm' }: Props) {
  const c = variantColors[variant];
  return (
    <View style={[
      styles.badge,
      { backgroundColor: c.bg },
      size === 'md' && styles.md,
    ]}>
      <Text style={[
        styles.text,
        { color: c.text },
        size === 'md' && styles.mdText,
      ]}>{label}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  badge: {
    paddingHorizontal: Spacing.sm,
    paddingVertical: Spacing.xxs,
    borderRadius: Radius.full,
    alignSelf: 'flex-start',
  },
  md: {
    paddingHorizontal: Spacing.md,
    paddingVertical: Spacing.xs,
  },
  text: {
    fontSize: Font.xs,
    fontWeight: Font.semibold,
  },
  mdText: {
    fontSize: Font.sm,
  },
});
