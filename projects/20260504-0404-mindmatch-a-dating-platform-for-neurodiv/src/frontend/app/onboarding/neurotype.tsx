import React from 'react';
import { View, Text, StyleSheet, ScrollView } from 'react-native';
import { router } from 'expo-router';
import { Colors, Font, Spacing, Radius } from '@/constants/design';
import { Button } from '@/components/ui/Button';

export default function NeurotypePage() {
  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.content}>
      <Text style={styles.step}>Step 4 of 5</Text>
      <Text style={styles.title}>Personality Quiz</Text>
      <Text style={styles.body}>
        Next up: a 16-question MBTI assessment. It takes about 3 minutes.
        Answer honestly — there are no right or wrong answers.
      </Text>

      <View style={styles.infoBox}>
        <Text style={styles.infoTitle}>How we use this</Text>
        <View style={styles.infoRow}>
          <Text style={styles.infoEmoji}>🧩</Text>
          <Text style={styles.infoText}>
            Your MBTI type counts for 20% of your compatibility score
          </Text>
        </View>
        <View style={styles.infoRow}>
          <Text style={styles.infoEmoji}>💬</Text>
          <Text style={styles.infoText}>
            We suggest conversation starters based on type pairings
          </Text>
        </View>
        <View style={styles.infoRow}>
          <Text style={styles.infoEmoji}>👁️</Text>
          <Text style={styles.infoText}>
            Your type is visible on your profile to matches only
          </Text>
        </View>
      </View>

      <Button
        title="Start the quiz"
        onPress={() => router.push('/onboarding/mbti')}
        fullWidth
        style={{ marginTop: Spacing.xl }}
      />
      <Button
        title="Skip for now"
        onPress={() => router.push('/onboarding/photos')}
        variant="ghost"
        fullWidth
        style={{ marginTop: Spacing.sm }}
      />
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  content: { padding: Spacing.xl, paddingTop: Spacing['5xl'] },
  step: { fontSize: Font.sm, color: Colors.primary, fontWeight: Font.semibold, marginBottom: Spacing.sm },
  title: { fontSize: Font['2xl'], fontWeight: Font.bold, color: Colors.textPrimary },
  body: { fontSize: Font.md, color: Colors.textSecondary, marginTop: Spacing.md, lineHeight: 24, marginBottom: Spacing.xl },
  infoBox: {
    backgroundColor: Colors.bgCard, padding: Spacing.xl, borderRadius: Radius.xl,
    borderWidth: 1, borderColor: Colors.border,
  },
  infoTitle: { fontSize: Font.md, fontWeight: Font.semibold, color: Colors.textPrimary, marginBottom: Spacing.lg },
  infoRow: { flexDirection: 'row', alignItems: 'flex-start', marginBottom: Spacing.md },
  infoEmoji: { fontSize: 20, marginRight: Spacing.md },
  infoText: { flex: 1, fontSize: Font.sm, color: Colors.textSecondary, lineHeight: 20 },
});
