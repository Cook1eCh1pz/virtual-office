import React, { useState, useEffect, useRef } from 'react';
import {
  View, Text, StyleSheet, FlatList, TextInput, Pressable,
  KeyboardAvoidingView, Platform, ActivityIndicator,
} from 'react-native';
import { useLocalSearchParams, router } from 'expo-router';
import { Ionicons } from '@expo/vector-icons';
import { LinearGradient } from 'expo-linear-gradient';
import { Colors, Font, Spacing, Radius, TAP_TARGET } from '@/constants/design';
import { api } from '@/services/api';
import { useAuthStore } from '@/stores/authStore';

interface Message {
  id: string;
  senderId: string;
  content: string;
  createdAt: string;
  read: boolean;
}

// AI conversation starters — from research "Compatibility Prep" feature
const STARTERS = [
  "What's something you're hyperfocused on right now?",
  "Do you have a comfort show you could rewatch forever?",
  "What's your ideal low-energy hangout?",
  "Are you a planner or a spontaneous person?",
  "What's something people don't usually get about you?",
];

export default function Chat() {
  const { userId } = useLocalSearchParams<{ userId: string }>();
  const myId = useAuthStore((s) => s.user?.id);
  const [messages, setMessages] = useState<Message[]>([]);
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(true);
  const [sending, setSending] = useState(false);
  const flatRef = useRef<FlatList>(null);

  useEffect(() => {
    if (!userId) return;
    loadMessages();
    const interval = setInterval(loadMessages, 5000); // Poll every 5s
    return () => clearInterval(interval);
  }, [userId]);

  const loadMessages = async () => {
    try {
      const res = await api.get<{ data: { messages: Message[] } }>(
        `/messages/conversation/${userId}`, { limit: '50' }
      );
      setMessages((res.messages || []).reverse());
    } catch { /* fail silently */ }
    setLoading(false);
  };

  const send = async () => {
    if (!text.trim() || sending) return;
    setSending(true);
    try {
      await api.post('/messages', { recipientId: userId, content: text.trim() });
      setText('');
      await loadMessages();
      flatRef.current?.scrollToEnd({ animated: true });
    } catch { /* fail silently */ }
    setSending(false);
  };

  const useStarter = (s: string) => {
    setText(s);
  };

  if (loading) {
    return (
      <View style={styles.centered}>
        <ActivityIndicator size="large" color={Colors.primary} />
      </View>
    );
  }

  return (
    <KeyboardAvoidingView
      style={styles.container}
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
      keyboardVerticalOffset={0}
    >
      {/* Header */}
      <View style={styles.header}>
        <Pressable onPress={() => router.back()} hitSlop={12}>
          <Ionicons name="chevron-back" size={24} color={Colors.textPrimary} />
        </Pressable>
        <Text style={styles.headerTitle}>Conversation</Text>
        <Pressable hitSlop={12}>
          <Ionicons name="ellipsis-vertical" size={20} color={Colors.textMuted} />
        </Pressable>
      </View>

      {/* Messages */}
      {messages.length === 0 ? (
        <View style={styles.starterContainer}>
          <Text style={styles.starterTitle}>Break the ice ✨</Text>
          <Text style={styles.starterHint}>Try one of these conversation starters:</Text>
          {STARTERS.map((s, i) => (
            <Pressable
              key={i}
              style={({ pressed }) => [styles.starterChip, pressed && { opacity: 0.7 }]}
              onPress={() => useStarter(s)}
            >
              <Text style={styles.starterText}>{s}</Text>
            </Pressable>
          ))}
        </View>
      ) : (
        <FlatList
          ref={flatRef}
          data={messages}
          keyExtractor={(item) => item.id}
          contentContainerStyle={styles.messageList}
          onContentSizeChange={() => flatRef.current?.scrollToEnd({ animated: false })}
          renderItem={({ item }) => {
            const isMine = item.senderId === myId;
            return (
              <View style={[styles.bubble, isMine ? styles.bubbleMine : styles.bubbleTheirs]}>
                {isMine ? (
                  <LinearGradient
                    colors={[Colors.primaryDark, Colors.primary]}
                    start={{ x: 0, y: 0 }}
                    end={{ x: 1, y: 1 }}
                    style={styles.bubbleGradient}
                  >
                    <Text style={styles.bubbleTextMine}>{item.content}</Text>
                  </LinearGradient>
                ) : (
                  <View style={styles.bubbleBg}>
                    <Text style={styles.bubbleTextTheirs}>{item.content}</Text>
                  </View>
                )}
                <Text style={[styles.timestamp, isMine && styles.timestampMine]}>
                  {new Date(item.createdAt).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  {isMine && item.read && ' ✓✓'}
                </Text>
              </View>
            );
          }}
        />
      )}

      {/* Input */}
      <View style={styles.inputBar}>
        <TextInput
          style={styles.input}
          placeholder="Type a message..."
          placeholderTextColor={Colors.textMuted}
          value={text}
          onChangeText={setText}
          multiline
          maxLength={10000}
        />
        <Pressable
          style={[styles.sendBtn, !text.trim() && { opacity: 0.3 }]}
          onPress={send}
          disabled={!text.trim() || sending}
        >
          <Ionicons name="send" size={20} color="#fff" />
        </Pressable>
      </View>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: Colors.bg },
  centered: { flex: 1, backgroundColor: Colors.bg, alignItems: 'center', justifyContent: 'center' },

  header: {
    flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between',
    paddingHorizontal: Spacing.lg, paddingTop: Spacing['4xl'], paddingBottom: Spacing.md,
    borderBottomWidth: 1, borderBottomColor: Colors.border, backgroundColor: Colors.bgElevated,
  },
  headerTitle: { fontSize: Font.lg, fontWeight: Font.semibold, color: Colors.textPrimary },

  messageList: { padding: Spacing.lg, gap: Spacing.sm, paddingBottom: Spacing.lg },

  bubble: { maxWidth: '78%' },
  bubbleMine: { alignSelf: 'flex-end' },
  bubbleTheirs: { alignSelf: 'flex-start' },
  bubbleGradient: {
    paddingHorizontal: Spacing.lg, paddingVertical: Spacing.md,
    borderRadius: Radius.xl, borderBottomRightRadius: Spacing.xs,
  },
  bubbleBg: {
    backgroundColor: Colors.bgCard, paddingHorizontal: Spacing.lg, paddingVertical: Spacing.md,
    borderRadius: Radius.xl, borderBottomLeftRadius: Spacing.xs,
    borderWidth: 1, borderColor: Colors.border,
  },
  bubbleTextMine: { color: '#fff', fontSize: Font.md, lineHeight: 21 },
  bubbleTextTheirs: { color: Colors.textPrimary, fontSize: Font.md, lineHeight: 21 },
  timestamp: { fontSize: 10, color: Colors.textMuted, marginTop: 4 },
  timestampMine: { textAlign: 'right' },

  // Conversation starters
  starterContainer: { flex: 1, padding: Spacing.xl, justifyContent: 'center' },
  starterTitle: { fontSize: Font.xl, fontWeight: Font.bold, color: Colors.textPrimary, marginBottom: Spacing.sm },
  starterHint: { fontSize: Font.sm, color: Colors.textMuted, marginBottom: Spacing.xl },
  starterChip: {
    backgroundColor: Colors.bgCard, padding: Spacing.lg, borderRadius: Radius.lg,
    borderWidth: 1, borderColor: Colors.border, marginBottom: Spacing.sm,
  },
  starterText: { fontSize: Font.sm, color: Colors.textSecondary, lineHeight: 20 },

  // Input bar
  inputBar: {
    flexDirection: 'row', alignItems: 'flex-end', gap: Spacing.sm,
    paddingHorizontal: Spacing.lg, paddingVertical: Spacing.md,
    borderTopWidth: 1, borderTopColor: Colors.border, backgroundColor: Colors.bgElevated,
    paddingBottom: Platform.OS === 'ios' ? Spacing['2xl'] : Spacing.md,
  },
  input: {
    flex: 1, backgroundColor: Colors.bgInput, borderRadius: Radius.xl,
    paddingHorizontal: Spacing.lg, paddingVertical: Spacing.md,
    color: Colors.textPrimary, fontSize: Font.md, maxHeight: 100,
    borderWidth: 1, borderColor: Colors.border,
  },
  sendBtn: {
    width: TAP_TARGET, height: TAP_TARGET, borderRadius: TAP_TARGET / 2,
    backgroundColor: Colors.primary, alignItems: 'center', justifyContent: 'center',
  },
});
