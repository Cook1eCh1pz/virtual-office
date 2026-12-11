import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, FlatList, Pressable, ActivityIndicator } from 'react-native';
import { router } from 'expo-router';
import { Ionicons } from '@expo/vector-icons';
import { Colors, Font, Spacing, Radius } from '@/constants/design';
import { api } from '@/services/api';

interface Conversation {
  partnerId: string;
  partnerRole?: string;
  lastMessage: string;
  lastMessageAt: string;
  unreadCount: number;
}

const ROLE_EMOJI: Record<string, string> = {
  caretaker: '🤲', kitten: '🐱', daddy: '👔', mommy: '💝',
  pet: '🐾', therapist: '🧠', mental_support: '🫂', custom: '✨',
};

export default function Messages() {
  const [convos, setConvos] = useState<Conversation[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get<{ data: { conversations: Conversation[] } }>('/messages/conversations')
      .then((res) => setConvos(res.conversations || []))
      .catch(() => {})
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <View style={styles.centered}>
        <ActivityIndicator size="large" color={Colors.primary} />
      </View>
    );
  }

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Messages</Text>
      </View>

      {convos.length === 0 ? (
        <View style={styles.empty}>
          <Text style={{ fontSize: 48, marginBottom: Spacing.lg }}>💬</Text>
          <Text style={styles.emptyTitle}>No conversations yet</Text>
          <Text style={styles.emptyBody}>
            Start a conversation with someone you've matched with — or anyone, really.
            You don't need a mutual swipe to message here.
          </Text>
        </View>
      ) : (
        <FlatList
          data={convos}
          keyExtractor={(item) => item.partnerId}
          contentContainerStyle={{ padding: Spacing.xl, gap: Spacing.sm }}
          renderItem={({ item }) => (
            <Pressable
              style={({ pressed }) => [
                styles.convoCard,
                pressed && { backgroundColor: Colors.bgCardHover },
              ]}
              onPress={() => router.push({ pathname: '/chat', params: { userId: item.partnerId } })}
            >
              <View style={styles.avatar}>
                <Text style={styles.avatarEmoji}>
                  {ROLE_EMOJI[item.partnerRole || ''] || '💬'}
                </Text>
              </View>
              <View style={styles.convoInfo}>
                <Text style={styles.convoRole} numberOfLines={1}>
                  {(item.partnerRole || 'Someone').replace('_', ' ')}
                </Text>
                <Text style={styles.lastMsg} numberOfLines={1}>{item.lastMessage}</Text>
              </View>
              {item.unreadCount > 0 && (
                <View style={styles.unreadBadge}>
                  <Text style={styles.unreadText}>{item.unreadCount}</Text>
                </View>
              )}
            </Pressable>
          )}
        />
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  centered: { flex: 1, backgroundColor: Colors.bg, alignItems: 'center', justifyContent: 'center' },
  header: {
    paddingHorizontal: Spacing.xl, paddingTop: Spacing['5xl'], paddingBottom: Spacing.lg,
  },
  title: { fontSize: Font['2xl'], fontWeight: Font.bold, color: Colors.textPrimary },
  empty: { flex: 1, alignItems: 'center', justifyContent: 'center', padding: Spacing.xl },
  emptyTitle: { fontSize: Font.xl, fontWeight: Font.bold, color: Colors.textPrimary },
  emptyBody: { fontSize: Font.md, color: Colors.textMuted, marginTop: Spacing.sm, textAlign: 'center', lineHeight: 22 },
  convoCard: {
    flexDirection: 'row', alignItems: 'center', backgroundColor: Colors.bgCard,
    padding: Spacing.lg, borderRadius: Radius.xl, borderWidth: 1, borderColor: Colors.border,
  },
  avatar: {
    width: 48, height: 48, borderRadius: 24, backgroundColor: Colors.bgElevated,
    alignItems: 'center', justifyContent: 'center', marginRight: Spacing.md,
  },
  avatarEmoji: { fontSize: 24 },
  convoInfo: { flex: 1 },
  convoRole: { fontSize: Font.md, fontWeight: Font.semibold, color: Colors.textPrimary, textTransform: 'capitalize' },
  lastMsg: { fontSize: Font.sm, color: Colors.textMuted, marginTop: Spacing.xxs },
  unreadBadge: {
    width: 24, height: 24, borderRadius: 12, backgroundColor: Colors.accent,
    alignItems: 'center', justifyContent: 'center',
  },
  unreadText: { fontSize: Font.xs, fontWeight: Font.bold, color: '#fff' },
});
