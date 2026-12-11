import { create } from 'zustand';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { api } from '@/services/api';

interface User {
  id: string;
  email: string;
}

interface Profile {
  id: string;
  role: string;
  age: number;
  bio: string;
  location: string;
  mbtiType?: string;
  interests?: string[];
}

interface AuthState {
  user: User | null;
  profile: Profile | null;
  token: string | null;
  isLoading: boolean;
  isOnboarded: boolean;

  login: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  loadSession: () => Promise<void>;
  setProfile: (p: Profile) => void;
  setOnboarded: (v: boolean) => void;
}

export const useAuthStore = create<AuthState>((set, get) => ({
  user: null,
  profile: null,
  token: null,
  isLoading: true,
  isOnboarded: false,

  login: async (email, password) => {
    const res = await api.public.post<{ success: boolean; token: string; user: User }>('/auth/login', { email, password });
    const { token, user } = res;
    await AsyncStorage.setItem('authToken', token);
    await AsyncStorage.setItem('user', JSON.stringify(user));
    set({ user, token });
    // Try to load profile
    try {
      const profileRes = await api.get<{ success: boolean; profile: Profile }>('/profiles/me');
      set({ profile: profileRes.profile, isOnboarded: true });
    } catch {
      set({ profile: null, isOnboarded: false });
    }
  },

  register: async (email, password) => {
    const res = await api.public.post<{ success: boolean; token?: string; user: User }>('/auth/register', { email, password });
    // Register may not return a token (email verification required), so handle both cases
    const user = res.user;
    const token = res.token || '';
    if (token) {
      await AsyncStorage.setItem('authToken', token);
    }
    await AsyncStorage.setItem('user', JSON.stringify(user));
    set({ user, token: token || null, isOnboarded: false });
  },

  logout: async () => {
    await AsyncStorage.multiRemove(['authToken', 'user']);
    set({ user: null, profile: null, token: null, isOnboarded: false });
  },

  loadSession: async () => {
    try {
      const token = await AsyncStorage.getItem('authToken');
      const userStr = await AsyncStorage.getItem('user');
      if (token && userStr) {
        const user = JSON.parse(userStr);
        set({ user, token });
        try {
          const profileRes = await api.get<{ success: boolean; profile: Profile }>('/profiles/me');
          set({ profile: profileRes.profile, isOnboarded: true, isLoading: false });
        } catch {
          set({ isOnboarded: false, isLoading: false });
        }
      } else {
        set({ isLoading: false });
      }
    } catch {
      set({ isLoading: false });
    }
  },

  setProfile: (p) => set({ profile: p, isOnboarded: true }),
  setOnboarded: (v) => set({ isOnboarded: v }),
}));
