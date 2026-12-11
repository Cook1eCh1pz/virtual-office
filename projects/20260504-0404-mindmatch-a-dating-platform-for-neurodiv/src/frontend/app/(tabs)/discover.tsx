import React, { useState, useEffect, useCallback } from 'react';
import {
  View, Text, StyleSheet, Image, Pressable, Dimensions,
  ActivityIndicator, ScrollView,
} from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
import { Ionicons } from '@expo/vector-icons';
import { Colors, Font, Spacing, Radius, Shadow } from '@/constants/design';
import { Badge } from '@/components/ui/Badge';
import { api } from '@/services/api';

const { width: SCREEN_W } = Dimensions.get('window');

// Matches the actual backend response shape
interface RawCandidate {
  userId: string;
  compatibilityScore: number;
  roleCompatibility: number;
  interestMatch: number;
  mbtiCompatibility: number;
  locationMatch: number;
}

interface ProfileData {
  role: string;
  age: number;
  bio: string;
  location: string;
  mbtiType?: string;
  interests?: { name: string }[];
}

interface EnrichedCandidate {
  userId: string;
  score: number;
  roleScore: number;
  interestScore: number;
  mbtiScore: number;
  locationScore: number;
  profile: ProfileData | null;
}

const ROLE_EMOJI: Record<string, string> = {
  caretaker: '🤲', kitten: '🐱', daddy: '👔', mommy: '💝',
  pet: '🐾', therapist: '🧠', mental_support: '🫂', custom: '✨',
};

