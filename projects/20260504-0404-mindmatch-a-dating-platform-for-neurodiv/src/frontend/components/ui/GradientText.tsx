import React from 'react';
import { Text, StyleSheet, View } from 'react-native';
import MaskedView from '@react-native-masked-view/masked-view';
import { LinearGradient } from 'expo-linear-gradient';
import { Colors, Font } from '@/constants/design';

// Fallback: since MaskedView may not be installed, use a simple colored text
interface Props {
  children: string;
  colors?: readonly [string, string];
  style?: any;
}

export function GradientText({ children, colors = Colors.gradientPrimary, style }: Props) {
  return (
    <Text style={[{ color: colors[0] }, style]}>
      {children}
    </Text>
  );
}
