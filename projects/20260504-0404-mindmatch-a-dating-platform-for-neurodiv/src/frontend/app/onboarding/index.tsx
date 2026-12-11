import React from 'react';
import { View, Text, StyleSheet, ScrollView } from 'react-native';
import { router } from 'expo-router';
import { LinearGradient } from 'expo-linear-gradient';
import { Colors, Font, Spacing, Radius } from '@/constants/design';
import { Button } from '@/components/ui/Button';

export default function OnboardingIntro() {
  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.content}>
      <View style={styles.header}>
        <Text style={styles.step}>Step 1 of 5</Text>
        <Text style={styles.title}>Let's set up your space</Text>
        <Text style={styles.body}>
          We'll walk you through a few steps to build your profile. This isn't a typical dating app —
          we're designed for neurodivergent minds, so everything here is built with you in mind.
        </Text>
      </View>

      <View style={styles.cards}>
        <InfoCard
          emoji="🎭"
          title="Choose your role"
          desc="How you naturally relate in relationships — caretaker, kitten, daddy, or something else entirely."
        />
        <InfoCard
          emoji="🧬"
          title="Share your neurotype"
          desc="Completely optional. Only shown to matches. Helps us find people who truly get you."
        />
        <InfoCard
          emoji="🧠"
          title="MBTI assessment"
          desc="16 quick questions. We use this alongside your role for smarter matching."
        />
        <InfoCard
          emoji="📸"
          title="Photos"
          desc="Hidden until you match. You control what's visible and when."
        />
      </View>

      <View style={styles.notice}>
        <Text style={styles.noticeText}>
          💜 Everything here is private by default. You're in control of what others see.
          No judgment, no pressure, no rush.
        </Text>
      </View>

      <Button
        title="Let's begin"
        onPress={() => router.push('/onboarding/role')}
        fullWidth
        style={{ marginTop: Spacing.xl }}
      />
    </ScrollView>
  );
}

function InfoCard({ emoji, title, desc }: { emoji: string; title: string; desc: string }) {
  return (
    <View style={styles.card}>
      <Text style={styles.cardEmoji}>{emoji}</Text>
      <View style={{ flex: 1 }}>
        <Text style={styles.cardTitle}>{title}</Text>
        <Text style={styles.cardDesc}>{desc}</Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  content: { padding: Spacing.xl, paddingTop: Spacing['5xl'] },
  header: { marginBottom: Spacing['2xl'] },
  step: { fontSize: Font.sm, color: Colors.primary, fontWeight: Font.semibold, marginBottom: Spacing.sm },
  title: { fontSize: Font['2xl'], fontWeight: Font.bold, color: Colors.textPrimary },
  body: { fontSize: Font.md, color: Colors.textSecondary, marginTop: Spacing.md, lineHeight: 24 },
  cards: { gap: Spacing.md },
  card: {
    flexDirection: 'row',
    alignItems: 'flex-start',
    backgroundColor: Colors.bgCard,
    padding: Spacing.lg,
    borderRadius: Radius.lg,
    borderWidth: 1,
    borderColor: Colors.border,
  },
  cardEmoji: { fontSize: 28, marginRight: Spacing.md, marginTop: 2 },
  cardTitle: { fontSize: Font.md, fontWeight: Font.semibold, color: Colors.textPrimary },
  cardDesc: { fontSize: Font.sm, color: Colors.textMuted, marginTop: Spacing.xxs, lineHeight: 20 },
  notice: {
    backgroundColor: Colors.primaryGlow,
    padding: Spacing.lg,
    borderRadius: Radius.lg,
    marginTop: Spacing.xl,
    borderWidth: 1,
    borderColor: 'rgba(147, 116, 240, 0.08)',
  },
  noticeText: { fontSize: Font.sm, color: Colors.textSecondary, lineHeight: 20 },
});
