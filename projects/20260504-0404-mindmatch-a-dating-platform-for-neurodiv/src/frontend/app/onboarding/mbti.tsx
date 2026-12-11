import React, { useState, useEffect } from 'react';
import { View, Text, StyleSheet, Pressable, ActivityIndicator } from 'react-native';
import { router } from 'expo-router';
import { Colors, Font, Spacing, Radius, Shadow } from '@/constants/design';
import { api } from '@/services/api';

interface Question {
  id: number;
  questionNumber: number;
  text: string;
  optionA: string;
  optionB: string;
}

export default function MBTIQuiz() {
  const [questions, setQuestions] = useState<Question[]>([]);
  const [current, setCurrent] = useState(0);
  const [answers, setAnswers] = useState<Record<number, 'A' | 'B'>>({});
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState<{ mbtiType: string; scores: any } | null>(null);

  useEffect(() => {
    api.get<{ success: boolean; data: Question[] }>('/mbti/questions')
      .then((res) => { setQuestions(res.data || []); setLoading(false); })
      .catch(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <View style={styles.centered}>
        <ActivityIndicator size="large" color={Colors.primary} />
      </View>
    );
  }

  const q = questions[current];
  const progress = questions.length ? (Object.keys(answers).length / questions.length) * 100 : 0;

  const answer = (choice: 'A' | 'B') => {
    const next = { ...answers, [q.questionNumber]: choice };
    setAnswers(next);
    if (current < questions.length - 1) {
      setCurrent(current + 1);
    } else if (Object.keys(next).length === questions.length) {
      submit(next);
    }
  };

  const submit = async (finalAnswers: Record<number, 'A' | 'B'>) => {
    setSubmitting(true);
    try {
      const responses = Object.entries(finalAnswers).map(([qNum, ans]) => ({
        questionNumber: parseInt(qNum),
        answer: ans,
      }));
      const res = await api.post<{ success: boolean; data: any }>('/mbti/assess', { responses });
      setResult({
        mbtiType: res.data.mbtiType,
        scores: res.data,
      });
    } catch {
      // Navigate forward anyway
      router.push('/onboarding/photos');
    } finally {
      setSubmitting(false);
    }
  };

  if (result) {
    return (
      <View style={styles.resultContainer}>
        <Text style={styles.resultLabel}>Your type is</Text>
        <View style={styles.resultBadge}>
          <Text style={styles.resultType}>{result.mbtiType}</Text>
        </View>
        <Text style={styles.resultHint}>
          This will be used in your compatibility matching (20% weight)
          and shown on your profile to matches.
        </Text>
        <View style={{ marginTop: Spacing['3xl'] }}>
          <Pressable
            style={styles.continueBtn}
            onPress={() => router.push('/onboarding/photos')}
          >
            <Text style={styles.continueBtnText}>Continue to photos</Text>
          </Pressable>
        </View>
      </View>
    );
  }

  if (!q) return null;

  return (
    <View style={styles.container}>
      {/* Progress bar */}
      <View style={styles.progressTrack}>
        <View style={[styles.progressFill, { width: `${progress}%` }]} />
      </View>

      <Text style={styles.qCount}>{current + 1} of {questions.length}</Text>
      <Text style={styles.questionText}>{q.text}</Text>

      <View style={styles.options}>
        <Pressable
          style={({ pressed }) => [
            styles.option,
            answers[q.questionNumber] === 'A' && styles.optionSelected,
            pressed && { transform: [{ scale: 0.97 }] },
          ]}
          onPress={() => answer('A')}
        >
          <Text style={[
            styles.optionText,
            answers[q.questionNumber] === 'A' && styles.optionTextSelected,
          ]}>{q.optionA}</Text>
        </Pressable>

        <Text style={styles.or}>or</Text>

        <Pressable
          style={({ pressed }) => [
            styles.option,
            answers[q.questionNumber] === 'B' && styles.optionSelected,
            pressed && { transform: [{ scale: 0.97 }] },
          ]}
          onPress={() => answer('B')}
        >
          <Text style={[
            styles.optionText,
            answers[q.questionNumber] === 'B' && styles.optionTextSelected,
          ]}>{q.optionB}</Text>
        </Pressable>
      </View>

      {current > 0 && (
        <Pressable style={styles.backBtn} onPress={() => setCurrent(current - 1)}>
          <Text style={styles.backBtnText}>← Previous</Text>
        </Pressable>
      )}

      {submitting && (
        <View style={styles.submittingOverlay}>
          <ActivityIndicator size="large" color={Colors.primary} />
          <Text style={styles.submittingText}>Calculating your type...</Text>
        </View>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg, padding: Spacing.xl, paddingTop: Spacing['5xl'] },
  centered: { flex: 1, backgroundColor: Colors.bg, alignItems: 'center', justifyContent: 'center' },
  progressTrack: {
    height: 4, backgroundColor: Colors.bgCard, borderRadius: 2, marginBottom: Spacing.xl, overflow: 'hidden',
  },
  progressFill: { height: '100%', backgroundColor: Colors.primary, borderRadius: 2 },
  qCount: { fontSize: Font.sm, color: Colors.primary, fontWeight: Font.semibold, marginBottom: Spacing.md },
  questionText: { fontSize: Font.xl, fontWeight: Font.bold, color: Colors.textPrimary, lineHeight: 30, marginBottom: Spacing['3xl'] },
  options: { gap: Spacing.lg },
  option: {
    backgroundColor: Colors.bgCard, padding: Spacing.xl, borderRadius: Radius.xl,
    borderWidth: 1.5, borderColor: Colors.border,
  },
  optionSelected: {
    borderColor: Colors.primary, backgroundColor: Colors.primaryGlow,
    ...Shadow.glow(Colors.primary),
  },
  optionText: { fontSize: Font.md, color: Colors.textSecondary, lineHeight: 22, textAlign: 'center' },
  optionTextSelected: { color: Colors.primaryLight, fontWeight: Font.medium },
  or: { textAlign: 'center', color: Colors.textMuted, fontSize: Font.sm },
  backBtn: { marginTop: Spacing.xl, alignItems: 'center', padding: Spacing.md },
  backBtnText: { color: Colors.textMuted, fontSize: Font.md },
  // Result
  resultContainer: { flex: 1, backgroundColor: Colors.bg, alignItems: 'center', justifyContent: 'center', padding: Spacing.xl },
  resultLabel: { fontSize: Font.lg, color: Colors.textSecondary, marginBottom: Spacing.lg },
  resultBadge: {
    width: 140, height: 140, borderRadius: 70,
    backgroundColor: Colors.primaryGlow, borderWidth: 2, borderColor: Colors.primary,
    alignItems: 'center', justifyContent: 'center',
    ...Shadow.glow(Colors.primary),
  },
  resultType: { fontSize: Font['4xl'], fontWeight: Font.bold, color: Colors.primaryLight, letterSpacing: 2 },
  resultHint: { fontSize: Font.sm, color: Colors.textMuted, textAlign: 'center', marginTop: Spacing.xl, lineHeight: 20, maxWidth: 280 },
  continueBtn: {
    backgroundColor: Colors.primary, paddingHorizontal: Spacing['2xl'], paddingVertical: Spacing.lg,
    borderRadius: Radius.lg,
  },
  continueBtnText: { color: '#fff', fontSize: Font.md, fontWeight: Font.semibold },
  submittingOverlay: {
    ...StyleSheet.absoluteFillObject, backgroundColor: Colors.bgOverlay,
    alignItems: 'center', justifyContent: 'center',
  },
  submittingText: { color: Colors.textSecondary, fontSize: Font.md, marginTop: Spacing.lg },
});
