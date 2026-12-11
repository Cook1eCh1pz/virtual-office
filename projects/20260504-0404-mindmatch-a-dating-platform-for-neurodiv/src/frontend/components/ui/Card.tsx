import React from 'react';
import { View, StyleSheet, ViewStyle, Pressable } from 'react-native';
import { Colors, Radius, Spacing, Shadow } from '@/constants/design';

interface Props {
  children: React.ReactNode;
  style?: ViewStyle;
  onPress?: () => void;
  variant?: 'default' | 'elevated' | 'glow';
  glowColor?: string;
}

export function Card({ children, style, onPress, variant = 'default', glowColor }: Props) {
  const cardStyle = [
    styles.card,
    variant === 'elevated' && [styles.elevated, Shadow.md],
    variant === 'glow' && [styles.elevated, Shadow.glow(glowColor || Colors.primary)],
    style,
  ];

  if (onPress) {
    return (
      <Pressable
        onPress={onPress}
        style={({ pressed }) => [...cardStyle, pressed && { opacity: 0.9, transform: [{ scale: 0.985 }] }]}
      >
        {children}
      </Pressable>
    );
  }

  return <View style={cardStyle}>{children}</View>;
}

const styles = StyleSheet.create({
  card: {
    backgroundColor: Colors.bgCard,
    borderRadius: Radius.xl,
    padding: Spacing.xl,
    borderWidth: 1,
    borderColor: Colors.border,
  },
  elevated: {
    backgroundColor: Colors.bgCardHover,
    borderColor: Colors.borderLight,
  },
});
