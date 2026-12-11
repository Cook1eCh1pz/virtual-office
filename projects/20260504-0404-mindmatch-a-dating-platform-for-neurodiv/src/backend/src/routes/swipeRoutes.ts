import express, { Request, Response } from 'express';
import { authMiddleware } from '../middleware/authMiddleware';
import {
  recordSwipe,
  getUserSwipes,
  getUserMatches,
  undoSwipe,
  getSwipeStats,
} from '../services/swipeService';

const router = express.Router();

/**
 * POST /swipes
 * Record a swipe
 */
router.post('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const swiperId = (req as any).user.id;
    const { swipedId, direction } = req.body;

    if (!swipedId || !direction) {
      return res.status(400).json({
        success: false,
        message: 'swipedId and direction are required',
      });
    }

    if (!['like', 'pass'].includes(direction)) {
      return res.status(400).json({
        success: false,
        message: 'direction must be either "like" or "pass"',
      });
    }

    const result = await recordSwipe({
      swiperId,
      swipedId,
      direction,
    });

    if (result.success) {
      return res.status(201).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Record swipe endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /swipes
 * Get current user's swipes
 */
router.get('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;

    const result = await getUserSwipes(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Get swipes endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /swipes/matches
 * Get current user's matches
 * NOTE: Must come BEFORE /:swipedId route to avoid parameter collision
 */
router.get('/matches', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;

    const result = await getUserMatches(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Get matches endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /swipes/stats
 * Get swipe statistics
 * NOTE: Must come BEFORE /:swipedId route to avoid parameter collision
 */
router.get('/stats', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;

    const result = await getSwipeStats(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Get stats endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * DELETE /swipes/:swipedId
 * Undo a swipe
 * NOTE: This generic route must come AFTER specific routes (/matches, /stats)
 */
router.delete('/:swipedId', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;
    const { swipedId } = req.params;

    const result = await undoSwipe(userId, swipedId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Undo swipe endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

export default router;
