import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, FlatList, Image, Pressable, ActivityIndicator } from 'react-native';
import { router } from 'expo-router';
import { Ionicons } from '@expo/vector-icons';
import { Colors, Font, Spacing, Radius, Shadow } from '@/constants/design';
import { Badge } from '@/components/ui/Badge';
import { api } from '@/services/api';

interface MatchProfile {
  userId: string;
  profile: {
    role: string;
    age: number;
    bio: string;
    location: string;
    mbtiType?: string;
  };
  photos: { url: string }[];
  matchedAt: string;
}

const ROLE_EMOJI: Record<string, string> = {
  caretaker: '🤲', kitten: '🐱', daddy: '👔', mommy: '💝',
  pet: '🐾', therapist: '🧠', mental_support: '🫂', custom: '✨',
};

export default function Matches() {
  const [matches, setMatches] = useState<MatchProfile[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get<{ data: { matches: MatchProfile[] } }>('/swipes/matches')
      .then((res) => setMatches(res.matches || []))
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
        <Text style={styles.title}>Matches</Text>
        <Badge label={`${matches.length}`} variant="accent" size="md" />
      </View>

      {matches.length === 0 ? (
        <View style={styles.empty}>
          <Text style={{ fontSize: 48, marginBottom: Spacing.lg }}>💜</Text>
          <Text style={styles.emptyTitle}>No matches yet</Text>
          <Text style={styles.emptyBody}>
            Keep discovering — your person is out there.
          </Text>
        </View>
      ) : (
        <FlatList
          data={matches}
          keyExtractor={(item) => item.userId}
          contentContainerStyle={{ padding: Spacing.xl, gap: Spacing.md }}
          renderItem={({ item }) => (
            <Pressable
              style={({ pressed }) => [
                styles.matchCard,
                pressed && { backgroundColor: Colors.bgCardHover },
              ]}
              onPress={() => router.push({ pathname: '/chat', params: { userId: item.userId } })}
            >
              <View style={styles.avatar}>
                {item.photos?.[0]?.url ? (
                  <Image source={{ uri: item.photos[0].url }} style={styles.avatarImg} />
                ) : (
                  <Text style={styles.avatarEmoji}>{ROLE_EMOJI[item.profile.role] || '✨'}</Text>
                )}
              </View>
              <View style={styles.matchInfo}>
                <View style={styles.matchNameRow}>
                  <Text style={styles.matchRole}>{item.profile.role.replace('_', ' ')}</Text>
                  {item.profile.mbtiType && <Badge label={item.profile.mbtiType} variant="primary" />}
                </View>
                <Text style={styles.matchMeta}>
                  {item.profile.age} · {item.profile.location}
                </Text>
              </View>
              <Ionicons name="chatbubble-outline" size={22} color={Colors.primary} />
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
    flexDirection: 'row', alignItems: 'center', gap: Spacing.md,
    paddingHorizontal: Spacing.xl, paddingTop: Spacing['5xl'], paddingBottom: Spacing.lg,
  },
  title: { fontSize: Font['2xl'], fontWeight: Font.bold, color: Colors.textPrimary },
  empty: { flex: 1, alignItems: 'center', justifyContent: 'center', padding: Spacing.xl },
  emptyTitle: { fontSize: Font.xl, fontWeight: Font.bold, color: Colors.textPrimary },
  emptyBody: { fontSize: Font.md, color: Colors.textMuted, marginTop: Spacing.sm, textAlign: 'center' },
  matchCard: {
    flexDirection: 'row', alignItems: 'center', backgroundColor: Colors.bgCard,
    padding: Spacing.lg, borderRadius: Radius.xl, borderWidth: 1, borderColor: Colors.border,
  },
  avatar: {
    width: 56, height: 56, borderRadius: 28, backgroundColor: Colors.bgElevated,
    alignItems: 'center', justifyContent: 'center', overflow: 'hidden', marginRight: Spacing.md,
  },
  avatarImg: { width: 56, height: 56 },
  avatarEmoji: { fontSize: 28 },
  matchInfo: { flex: 1 },
  matchNameRow: { flexDirection: 'row', alignItems: 'center', gap: Spacing.sm },
  matchRole: { fontSize: Font.md, fontWeight: Font.semibold, color: Colors.textPrimary, textTransform: 'capitalize' },
  matchMeta: { fontSize: Font.sm, color: Colors.textMuted, marginTop: Spacing.xxs },
});
