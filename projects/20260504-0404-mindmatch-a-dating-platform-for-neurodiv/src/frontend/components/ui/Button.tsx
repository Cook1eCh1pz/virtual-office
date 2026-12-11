import React from 'react';
import { Pressable, Text, StyleSheet, ViewStyle, ActivityIndicator } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
import { Colors, Font, Radius, Spacing, TAP_TARGET, Shadow } from '@/constants/design';

type Variant = 'primary' | 'secondary' | 'ghost' | 'danger' | 'calm';

interface Props {
  title: string;
  onPress: () => void;
  variant?: Variant;
  disabled?: boolean;
  loading?: boolean;
  style?: ViewStyle;
  fullWidth?: boolean;
  icon?: React.ReactNode;
}

export function Button({
  title, onPress, variant = 'primary', disabled, loading, style, fullWidth, icon,
}: Props) {
  const isPrimary = variant === 'primary';

  const inner = (
    <>
      {loading ? (
        <ActivityIndicator color={isPrimary ? Colors.textInverse : Colors.textPrimary} size="small" />
      ) : (
        <>
          {icon}
          <Text style={[
            styles.text,
            variant === 'ghost' && { color: Colors.primary },
            variant === 'danger' && { color: Colors.error },
            variant === 'calm' && { color: Colors.calm },
            variant === 'secondary' && { color: Colors.textPrimary },
            isPrimary && { color: '#fff' },
            icon ? { marginLeft: Spacing.sm } : undefined,
          ]}>
            {title}
          </Text>
        </>
      )}
    </>
  );

  if (isPrimary) {
    return (
      <Pressable
        onPress={onPress}
        disabled={disabled || loading}
        style={({ pressed }) => [
          styles.base,
          fullWidth && styles.fullWidth,
          (disabled || loading) && styles.disabled,
          pressed && { opacity: 0.85, transform: [{ scale: 0.98 }] },
          style,
        ]}
      >
        <LinearGradient
          colors={[Colors.primaryDark, Colors.primary]}
          start={{ x: 0, y: 0 }}
          end={{ x: 1, y: 1 }}
          style={[styles.gradient, Shadow.md]}
        >
          {inner}
        </LinearGradient>
      </Pressable>
    );
  }

  return (
    <Pressable
      onPress={onPress}
      disabled={disabled || loading}
      style={({ pressed }) => [
        styles.base,
        styles.flatButton,
        variant === 'secondary' && styles.secondaryBg,
        variant === 'ghost' && styles.ghostBg,
        variant === 'danger' && styles.dangerBg,
        variant === 'calm' && styles.calmBg,
        fullWidth && styles.fullWidth,
        (disabled || loading) && styles.disabled,
        pressed && { opacity: 0.85, transform: [{ scale: 0.98 }] },
        style,
      ]}
    >
      {inner}
    </Pressable>
  );
}

const styles = StyleSheet.create({
  base: {
    minHeight: TAP_TARGET,
    borderRadius: Radius.lg,
    overflow: 'hidden',
  },
  gradient: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    paddingHorizontal: Spacing.xl,
    paddingVertical: Spacing['lg'],
    minHeight: TAP_TARGET,
    borderRadius: Radius.lg,
  },
  flatButton: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    paddingHorizontal: Spacing.xl,
    paddingVertical: Spacing.lg,
  },
  secondaryBg: {
    backgroundColor: Colors.bgCard,
    borderWidth: 1,
    borderColor: Colors.border,
  },
  ghostBg: {
    backgroundColor: 'transparent',
  },
  dangerBg: {
    backgroundColor: 'rgba(248,113,113,0.1)',
    borderWidth: 1,
    borderColor: 'rgba(248,113,113,0.3)',
  },
  calmBg: {
    backgroundColor: Colors.calmSoft,
    borderWidth: 1,
    borderColor: Colors.calmMuted,
  },
  text: {
    fontSize: Font.md,
    fontWeight: Font.semibold,
  },
  fullWidth: {
    width: '100%',
  },
  disabled: {
    opacity: 0.4,
  },
});
