import React, { useState } from 'react';
import { View, Text, StyleSheet, KeyboardAvoidingView, Platform, ScrollView, Pressable } from 'react-native';
import { router } from 'expo-router';
import { Colors, Font, Spacing } from '@/constants/design';
import { Input } from '@/components/ui/Input';
import { Button } from '@/components/ui/Button';
import { useAuthStore } from '@/stores/authStore';

export default function Login() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const login = useAuthStore((s) => s.login);

  const handleLogin = async () => {
    setError('');
    if (!email || !password) { setError('Please fill in all fields'); return; }
    setLoading(true);
    try {
      await login(email, password);
      router.replace('/');
    } catch (e: any) {
      setError(e.message || 'Login failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <KeyboardAvoidingView
      style={styles.container}
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
    >
      <ScrollView contentContainerStyle={styles.scroll} keyboardShouldPersistTaps="handled">
        <Pressable onPress={() => router.back()} style={styles.back}>
          <Text style={styles.backText}>{'← Back'}</Text>
        </Pressable>

        <View style={styles.header}>
          <Text style={styles.title}>Welcome back</Text>
          <Text style={styles.subtitle}>Sign in to continue</Text>
        </View>

        {error ? <Text style={styles.error}>{error}</Text> : null}

        <Input
          label="Email"
          icon="mail-outline"
          placeholder="you@example.com"
          value={email}
          onChangeText={setEmail}
          keyboardType="email-address"
          autoCapitalize="none"
          autoComplete="email"
        />

        <Input
          label="Password"
          icon="lock-closed-outline"
          placeholder="Your password"
          value={password}
          onChangeText={setPassword}
          isPassword
        />

        <Button
          title="Sign In"
          onPress={handleLogin}
          loading={loading}
          fullWidth
          style={{ marginTop: Spacing.sm }}
        />

        <Pressable onPress={() => router.push('/register')} style={styles.link}>
          <Text style={styles.linkText}>
            Don't have an account? <Text style={styles.linkAccent}>Sign up</Text>
          </Text>
        </Pressable>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  scroll: {
    flexGrow: 1,
    paddingHorizontal: Spacing.xl,
    paddingTop: Spacing['5xl'],
  },
  back: { marginBottom: Spacing.xl },
  backText: { color: Colors.textMuted, fontSize: Font.md },
  header: { marginBottom: Spacing['2xl'] },
  title: { fontSize: Font['3xl'], fontWeight: Font.bold, color: Colors.textPrimary },
  subtitle: { fontSize: Font.md, color: Colors.textSecondary, marginTop: Spacing.xs },
  error: {
    color: Colors.error,
    fontSize: Font.sm,
    backgroundColor: 'rgba(248,113,113,0.1)',
    padding: Spacing.md,
    borderRadius: 8,
    marginBottom: Spacing.lg,
    overflow: 'hidden',
  },
  link: { alignItems: 'center', marginTop: Spacing.xl, paddingVertical: Spacing.lg },
  linkText: { color: Colors.textMuted, fontSize: Font.md },
  linkAccent: { color: Colors.primary, fontWeight: Font.semibold },
});