export default function Discover() {
  const [candidates, setCandidates] = useState<EnrichedCandidate[]>([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [loading, setLoading] = useState(true);
  const [matchAlert, setMatchAlert] = useState(false);
  const [empty, setEmpty] = useState(false);

  const loadCandidates = useCallback(async () => {
    setLoading(true);
    try {
      const res = await api.get<{ success: boolean; candidates?: RawCandidate[] }>(
        '/matching/candidates', { limit: '10' }
      );
      const raw = res.candidates || [];
      if (raw.length === 0) {
        setEmpty(true);
        setLoading(false);
        return;
      }

      // Enrich with profile data
      const enriched: EnrichedCandidate[] = await Promise.all(
        raw.map(async (c) => {
          let profile: ProfileData | null = null;
          try {
            const pRes = await api.get<{ success: boolean; profile: ProfileData }>(
              `/profiles/${c.userId}`
            );
            profile = pRes.profile;
          } catch { /* profile fetch failed, show with limited info */ }
          return {
            userId: c.userId,
            score: c.compatibilityScore,
            roleScore: c.roleCompatibility,
            interestScore: c.interestMatch,
            mbtiScore: c.mbtiCompatibility,
            locationScore: c.locationMatch,
            profile,
          };
        })
      );

      setCandidates(enriched);
      setCurrentIdx(0);
      setEmpty(false);
    } catch {
      setEmpty(true);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { loadCandidates(); }, []);

  const swipe = async (direction: 'like' | 'pass') => {
    const c = candidates[currentIdx];
    if (!c) return;
    try {
      const res = await api.post<{ success: boolean; isMatch?: boolean }>('/swipes', {
        swipedId: c.userId,
        direction,
      });
      if (res.isMatch) {
        setMatchAlert(true);
        setTimeout(() => setMatchAlert(false), 2500);
      }
    } catch { /* continue */ }

    if (currentIdx < candidates.length - 1) {
      setCurrentIdx(currentIdx + 1);
    } else {
      loadCandidates();
    }
  };

  if (loading) {
    return (
      <View style={styles.centered}>
        <ActivityIndicator size="large" color={Colors.primary} />
        <Text style={styles.loadingText}>Finding your people...</Text>
      </View>
    );
  }

  if (empty || candidates.length === 0) {
    return (
      <View style={styles.centered}>
        <Text style={{ fontSize: 48, marginBottom: Spacing.lg }}>🌙</Text>
        <Text style={styles.emptyTitle}>No one new right now</Text>
        <Text style={styles.emptyBody}>Check back later — new people join every day.</Text>
        <Pressable style={styles.refreshBtn} onPress={loadCandidates}>
          <Ionicons name="refresh" size={20} color={Colors.primary} />
          <Text style={styles.refreshText}>Refresh</Text>
        </Pressable>
      </View>
    );
  }

  const person = candidates[currentIdx];
  if (!person) return null;
  const { profile, score } = person;
  const role = profile?.role || 'custom';
  const interests = profile?.interests?.map((i) => i.name) || [];

  return (
    <View style={styles.container}>
      {/* Match alert overlay */}
      {matchAlert && (
        <View style={styles.matchOverlay}>
          <LinearGradient colors={['rgba(244,63,94,0.9)', 'rgba(251,113,133,0.9)']} style={styles.matchGradient}>
            <Text style={styles.matchEmoji}>💜</Text>
            <Text style={styles.matchTitle}>It's a match!</Text>
            <Text style={styles.matchBody}>You and {role.replace('_', ' ')} connected</Text>
          </LinearGradient>
        </View>
      )}

      <ScrollView style={styles.scroll} contentContainerStyle={styles.scrollContent} showsVerticalScrollIndicator={false}>
        {/* Header */}
        <View style={styles.header}>
          <Text style={styles.headerTitle}>Discover</Text>
          <Badge label={`${candidates.length - currentIdx} left`} variant="secondary" />
        </View>

        {/* Profile card */}
        <View style={[styles.card, Shadow.lg]}>
          {/* Photo placeholder (photos hidden until match) */}
          <View style={styles.photoContainer}>
            <LinearGradient colors={[Colors.bgCard, Colors.bgElevated]} style={styles.photoPlaceholder}>
              <Text style={{ fontSize: 60 }}>{ROLE_EMOJI[role] || '✨'}</Text>
            </LinearGradient>
            <LinearGradient
              colors={['transparent', 'rgba(12,10,26,0.95)']}
              style={styles.photoGradient}
            />
            {/* Compatibility score floating badge */}
            <View style={[styles.scoreBadge, Shadow.glow(score >= 70 ? Colors.accent : Colors.primary)]}>
              <Text style={styles.scoreText}>{score}%</Text>
            </View>
          </View>

          {/* Info section */}
          <View style={styles.info}>
            <View style={styles.nameRow}>
              <Text style={styles.roleEmoji}>{ROLE_EMOJI[role] || '✨'}</Text>
              <View style={{ flex: 1 }}>
                <Text style={styles.roleName}>{role.replace('_', ' ')}</Text>
                <Text style={styles.ageLoc}>
                  {profile?.age || '?'} · {profile?.location || 'Unknown'}
                </Text>
              </View>
              {profile?.mbtiType && (
                <Badge label={profile.mbtiType} variant="primary" size="md" />
              )}
            </View>

            {profile?.bio ? (
              <Text style={styles.bio} numberOfLines={4}>{profile.bio}</Text>
            ) : (
              <Text style={styles.bio}>No bio yet</Text>
            )}

            {/* Interests */}
            {interests.length > 0 && (
              <View style={styles.interests}>
                {interests.slice(0, 6).map((name, idx) => (
                  <Badge key={idx} label={name} variant="secondary" />
                ))}
              </View>
            )}

            {/* Compatibility breakdown */}
            <View style={styles.compatSection}>
              <Text style={styles.compatTitle}>Compatibility</Text>
              <View style={styles.compatGrid}>
                <CompatBar label="Role" value={person.roleScore} color={Colors.accent} />
                <CompatBar label="Interests" value={person.interestScore} color={Colors.secondary} />
                <CompatBar label="MBTI" value={person.mbtiScore} color={Colors.primary} />
                <CompatBar label="Location" value={person.locationScore} color={Colors.calm} />
              </View>
            </View>
          </View>
        </View>
      </ScrollView>

      {/* Action buttons */}
      <View style={styles.actions}>
        <Pressable
          style={({ pressed }) => [styles.actionBtn, styles.passBtn, pressed && { transform: [{ scale: 0.9 }] }]}
          onPress={() => swipe('pass')}
        >
          <Ionicons name="close" size={28} color={Colors.textMuted} />
        </Pressable>

        <Pressable
          style={({ pressed }) => [styles.actionBtn, styles.likeBtn, pressed && { transform: [{ scale: 0.9 }] }]}
          onPress={() => swipe('like')}
        >
          <LinearGradient colors={Colors.gradientLove as unknown as string[]} style={styles.likeBtnGradient}>
            <Ionicons name="heart" size={28} color="#fff" />
          </LinearGradient>
        </Pressable>
      </View>
    </View>
  );
}

function CompatBar({ label, value, color }: { label: string; value: number; color: string }) {
  return (
    <View style={styles.compatRow}>
      <Text style={styles.compatLabel}>{label}</Text>
      <View style={styles.compatTrack}>
        <View style={[styles.compatFill, { width: `${Math.min(value, 100)}%`, backgroundColor: color }]} />
      </View>
      <Text style={[styles.compatValue, { color }]}>{Math.round(value)}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  centered: { flex: 1, backgroundColor: Colors.bg, alignItems: 'center', justifyContent: 'center', padding: Spacing.xl },
  loadingText: { color: Colors.textMuted, fontSize: Font.md, marginTop: Spacing.lg },
  emptyTitle: { fontSize: Font.xl, fontWeight: Font.bold, color: Colors.textPrimary },
  emptyBody: { fontSize: Font.md, color: Colors.textMuted, marginTop: Spacing.sm, textAlign: 'center' },
  refreshBtn: { flexDirection: 'row', alignItems: 'center', gap: Spacing.sm, marginTop: Spacing.xl, padding: Spacing.md },
  refreshText: { color: Colors.primary, fontSize: Font.md, fontWeight: Font.medium },

  scroll: { flex: 1 },
  scrollContent: { padding: Spacing.xl, paddingBottom: 120 },

  header: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: Spacing.lg, marginTop: Spacing['3xl'] },
  headerTitle: { fontSize: Font['2xl'], fontWeight: Font.bold, color: Colors.textPrimary },

  card: {
    backgroundColor: Colors.bgCard, borderRadius: Radius['2xl'], overflow: 'hidden',
    borderWidth: 1, borderColor: Colors.border,
  },
  photoContainer: { width: '100%', height: 280, position: 'relative' },
  photo: { width: '100%', height: '100%' },
  photoPlaceholder: { width: '100%', height: '100%', alignItems: 'center', justifyContent: 'center' },
  photoGradient: { position: 'absolute', bottom: 0, left: 0, right: 0, height: 120 },
  scoreBadge: {
    position: 'absolute', top: Spacing.lg, right: Spacing.lg,
    backgroundColor: Colors.bgOverlay, paddingHorizontal: Spacing.md, paddingVertical: Spacing.xs,
    borderRadius: Radius.full, borderWidth: 1, borderColor: Colors.border,
  },
  scoreText: { fontSize: Font.lg, fontWeight: Font.bold, color: Colors.accent },

  info: { padding: Spacing.xl },
  nameRow: { flexDirection: 'row', alignItems: 'center', gap: Spacing.md, marginBottom: Spacing.md },
  roleEmoji: { fontSize: 36 },
  roleName: { fontSize: Font.lg, fontWeight: Font.bold, color: Colors.textPrimary, textTransform: 'capitalize' },
  ageLoc: { fontSize: Font.sm, color: Colors.textMuted },
  bio: { fontSize: Font.md, color: Colors.textSecondary, lineHeight: 22, marginBottom: Spacing.lg },

  interests: { flexDirection: 'row', flexWrap: 'wrap', gap: Spacing.xs, marginBottom: Spacing.lg },

  compatSection: { borderTopWidth: 1, borderTopColor: Colors.border, paddingTop: Spacing.lg },
  compatTitle: { fontSize: Font.sm, fontWeight: Font.semibold, color: Colors.textMuted, marginBottom: Spacing.md },
  compatGrid: { gap: Spacing.sm },
  compatRow: { flexDirection: 'row', alignItems: 'center', gap: Spacing.sm },
  compatLabel: { width: 65, fontSize: Font.xs, color: Colors.textMuted },
  compatTrack: { flex: 1, height: 6, backgroundColor: Colors.bgInput, borderRadius: 3, overflow: 'hidden' },
  compatFill: { height: '100%', borderRadius: 3 },
  compatValue: { width: 28, fontSize: Font.xs, fontWeight: Font.bold, textAlign: 'right' },

  // Actions
  actions: {
    position: 'absolute', bottom: 0, left: 0, right: 0,
    flexDirection: 'row', justifyContent: 'center', gap: Spacing['2xl'],
    paddingVertical: Spacing.xl, paddingBottom: Spacing['2xl'],
    backgroundColor: Colors.bg,
    borderTopWidth: 1, borderTopColor: Colors.border,
  },
  actionBtn: { width: 64, height: 64, borderRadius: 32, alignItems: 'center', justifyContent: 'center' },
  passBtn: { backgroundColor: Colors.bgCard, borderWidth: 1.5, borderColor: Colors.border },
  likeBtn: { overflow: 'hidden' },
  likeBtnGradient: { width: 64, height: 64, borderRadius: 32, alignItems: 'center', justifyContent: 'center' },

  // Match overlay
  matchOverlay: {
    ...StyleSheet.absoluteFillObject, zIndex: 999, alignItems: 'center', justifyContent: 'center',
  },
  matchGradient: {
    ...StyleSheet.absoluteFillObject, alignItems: 'center', justifyContent: 'center',
  },
  matchEmoji: { fontSize: 72, marginBottom: Spacing.lg },
  matchTitle: { fontSize: Font['3xl'], fontWeight: Font.bold, color: '#fff' },
  matchBody: { fontSize: Font.lg, color: 'rgba(255,255,255,0.8)', marginTop: Spacing.sm },
});
