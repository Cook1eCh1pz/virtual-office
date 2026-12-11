import React, { useState } from 'react';
import { View, Text, StyleSheet, ScrollView, Pressable } from 'react-native';
import { router } from 'expo-router';
import { Colors, Font, Spacing, Radius, Shadow } from '@/constants/design';
import { Button } from '@/components/ui/Button';

const ROLES = [
  { id: 'caretaker', emoji: '🤲', label: 'Caretaker', desc: 'You nurture, protect, and look after others' },
  { id: 'kitten', emoji: '🐱', label: 'Kitten', desc: 'You seek comfort, guidance, and affection' },
  { id: 'daddy', emoji: '👔', label: 'Daddy', desc: 'You provide structure, leadership, and care' },
  { id: 'mommy', emoji: '💝', label: 'Mommy', desc: 'You offer warmth, emotional safety, and devotion' },
  { id: 'pet', emoji: '🐾', label: 'Pet', desc: 'You thrive on loyalty, play, and being treasured' },
  { id: 'therapist', emoji: '🧠', label: 'Therapist', desc: 'You listen deeply and help others grow' },
  { id: 'mental_support', emoji: '🫂', label: 'Mental Support', desc: 'You need understanding, patience, and presence' },
  { id: 'custom', emoji: '✨', label: 'Something Else', desc: 'None of these fit — and that\'s okay' },
];

export default function RoleSelect() {
  const [selected, setSelected] = useState<string | null>(null);

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.content}>
      <Text style={styles.step}>Step 2 of 5</Text>
      <Text style={styles.title}>How do you relate?</Text>
      <Text style={styles.subtitle}>
        This is about relationship dynamics — how you naturally connect with others.
        Pick what feels most like you. This is permanent and central to your matching.
      </Text>

      <View style={styles.grid}>
        {ROLES.map((role) => (
          <Pressable
            key={role.id}
            style={[
              styles.roleCard,
              selected === role.id && styles.roleSelected,
            ]}
            onPress={() => setSelected(role.id)}
          >
            <Text style={styles.roleEmoji}>{role.emoji}</Text>
            <Text style={[
              styles.roleLabel,
              selected === role.id && styles.roleLabelSelected,
            ]}>{role.label}</Text>
            <Text style={styles.roleDesc}>{role.desc}</Text>
            {selected === role.id && (
              <View style={styles.checkmark}>
                <Text style={{ color: '#fff', fontSize: 12 }}>✓</Text>
              </View>
            )}
          </Pressable>
        ))}
      </View>

      <View style={styles.warning}>
        <Text style={styles.warningText}>
          ⚠️ Your role can't be changed after setup — it's the foundation of how we match you.
          Take a moment to choose what truly fits.
        </Text>
      </View>

      <Button
        title="Continue"
        onPress={() => router.push({ pathname: '/onboarding/profile', params: { role: selected } })}
        disabled={!selected}
        fullWidth
        style={{ marginTop: Spacing.lg }}
      />
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  content: { padding: Spacing.xl, paddingTop: Spacing['5xl'] },
  step: { fontSize: Font.sm, color: Colors.primary, fontWeight: Font.semibold, marginBottom: Spacing.sm },
  title: { fontSize: Font['2xl'], fontWeight: Font.bold, color: Colors.textPrimary },
  subtitle: { fontSize: Font.md, color: Colors.textSecondary, marginTop: Spacing.sm, lineHeight: 22, marginBottom: Spacing.xl },
  grid: { gap: Spacing.md },
  roleCard: {
    backgroundColor: Colors.bgCard,
    padding: Spacing.lg,
    borderRadius: Radius.xl,
    borderWidth: 1.5,
    borderColor: Colors.border,
    position: 'relative',
  },
  roleSelected: {
    borderColor: Colors.primary,
    backgroundColor: Colors.primaryGlow,
    ...Shadow.glow(Colors.primary),
  },
  roleEmoji: { fontSize: 28, marginBottom: Spacing.xs },
  roleLabel: { fontSize: Font.lg, fontWeight: Font.semibold, color: Colors.textPrimary },
  roleLabelSelected: { color: Colors.primaryLight },
  roleDesc: { fontSize: Font.sm, color: Colors.textMuted, marginTop: Spacing.xxs },
  checkmark: {
    position: 'absolute',
    top: Spacing.md,
    right: Spacing.md,
    width: 22,
    height: 22,
    borderRadius: 11,
    backgroundColor: Colors.primary,
    alignItems: 'center',
    justifyContent: 'center',
  },
  warning: {
    backgroundColor: 'rgba(251,191,36,0.08)',
    padding: Spacing.md,
    borderRadius: Radius.md,
    marginTop: Spacing.xl,
    borderWidth: 1,
    borderColor: 'rgba(251,191,36,0.15)',
  },
  warningText: { fontSize: Font.sm, color: Colors.secondary, lineHeight: 20 },
});
