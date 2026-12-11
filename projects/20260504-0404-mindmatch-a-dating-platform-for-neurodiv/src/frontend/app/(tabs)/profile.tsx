import React, { useState } from 'react';
import { View, Text, StyleSheet, ScrollView, Pressable, Switch, Alert } from 'react-native';
import { router } from 'expo-router';
import { Ionicons } from '@expo/vector-icons';
import { LinearGradient } from 'expo-linear-gradient';
import { Colors, Font, Spacing, Radius, Shadow } from '@/constants/design';
import { Card } from '@/components/ui/Card';
import { Badge } from '@/components/ui/Badge';
import { Button } from '@/components/ui/Button';
import { useAuthStore } from '@/stores/authStore';
import { useAccessibilityStore } from '@/stores/accessibilityStore';

const ROLE_EMOJI: Record<string, string> = {
  caretaker: '🤲', kitten: '🐱', daddy: '👔', mommy: '💝',
  pet: '🐾', therapist: '🧠', mental_support: '🫂', custom: '✨',
};

export default function ProfileTab() {
  const { profile, user, logout } = useAuthStore();
  const { reduceMotion, largeText, highContrast, toggleReduceMotion, toggleLargeText, toggleHighContrast } = useAccessibilityStore();

  const handleLogout = () => {
    Alert.alert('Sign out', 'Are you sure?', [
      { text: 'Cancel', style: 'cancel' },
      { text: 'Sign out', style: 'destructive', onPress: () => { logout(); router.replace('/welcome'); } },
    ]);
  };

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.content}>
      {/* Profile header */}
      <View style={styles.headerSection}>
        <View style={[styles.avatar, Shadow.glow(Colors.primary)]}>
          <Text style={styles.avatarEmoji}>{ROLE_EMOJI[profile?.role || 'custom'] || '✨'}</Text>
        </View>
        <Text style={styles.roleName}>{(profile?.role || 'Your role').replace('_', ' ')}</Text>
        <View style={styles.metaRow}>
          {profile?.age && <Badge label={`${profile.age}`} variant="secondary" />}
          {profile?.location && <Badge label={profile.location} variant="secondary" />}
          {profile?.mbtiType && <Badge label={profile.mbtiType} variant="primary" size="md" />}
        </View>
      </View>

      {/* Bio */}
      {profile?.bio && (
        <Card style={styles.bioCard}>
          <Text style={styles.bioText}>{profile.bio}</Text>
        </Card>
      )}

      {/* Quick actions */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Your profile</Text>
        <ActionRow icon="camera-outline" label="Photos" onPress={() => router.push('/onboarding/photos')} />
        <ActionRow icon="brain-outline" label="Retake MBTI Quiz" onPress={() => router.push('/onboarding/mbti')} />
        <ActionRow icon="heart-circle-outline" label="Edit interests" onPress={() => Alert.alert('Coming soon', 'Interest editing will be available in a future update.')} />
      </View>

      {/* Accessibility — ND-optimized UX controls from research */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Accessibility</Text>
        <Text style={styles.sectionHint}>Customize for your comfort — these are designed for neurodivergent users.</Text>
        <ToggleRow
          icon="flash-off-outline"
          label="Reduce motion"
          desc="Minimizes animations throughout the app"
          value={reduceMotion}
          onToggle={toggleReduceMotion}
        />
        <ToggleRow
          icon="text-outline"
          label="Larger text"
          desc="Increases text size across the app"
          value={largeText}
          onToggle={toggleLargeText}
        />
        <ToggleRow
          icon="contrast-outline"
          label="High contrast"
          desc="Increases borders and text contrast"
          value={highContrast}
          onToggle={toggleHighContrast}
        />
      </View>

      {/* Account */}
      <View style={styles.section}>
        <Text style={styles.sectionTitle}>Account</Text>
        <ActionRow icon="mail-outline" label={user?.email || 'Email'} />
        <ActionRow icon="shield-outline" label="Privacy & Safety" />
        <ActionRow icon="flag-outline" label="Report a problem" />
      </View>

      <Button
        title="Sign out"
        onPress={handleLogout}
        variant="danger"
        fullWidth
        style={{ marginTop: Spacing.xl }}
      />

      <Text style={styles.version}>MindMatch v1.0.0</Text>
    </ScrollView>
  );
}

function ActionRow({ icon, label, onPress }: { icon: string; label: string; onPress?: () => void }) {
  return (
    <Pressable
      style={({ pressed }) => [styles.actionRow, pressed && { backgroundColor: Colors.bgCardHover }]}
      onPress={onPress}
    >
      <Ionicons name={icon as any} size={20} color={Colors.textMuted} />
      <Text style={styles.actionLabel}>{label}</Text>
      <Ionicons name="chevron-forward" size={18} color={Colors.textMuted} />
    </Pressable>
  );
}

function ToggleRow({ icon, label, desc, value, onToggle }: {
  icon: string; label: string; desc: string; value: boolean; onToggle: () => void;
}) {
  return (
    <View style={styles.toggleRow}>
      <Ionicons name={icon as any} size={20} color={Colors.textMuted} />
      <View style={{ flex: 1, marginHorizontal: Spacing.md }}>
        <Text style={styles.actionLabel}>{label}</Text>
        <Text style={styles.toggleDesc}>{desc}</Text>
      </View>
      <Switch
        value={value}
        onValueChange={onToggle}
        trackColor={{ false: Colors.bgInput, true: Colors.primaryMuted }}
        thumbColor={value ? Colors.primary : Colors.textMuted}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  content: { padding: Spacing.xl, paddingTop: Spacing['5xl'], paddingBottom: Spacing['5xl'] },

  headerSection: { alignItems: 'center', marginBottom: Spacing['2xl'] },
  avatar: {
    width: 88, height: 88, borderRadius: 44, backgroundColor: Colors.primaryGlow,
    borderWidth: 2, borderColor: Colors.primary,
    alignItems: 'center', justifyContent: 'center', marginBottom: Spacing.md,
  },
  avatarEmoji: { fontSize: 42 },
  roleName: { fontSize: Font.xl, fontWeight: Font.bold, color: Colors.textPrimary, textTransform: 'capitalize' },
  metaRow: { flexDirection: 'row', gap: Spacing.sm, marginTop: Spacing.sm },

  bioCard: { marginBottom: Spacing.xl },
  bioText: { fontSize: Font.md, color: Colors.textSecondary, lineHeight: 22 },

  section: { marginBottom: Spacing.xl },
  sectionTitle: { fontSize: Font.md, fontWeight: Font.semibold, color: Colors.textPrimary, marginBottom: Spacing.sm },
  sectionHint: { fontSize: Font.sm, color: Colors.textMuted, marginBottom: Spacing.md, lineHeight: 20 },

  actionRow: {
    flexDirection: 'row', alignItems: 'center', gap: Spacing.md,
    paddingVertical: Spacing.md, paddingHorizontal: Spacing.md, borderRadius: Radius.md,
  },
  actionLabel: { flex: 1, fontSize: Font.md, color: Colors.textPrimary },

  toggleRow: {
    flexDirection: 'row', alignItems: 'center',
    paddingVertical: Spacing.md, paddingHorizontal: Spacing.md,
  },
  toggleDesc: { fontSize: Font.xs, color: Colors.textMuted, marginTop: 2 },

  version: { textAlign: 'center', color: Colors.textMuted, fontSize: Font.xs, marginTop: Spacing['2xl'] },
});
