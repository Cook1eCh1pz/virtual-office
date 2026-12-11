/**
 * Matching and discovery routes
 */

import express, { Request, Response } from 'express';
import { authMiddleware } from '../middleware/authMiddleware';
import {
  getMatchingCandidates,
  getCompatibilityScore,
} from '../services/matchingService';

const router = express.Router();

/**
 * GET /matching/candidates
 * Get matching candidates for current user
 */
router.get('/candidates', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;
    const { limit = 10, locationRadius } = req.query;

    const result = await getMatchingCandidates(
      userId,
      parseInt(limit as string) || 10,
      locationRadius as string
    );

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Get candidates endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /matching/compatibility/:userId
 * Get compatibility score with another user
 */
router.get(
  '/compatibility/:userId',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const userId1 = (req as any).user.id;
      const userId2 = req.params.userId;

      // Validate userId parameter
      if (!userId2 || userId2.trim() === '') {
        return res.status(400).json({
          success: false,
          message: 'Invalid user ID provided',
        });
      }

      const result = await getCompatibilityScore(userId1, userId2);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Get compatibility score endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

export default router;
