/**
 * User blocking and privacy control routes
 */

import express, { Request, Response } from 'express';
import { authMiddleware } from '../middleware/authMiddleware';
import {
  blockUser,
  unblockUser,
  getBlockedList,
  isUserBlocked,
} from '../services/blockService';

const router = express.Router();

/**
 * POST /blocks
 * Block a user
 */
router.post('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const blockerId = (req as any).user.id;
    const { blockedId } = req.body;

    if (!blockedId) {
      return res.status(400).json({
        success: false,
        message: 'blockedId is required',
      });
    }

    const result = await blockUser(blockerId, blockedId);

    if (result.success) {
      return res.status(201).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Block user endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * DELETE /blocks/:blockedId
 * Unblock a user
 */
router.delete(
  '/:blockedId',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const blockerId = (req as any).user.id;
      const { blockedId } = req.params;

      const result = await unblockUser(blockerId, blockedId);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Unblock user endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

/**
 * GET /blocks
 * Get current user's blocked list
 */
router.get('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;

    const result = await getBlockedList(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Get blocked list endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /blocks/check/:userId
 * Check if a user is blocked
 */
router.get(
  '/check/:userId',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const blockerId = (req as any).user.id;
      const { userId } = req.params;

      const result = await isUserBlocked(blockerId, userId);

      return res.status(200).json(result);
    } catch (error) {
      console.error('Check block status endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

export default router;
