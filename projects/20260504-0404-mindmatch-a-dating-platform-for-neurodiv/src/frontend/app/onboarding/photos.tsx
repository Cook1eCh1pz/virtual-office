import React, { useState } from 'react';
import { View, Text, StyleSheet, ScrollView, Image, Pressable, Alert } from 'react-native';
import * as ImagePicker from 'expo-image-picker';
import { router } from 'expo-router';
import { Ionicons } from '@expo/vector-icons';
import { Colors, Font, Spacing, Radius, Shadow } from '@/constants/design';
import { Button } from '@/components/ui/Button';
import { api } from '@/services/api';
import { useAuthStore } from '@/stores/authStore';

export default function PhotosOnboarding() {
  const [photos, setPhotos] = useState<string[]>([]);
  const [uploading, setUploading] = useState(false);
  const setOnboarded = useAuthStore((s) => s.setOnboarded);

  const pickImage = async () => {
    const result = await ImagePicker.launchImageLibraryAsync({
      mediaTypes: ['images'],
      quality: 0.8,
      base64: true,
      allowsMultipleSelection: false,
    });

    if (!result.canceled && result.assets[0]) {
      const asset = result.assets[0];
      if (asset.base64) {
        setUploading(true);
        try {
          const ext = asset.uri.split('.').pop()?.toLowerCase() || 'jpg';
          const mimeType = ext === 'png' ? 'image/png' : 'image/jpeg';
          await api.post('/photos', {
            photoData: `data:${mimeType};base64,${asset.base64}`,
            isVisible: false,
          });
          setPhotos([...photos, asset.uri]);
        } catch (e: any) {
          Alert.alert('Upload failed', e.message);
        } finally {
          setUploading(false);
        }
      }
    }
  };

  const finish = () => {
    setOnboarded(true);
    router.replace('/(tabs)/discover');
  };

  return (
    <ScrollView style={styles.container} contentContainerStyle={styles.content}>
      <Text style={styles.step}>Step 5 of 5</Text>
      <Text style={styles.title}>Add some photos</Text>
      <Text style={styles.subtitle}>
        Your photos are hidden by default — they only become visible when you match with someone.
        You control the reveal.
      </Text>

      <View style={styles.grid}>
        {photos.map((uri, i) => (
          <View key={i} style={styles.photoCard}>
            <Image source={{ uri }} style={styles.photo} />
            <View style={styles.hiddenBadge}>
              <Ionicons name="eye-off" size={12} color={Colors.textSecondary} />
              <Text style={styles.hiddenText}>Hidden</Text>
            </View>
          </View>
        ))}
        {photos.length < 6 && (
          <Pressable style={styles.addCard} onPress={pickImage} disabled={uploading}>
            <Ionicons name="add" size={32} color={Colors.textMuted} />
            <Text style={styles.addText}>{uploading ? 'Uploading...' : 'Add photo'}</Text>
          </Pressable>
        )}
      </View>

      <View style={styles.privacyNote}>
        <Ionicons name="shield-checkmark" size={20} color={Colors.calm} />
        <Text style={styles.privacyText}>
          Photos are stored securely and never shared without your consent.
          You can change visibility settings anytime.
        </Text>
      </View>

      <Button
        title={photos.length > 0 ? "I'm ready — let's go!" : 'Skip for now'}
        onPress={finish}
        fullWidth
        variant={photos.length > 0 ? 'primary' : 'secondary'}
        style={{ marginTop: Spacing.xl }}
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
  grid: {
    flexDirection: 'row', flexWrap: 'wrap', gap: Spacing.md,
  },
  photoCard: {
    width: '47%', aspectRatio: 0.8, borderRadius: Radius.xl, overflow: 'hidden',
    backgroundColor: Colors.bgCard, borderWidth: 1, borderColor: Colors.border,
  },
  photo: { width: '100%', height: '100%' },
  hiddenBadge: {
    position: 'absolute', bottom: 8, left: 8, flexDirection: 'row', alignItems: 'center',
    backgroundColor: Colors.bgOverlay, paddingHorizontal: 8, paddingVertical: 4, borderRadius: Radius.full,
  },
  hiddenText: { fontSize: 10, color: Colors.textSecondary, marginLeft: 4 },
  addCard: {
    width: '47%', aspectRatio: 0.8, borderRadius: Radius.xl,
    backgroundColor: Colors.bgCard, borderWidth: 1.5, borderColor: Colors.border, borderStyle: 'dashed',
    alignItems: 'center', justifyContent: 'center',
  },
  addText: { fontSize: Font.sm, color: Colors.textMuted, marginTop: Spacing.xs },
  privacyNote: {
    flexDirection: 'row', alignItems: 'flex-start', gap: Spacing.md,
    backgroundColor: Colors.calmSoft, padding: Spacing.lg, borderRadius: Radius.lg, marginTop: Spacing.xl,
    borderWidth: 1, borderColor: 'rgba(79,209,197,0.15)',
  },
  privacyText: { flex: 1, fontSize: Font.sm, color: Colors.textSecondary, lineHeight: 20 },
});
