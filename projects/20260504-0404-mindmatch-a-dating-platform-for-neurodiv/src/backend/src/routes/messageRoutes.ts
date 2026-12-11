/**
 * Messaging routes
 */

import express, { Request, Response } from 'express';
import { authMiddleware } from '../middleware/authMiddleware';
import {
  sendMessage,
  getConversation,
  getUserConversations,
  markMessageAsRead,
  deleteMessage,
  getUnreadCount,
} from '../services/messageService';

const router = express.Router();

/**
 * POST /messages
 * Send a message
 */
router.post('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const senderId = (req as any).user.id;
    const { recipientId, content } = req.body;

    if (!recipientId || !content) {
      return res.status(400).json({
        success: false,
        message: 'recipientId and content are required',
      });
    }

    const result = await sendMessage({
      senderId,
      recipientId,
      content,
    });

    if (result.success) {
      return res.status(201).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Send message endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /messages/conversations
 * Get all conversations for current user
 */
router.get(
  '/conversations',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const userId = (req as any).user.id;
      const { limit = 20, offset = 0 } = req.query;

      const result = await getUserConversations(
        userId,
        parseInt(limit as string) || 20,
        parseInt(offset as string) || 0
      );

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Get conversations endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

/**
 * GET /messages/conversation/:userId
 * Get conversation with a specific user
 */
router.get(
  '/conversation/:userId',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const userId1 = (req as any).user.id;
      const userId2 = req.params.userId;
      const { limit = 50, offset = 0 } = req.query;

      const result = await getConversation(
        userId1,
        userId2,
        parseInt(limit as string) || 50,
        parseInt(offset as string) || 0
      );

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Get conversation endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

/**
 * PUT /messages/:messageId/read
 * Mark message as read
 */
router.put(
  '/:messageId/read',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const { messageId } = req.params;

      const result = await markMessageAsRead(messageId);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Mark as read endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

/**
 * DELETE /messages/:messageId
 * Delete a message
 */
router.delete(
  '/:messageId',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const { messageId } = req.params;

      const result = await deleteMessage(messageId);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Delete message endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

/**
 * GET /messages/unread-count
 * Get unread message count
 */
router.get(
  '/unread-count',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const userId = (req as any).user.id;

      const result = await getUnreadCount(userId);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Get unread count endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

export default router;
