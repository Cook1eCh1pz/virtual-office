import express, { Request, Response } from 'express';
import { authMiddleware } from '../middleware/authMiddleware';
import {
  getMBTIQuestions,
  submitAssessment,
  getUserAssessment,
  initializeMBTIQuestions,
} from '../services/mbtiService';

const router = express.Router();

/**
 * POST /mbti/initialize
 * Initialize MBTI questions (admin only)
 */
router.post('/initialize', async (req: Request, res: Response) => {
  try {
    const result = await initializeMBTIQuestions();

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Initialize MBTI endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /mbti/questions
 * Get all MBTI questions
 */
router.get('/questions', async (req: Request, res: Response) => {
  try {
    const result = await getMBTIQuestions();

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Get MBTI questions endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * POST /mbti/assess
 * Submit MBTI assessment
 */
router.post('/assess', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;
    const { responses } = req.body;

    if (!responses) {
      return res.status(400).json({
        success: false,
        message: 'Responses are required',
      });
    }

    const result = await submitAssessment({
      userId,
      responses,
    });

    if (result.success) {
      return res.status(201).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Submit assessment endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /mbti/assessment
 * Get user's MBTI assessment
 */
router.get('/assessment', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;

    const result = await getUserAssessment(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(404).json(result);
    }
  } catch (error) {
    console.error('Get assessment endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

export default router;
