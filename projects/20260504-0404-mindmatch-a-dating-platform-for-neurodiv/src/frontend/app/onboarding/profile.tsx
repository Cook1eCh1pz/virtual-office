import React, { useState } from 'react';
import { View, Text, StyleSheet, ScrollView, Pressable } from 'react-native';
import { router, useLocalSearchParams } from 'expo-router';
import { Colors, Font, Spacing, Radius } from '@/constants/design';
import { Input } from '@/components/ui/Input';
import { Button } from '@/components/ui/Button';
import { api } from '@/services/api';
import { useAuthStore } from '@/stores/authStore';

const PREFS = ['Casual', 'Serious', 'Friendship', 'Roleplay', 'Online Only'];

const ND_TYPES = [
  { id: 'adhd', label: 'ADHD' },
  { id: 'autism', label: 'Autism/ASD' },
  { id: 'bpd', label: 'BPD' },
  { id: 'bipolar', label: 'Bipolar' },
  { id: 'ocd', label: 'OCD' },
  { id: 'ptsd', label: 'PTSD/C-PTSD' },
  { id: 'did', label: 'DID' },
  { id: 'other', label: 'Other' },
  { id: 'prefer_not', label: 'Prefer not to say' },
];

export default function ProfileSetup() {
  const { role } = useLocalSearchParams<{ role: string }>();
  const [age, setAge] = useState('');
  const [bio, setBio] = useState('');
  const [location, setLocation] = useState('');
  const [selectedPrefs, setSelectedPrefs] = useState<string[]>([]);
  const [selectedND, setSelectedND] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const setProfile = useAuthStore((s) => s.setProfile);

  const togglePref = (p: string) =>
    setSelectedPrefs((prev) => prev.includes(p) ? prev.filter((x) => x !== p) : [...prev, p]);

  const toggleND = (id: string) =>
    setSelectedND((prev) => prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id]);

  const handleSubmit = async () => {
    setError('');
    const ageNum = parseInt(age);
    if (!ageNum || ageNum < 18 || ageNum > 120) { setError('Please enter a valid age (18+)'); return; }
    if (!bio.trim()) { setError('Please write a short bio'); return; }
    if (!location.trim()) { setError('Please enter your location'); return; }
    setLoading(true);
    try {
      const res = await api.post<{ success: boolean; profile: any }>('/profiles', {
        role: role || 'custom',
        age: ageNum,
        bio: bio.trim(),
        location: location.trim(),
        relationshipPreferences: selectedPrefs,
        neurotypes: selectedND.filter((x) => x !== 'prefer_not'),
      });
      setProfile(res.profile);
      router.push('/onboarding/neurotype');
    } catch (e: any) {
      setError(e.message || 'Failed to create profile');
    } finally {
      setLoading(false);
    }
  };

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.content} keyboardShouldPersistTaps="handled">
      <Text style={styles.step}>Step 3 of 5</Text>
      <Text style={styles.title}>About you</Text>

      {error ? <Text style={styles.error}>{error}</Text> : null}

      <Input
        label="Age"
        icon="calendar-outline"
        placeholder="Your age"
        value={age}
        onChangeText={setAge}
        keyboardType="number-pad"
        hint="Must be 18 or older"
      />

      <Input
        label="Location"
        icon="location-outline"
        placeholder="City, Country"
        value={location}
        onChangeText={setLocation}
      />

      <Input
        label="Bio"
        icon="chatbubble-outline"
        placeholder="Tell people about yourself... what makes you, you?"
        value={bio}
        onChangeText={setBio}
        multiline
        numberOfLines={4}
        style={{ height: 100, textAlignVertical: 'top' }}
        hint={`${bio.length}/500`}
        maxLength={500}
      />

      <Text style={styles.sectionLabel}>Looking for</Text>
      <View style={styles.chipGrid}>
        {PREFS.map((p) => (
          <Pressable
            key={p}
            style={[styles.chip, selectedPrefs.includes(p) && styles.chipSelected]}
            onPress={() => togglePref(p)}
          >
            <Text style={[styles.chipText, selectedPrefs.includes(p) && styles.chipTextSelected]}>
              {p}
            </Text>
          </Pressable>
        ))}
      </View>

      <Text style={styles.sectionLabel}>Neurodivergence / Mental Health</Text>
      <Text style={styles.sectionHint}>
        Optional. Shown only to your matches. Helps us understand you better.
      </Text>
      <View style={styles.chipGrid}>
        {ND_TYPES.map((nd) => (
          <Pressable
            key={nd.id}
            style={[styles.chip, styles.ndChip, selectedND.includes(nd.id) && styles.chipSelectedCalm]}
            onPress={() => toggleND(nd.id)}
          >
            <Text style={[styles.chipText, selectedND.includes(nd.id) && styles.chipTextCalm]}>
              {nd.label}
            </Text>
          </Pressable>
        ))}
      </View>

      <Button
        title="Continue"
        onPress={handleSubmit}
        loading={loading}
        fullWidth
        style={{ marginTop: Spacing.xl, marginBottom: Spacing['4xl'] }}
      />
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  content: { padding: Spacing.xl, paddingTop: Spacing['5xl'] },
  step: { fontSize: Font.sm, color: Colors.primary, fontWeight: Font.semibold, marginBottom: Spacing.sm },
  title: { fontSize: Font['2xl'], fontWeight: Font.bold, color: Colors.textPrimary, marginBottom: Spacing.xl },
  error: {
    color: Colors.error, fontSize: Font.sm, backgroundColor: 'rgba(248,113,113,0.1)',
    padding: Spacing.md, borderRadius: 8, marginBottom: Spacing.lg,
  },
  sectionLabel: {
    fontSize: Font.md, fontWeight: Font.semibold, color: Colors.textPrimary,
    marginTop: Spacing.lg, marginBottom: Spacing.sm,
  },
  sectionHint: {
    fontSize: Font.sm, color: Colors.textMuted, marginBottom: Spacing.md, lineHeight: 20,
  },
  chipGrid: {
    flexDirection: 'row', flexWrap: 'wrap', gap: Spacing.sm,
  },
  chip: {
    paddingHorizontal: Spacing.lg, paddingVertical: Spacing.md,
    borderRadius: Radius.full, borderWidth: 1.5, borderColor: Colors.border,
    backgroundColor: Colors.bgCard,
  },
  chipSelected: {
    borderColor: Colors.primary, backgroundColor: Colors.primaryGlow,
  },
  ndChip: {},
  chipSelectedCalm: {
    borderColor: Colors.calm, backgroundColor: Colors.calmSoft,
  },
  chipText: { fontSize: Font.sm, color: Colors.textSecondary, fontWeight: Font.medium },
  chipTextSelected: { color: Colors.primaryLight },
  chipTextCalm: { color: Colors.calm },
});
