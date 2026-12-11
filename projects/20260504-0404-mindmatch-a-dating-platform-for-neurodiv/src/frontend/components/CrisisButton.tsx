import React, { useState } from 'react';
import { View, Text, StyleSheet, Pressable, Linking, Modal } from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import { Colors, Font, Radius, Spacing, Shadow, TAP_TARGET } from '@/constants/design';

const RESOURCES = [
  { label: 'Crisis Text Line', action: 'sms:741741', desc: 'Text HOME to 741741', icon: 'chatbubble-ellipses' as const },
  { label: 'Suicide & Crisis Lifeline', action: 'tel:988', desc: 'Call or text 988', icon: 'call' as const },
  { label: 'SAMHSA Helpline', action: 'tel:18006624357', desc: '1-800-662-4357', icon: 'medkit' as const },
  { label: 'Trans Lifeline', action: 'tel:18775658860', desc: '1-877-565-8860', icon: 'heart' as const },
];

export function CrisisButton() {
  const [open, setOpen] = useState(false);

  return (
    <>
      <Pressable
        style={({ pressed }) => [
          styles.fab,
          pressed && { opacity: 0.85, transform: [{ scale: 0.92 }] },
        ]}
        onPress={() => setOpen(true)}
        accessibilityLabel="Crisis and mental health resources"
        accessibilityRole="button"
      >
        <Ionicons name="heart-circle" size={26} color={Colors.calm} />
      </Pressable>

      <Modal visible={open} transparent animationType="fade" onRequestClose={() => setOpen(false)}>
        <Pressable style={styles.overlay} onPress={() => setOpen(false)}>
          <View style={styles.sheet} onStartShouldSetResponder={() => true}>
            <View style={styles.handle} />
            <Text style={styles.title}>You're not alone</Text>
            <Text style={styles.subtitle}>
              If you're in crisis or need support, these resources are here for you — 24/7, free, confidential.
            </Text>

            {RESOURCES.map((r) => (
              <Pressable
                key={r.label}
                style={({ pressed }) => [styles.resourceRow, pressed && { backgroundColor: Colors.calmSoft }]}
                onPress={() => Linking.openURL(r.action)}
              >
                <View style={styles.resourceIcon}>
                  <Ionicons name={r.icon} size={22} color={Colors.calm} />
                </View>
                <View style={{ flex: 1 }}>
                  <Text style={styles.resourceLabel}>{r.label}</Text>
                  <Text style={styles.resourceDesc}>{r.desc}</Text>
                </View>
                <Ionicons name="chevron-forward" size={18} color={Colors.textMuted} />
              </Pressable>
            ))}

            <Pressable style={styles.closeBtn} onPress={() => setOpen(false)}>
              <Text style={styles.closeBtnText}>Close</Text>
            </Pressable>
          </View>
        </Pressable>
      </Modal>
    </>
  );
}

const styles = StyleSheet.create({
  fab: {
    position: 'absolute',
    bottom: 100,
    right: 20,
    width: 52,
    height: 52,
    borderRadius: 26,
    backgroundColor: Colors.bgCard,
    borderWidth: 1.5,
    borderColor: Colors.calmMuted,
    alignItems: 'center',
    justifyContent: 'center',
    ...Shadow.md,
    zIndex: 100,
  },
  overlay: {
    flex: 1,
    backgroundColor: Colors.bgOverlay,
    justifyContent: 'flex-end',
  },
  sheet: {
    backgroundColor: Colors.bgElevated,
    borderTopLeftRadius: Radius['2xl'],
    borderTopRightRadius: Radius['2xl'],
    padding: Spacing.xl,
    paddingBottom: Spacing['4xl'],
    borderTopWidth: 1,
    borderColor: Colors.calmMuted,
  },
  handle: {
    width: 40,
    height: 4,
    borderRadius: 2,
    backgroundColor: Colors.textMuted,
    alignSelf: 'center',
    marginBottom: Spacing.xl,
  },
  title: {
    fontSize: Font.xl,
    fontWeight: Font.bold,
    color: Colors.calm,
    marginBottom: Spacing.sm,
  },
  subtitle: {
    fontSize: Font.sm,
    color: Colors.textSecondary,
    lineHeight: 20,
    marginBottom: Spacing.xl,
  },
  resourceRow: {
    flexDirection: 'row',
    alignItems: 'center',
    paddingVertical: Spacing.md,
    paddingHorizontal: Spacing.md,
    borderRadius: Radius.lg,
    marginBottom: Spacing.sm,
  },
  resourceIcon: {
    width: 40,
    height: 40,
    borderRadius: 20,
    backgroundColor: Colors.calmSoft,
    alignItems: 'center',
    justifyContent: 'center',
    marginRight: Spacing.md,
  },
  resourceLabel: {
    fontSize: Font.md,
    fontWeight: Font.semibold,
    color: Colors.textPrimary,
  },
  resourceDesc: {
    fontSize: Font.sm,
    color: Colors.textMuted,
  },
  closeBtn: {
    marginTop: Spacing.xl,
    alignItems: 'center',
    paddingVertical: Spacing.md,
  },
  closeBtnText: {
    fontSize: Font.md,
    color: Colors.textMuted,
    fontWeight: Font.medium,
  },
});
