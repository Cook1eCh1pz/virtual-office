import React from 'react';
import { View, Text, StyleSheet, Dimensions } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
import { router } from 'expo-router';
import { Colors, Font, Spacing, Radius } from '@/constants/design';
import { Button } from '@/components/ui/Button';

const { height } = Dimensions.get('window');

export default function Welcome() {
  return (
    <LinearGradient
      colors={['#0c0a1a', '#1a1040', '#0c0a1a']}
      locations={[0, 0.5, 1]}
      style={styles.container}
    >
      {/* Decorative orbs */}
      <View style={[styles.orb, styles.orbPrimary]} />
      <View style={[styles.orb, styles.orbAccent]} />
      <View style={[styles.orb, styles.orbCalm]} />

      <View style={styles.content}>
        <View style={styles.logoContainer}>
          <View style={styles.logoMark}>
            <Text style={styles.logoEmoji}>{'🧠'}</Text>
          </View>
          <Text style={styles.logoText}>MindMatch</Text>
          <Text style={styles.tagline}>
            Where neurodivergent minds{'\n'}find their people
          </Text>
        </View>

        <View style={styles.features}>
          <FeatureRow icon="🎭" text="Roles that match how you relate" />
          <FeatureRow icon="🧩" text="MBTI-powered compatibility" />
          <FeatureRow icon="🫂" text="Built for brains like yours" />
          <FeatureRow icon="🔒" text="Safe, private, judgment-free" />
        </View>

        <View style={styles.actions}>
          <Button
            title="Create Account"
            onPress={() => router.push('/register')}
            fullWidth
          />
          <Button
            title="I already have an account"
            onPress={() => router.push('/login')}
            variant="ghost"
            fullWidth
            style={{ marginTop: Spacing.sm }}
          />
        </View>
      </View>
    </LinearGradient>
  );
}

function FeatureRow({ icon, text }: { icon: string; text: string }) {
  return (
    <View style={styles.featureRow}>
      <Text style={styles.featureIcon}>{icon}</Text>
      <Text style={styles.featureText}>{text}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  // Blurred background orbs for depth
  orb: {
    position: 'absolute',
    borderRadius: 999,
    opacity: 0.12,
  },
  orbPrimary: {
    width: 300,
    height: 300,
    backgroundColor: Colors.primary,
    top: height * 0.05,
    left: -80,
  },
  orbAccent: {
    width: 200,
    height: 200,
    backgroundColor: Colors.accent,
    top: height * 0.2,
    right: -60,
  },
  orbCalm: {
    width: 250,
    height: 250,
    backgroundColor: Colors.calm,
    bottom: height * 0.15,
    left: -50,
    opacity: 0.06,
  },
  content: {
    flex: 1,
    justifyContent: 'space-between',
    paddingHorizontal: Spacing.xl,
    paddingTop: height * 0.12,
    paddingBottom: Spacing['4xl'],
  },
  logoContainer: {
    alignItems: 'center',
  },
  logoMark: {
    width: 80,
    height: 80,
    borderRadius: 24,
    backgroundColor: Colors.primaryGlow,
    borderWidth: 1,
    borderColor: Colors.primaryMuted,
    alignItems: 'center',
    justifyContent: 'center',
    marginBottom: Spacing.lg,
  },
  logoEmoji: {
    fontSize: 40,
  },
  logoText: {
    fontSize: Font['4xl'],
    fontWeight: Font.bold,
    color: Colors.textPrimary,
    letterSpacing: -1,
  },
  tagline: {
    fontSize: Font.lg,
    color: Colors.textSecondary,
    textAlign: 'center',
    marginTop: Spacing.sm,
    lineHeight: 26,
  },
  features: {
    gap: Spacing.lg,
  },
  featureRow: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: Colors.primaryGlow,
    paddingVertical: Spacing.md,
    paddingHorizontal: Spacing.lg,
    borderRadius: Radius.lg,
    borderWidth: 1,
    borderColor: 'rgba(147, 116, 240, 0.08)',
  },
  featureIcon: {
    fontSize: 22,
    marginRight: Spacing.md,
  },
  featureText: {
    fontSize: Font.md,
    color: Colors.textPrimary,
    fontWeight: Font.medium,
  },
  actions: {
    gap: Spacing.sm,
  },
});
