import { Redirect } from 'expo-router';
import { useAuthStore } from '@/stores/authStore';

export default function Index() {
  const token = useAuthStore((s) => s.token);
  const isOnboarded = useAuthStore((s) => s.isOnboarded);

  if (!token) return <Redirect href="/welcome" />;
  if (!isOnboarded) return <Redirect href="/onboarding" />;
  return <Redirect href="/(tabs)/discover" />;
}
