import express, { Request, Response } from 'express';
import { authMiddleware } from '../middleware/authMiddleware';
import {
  createProfile,
  getProfile,
  updateProfile,
  addInterest,
  removeInterest,
  getUserInterests,
} from '../services/profileService';

const router = express.Router();

/**
 * POST /profiles
 * Create a new profile
 */
router.post('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const { role, age, bio, location, relationshipPreferences } = req.body;
    const userId = (req as any).user.id;

    if (!role) {
      return res.status(400).json({
        success: false,
        message: 'Role is required',
      });
    }

    const result = await createProfile({
      userId,
      role,
      age,
      bio,
      location,
      relationshipPreferences: relationshipPreferences || [],
    });

    if (result.success) {
      return res.status(201).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Create profile endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /profiles/me
 * Get current user's profile
 * MUST be defined BEFORE /:userId route to avoid route matching conflicts
 */
router.get('/me', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;

    const result = await getProfile(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(404).json(result);
    }
  } catch (error) {
    console.error('Get profile endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /profiles/interests
 * Get user interests
 * MUST be defined BEFORE /:userId route to avoid route matching conflicts
 */
router.get('/interests', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;

    const result = await getUserInterests(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(404).json(result);
    }
  } catch (error) {
    console.error('Get interests endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /profiles/:userId
 * Get user profile by ID
 * Requires authentication to view any profile
 */
router.get('/:userId', authMiddleware, async (req: Request, res: Response) => {
  try {
    const { userId } = req.params;

    const result = await getProfile(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(404).json(result);
    }
  } catch (error) {
    console.error('Get profile endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * PUT /profiles/me
 * Update current user's profile
 */
router.put('/me', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;
    const { age, bio, location, relationshipPreferences } = req.body;

    const result = await updateProfile(userId, {
      age,
      bio,
      location,
      relationshipPreferences,
    });

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Update profile endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * POST /profiles/interests
 * Add interest to profile
 */
router.post('/interests', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;
    const { interest } = req.body;

    if (!interest) {
      return res.status(400).json({
        success: false,
        message: 'Interest is required',
      });
    }

    const result = await addInterest(userId, interest);

    if (result.success) {
      return res.status(201).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Add interest endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * DELETE /profiles/interests/:interestId
 * Remove interest from profile
 */
router.delete(
  '/interests/:interestId',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const { interestId } = req.params;

      const result = await removeInterest(interestId);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Remove interest endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

export default router;
