import { create } from 'zustand';
import AsyncStorage from '@react-native-async-storage/async-storage';

interface AccessibilityState {
  reduceMotion: boolean;
  largeText: boolean;
  highContrast: boolean;
  toggleReduceMotion: () => void;
  toggleLargeText: () => void;
  toggleHighContrast: () => void;
  load: () => Promise<void>;
}

export const useAccessibilityStore = create<AccessibilityState>((set, get) => ({
  reduceMotion: false,
  largeText: false,
  highContrast: false,

  toggleReduceMotion: () => {
    const next = !get().reduceMotion;
    set({ reduceMotion: next });
    AsyncStorage.setItem('a11y_reduceMotion', String(next));
  },
  toggleLargeText: () => {
    const next = !get().largeText;
    set({ largeText: next });
    AsyncStorage.setItem('a11y_largeText', String(next));
  },
  toggleHighContrast: () => {
    const next = !get().highContrast;
    set({ highContrast: next });
    AsyncStorage.setItem('a11y_highContrast', String(next));
  },

  load: async () => {
    const rm = await AsyncStorage.getItem('a11y_reduceMotion');
    const lt = await AsyncStorage.getItem('a11y_largeText');
    const hc = await AsyncStorage.getItem('a11y_highContrast');
    set({
      reduceMotion: rm === 'true',
      largeText: lt === 'true',
      highContrast: hc === 'true',
    });
  },
}));
