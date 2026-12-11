/**
 * Messaging service for asymmetric messaging system
 */

import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export interface SendMessageInput {
  senderId: string;
  recipientId: string;
  content: string;
}

export interface MessageResponse {
  success: boolean;
  message: string;
  data?: any;
}

/**
 * Send a message from one user to another
 * No mutual swipe required - asymmetric messaging
 */
export async function sendMessage(
  input: SendMessageInput
): Promise<MessageResponse> {
  try {
    // Validate message content
    if (!input.content || input.content.trim().length === 0) {
      return {
        success: false,
        message: 'Message content cannot be empty',
      };
    }

    if (input.content.length > 10000) {
      return {
        success: false,
        message: 'Message is too long (max 10000 characters)',
      };
    }

    // Check if sender and recipient exist
    const [sender, recipient] = await Promise.all([
      prisma.user.findUnique({ where: { id: input.senderId } }),
      prisma.user.findUnique({ where: { id: input.recipientId } }),
    ]);

    if (!sender || !recipient) {
      return {
        success: false,
        message: 'Sender or recipient not found',
      };
    }

    // Check if sender is blocked by recipient
    const isBlocked = await prisma.block.findUnique({
      where: {
        blockerId_blockedId: {
          blockerId: input.recipientId,
          blockedId: input.senderId,
        },
      },
    });

    if (isBlocked) {
      return {
        success: false,
        message: 'You cannot message this user',
      };
    }

    // Create message
    const message = await prisma.message.create({
      data: {
        senderId: input.senderId,
        recipientId: input.recipientId,
        content: input.content.trim(),
        delivered: true,
      },
    });

    return {
      success: true,
      message: 'Message sent successfully',
      data: message,
    };
  } catch (error) {
    console.error('Send message error:', error);
    return {
      success: false,
      message: 'Failed to send message',
    };
  }
}

/**
 * Get conversation between two users
 */
export async function getConversation(
  userId1: string,
  userId2: string,
  limit: number = 50,
  offset: number = 0
): Promise<MessageResponse> {
  try {
    const messages = await prisma.message.findMany({
      where: {
        OR: [
          { senderId: userId1, recipientId: userId2 },
          { senderId: userId2, recipientId: userId1 },
        ],
      },
      orderBy: { createdAt: 'desc' },
      skip: offset,
      take: limit,
    });

    return {
      success: true,
      message: 'Conversation retrieved successfully',
      data: messages.reverse(),
    };
  } catch (error) {
    console.error('Get conversation error:', error);
    return {
      success: false,
      message: 'Failed to retrieve conversation',
    };
  }
}

/**
 * Get all conversations for a user
 */
export async function getUserConversations(
  userId: string,
  limit: number = 20,
  offset: number = 0
): Promise<MessageResponse> {
  try {
    // Get all messages involving this user, ordered by most recent
    const messages = await prisma.message.findMany({
      where: {
        OR: [{ senderId: userId }, { recipientId: userId }],
      },
      orderBy: { createdAt: 'desc' },
    });

    // Deduplicate to get unique conversation partners
    const seenPartners = new Set<string>();
    const uniqueMessages = messages.filter((msg) => {
      const partnerId = msg.senderId === userId ? msg.recipientId : msg.senderId;
      if (seenPartners.has(partnerId)) return false;
      seenPartners.add(partnerId);
      return true;
    });

    // Get latest message for each conversation
    const conversations = await Promise.all(
      uniqueMessages.map(async (msg) => {
        const partnerId = msg.senderId === userId ? msg.recipientId : msg.senderId;
        const partner = await prisma.user.findUnique({
          where: { id: partnerId },
          select: { id: true, email: true },
        });

        const latestMessage = await prisma.message.findFirst({
          where: {
            OR: [
              { senderId: userId, recipientId: partnerId },
              { senderId: partnerId, recipientId: userId },
            ],
          },
          orderBy: { createdAt: 'desc' },
        });

        return {
          partnerId,
          partnerEmail: partner?.email,
          lastMessage: latestMessage?.content,
          lastMessageTime: latestMessage?.createdAt,
          unreadCount: await prisma.message.count({
            where: {
              senderId: partnerId,
              recipientId: userId,
              read: false,
            },
          }),
        };
      })
    );

    return {
      success: true,
      message: 'Conversations retrieved successfully',
      data: conversations.slice(offset, offset + limit),
    };
  } catch (error) {
    console.error('Get conversations error:', error);
    return {
      success: false,
      message: 'Failed to retrieve conversations',
    };
  }
}

/**
 * Mark message as read
 */
export async function markMessageAsRead(messageId: string): Promise<MessageResponse> {
  try {
    const message = await prisma.message.update({
      where: { id: messageId },
      data: {
        read: true,
        readAt: new Date(),
      },
    });

    return {
      success: true,
      message: 'Message marked as read',
      data: message,
    };
  } catch (error) {
    console.error('Mark message as read error:', error);
    return {
      success: false,
      message: 'Failed to mark message as read',
    };
  }
}

/**
 * Delete a message
 */
export async function deleteMessage(messageId: string): Promise<MessageResponse> {
  try {
    await prisma.message.delete({
      where: { id: messageId },
    });

    return {
      success: true,
      message: 'Message deleted successfully',
    };
  } catch (error) {
    console.error('Delete message error:', error);
    return {
      success: false,
      message: 'Failed to delete message',
    };
  }
}

/**
 * Get unread message count for user
 */
export async function getUnreadCount(userId: string): Promise<MessageResponse> {
  try {
    const count = await prisma.message.count({
      where: {
        recipientId: userId,
        read: false,
      },
    });

    return {
      success: true,
      message: 'Unread count retrieved',
      data: { count },
    };
  } catch (error) {
    console.error('Get unread count error:', error);
    return {
      success: false,
      message: 'Failed to get unread count',
    };
  }
}
