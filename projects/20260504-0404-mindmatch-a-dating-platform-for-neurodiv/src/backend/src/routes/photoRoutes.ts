import express, { Request, Response } from 'express';
import { authMiddleware } from '../middleware/authMiddleware';
import {
  uploadPhoto,
  getUserPhotos,
  deletePhoto,
  updatePhotoVisibility,
  getVisiblePhotos,
} from '../services/photoService';

const router = express.Router();

/**
 * POST /photos
 * Upload a new photo
 */
router.post('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;
    const { filename, fileData, mimeType } = req.body;

    if (!filename || !fileData || !mimeType) {
      return res.status(400).json({
        success: false,
        message: 'filename, fileData, and mimeType are required',
      });
    }

    // Convert base64 string to buffer if needed
    let buffer = fileData;
    if (typeof fileData === 'string') {
      buffer = Buffer.from(fileData, 'base64');
    }

    const result = await uploadPhoto({
      userId,
      filename,
      fileData: buffer,
      mimeType,
    });

    if (result.success) {
      return res.status(201).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Upload photo endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /photos
 * Get current user's photos
 */
router.get('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;

    const result = await getUserPhotos(userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(404).json(result);
    }
  } catch (error) {
    console.error('Get photos endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /photos/:userId
 * Get visible photos for a specific user
 */
router.get('/:userId', authMiddleware, async (req: Request, res: Response) => {
  try {
    const viewingUserId = (req as any).user.id;
    const { userId } = req.params;

    const result = await getVisiblePhotos(viewingUserId, userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(404).json(result);
    }
  } catch (error) {
    console.error('Get visible photos endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * DELETE /photos/:photoId
 * Delete a photo - with ownership verification
 */
router.delete('/:photoId', authMiddleware, async (req: Request, res: Response) => {
  try {
    const userId = (req as any).user.id;
    const { photoId } = req.params;

    const result = await deletePhoto(photoId, userId);

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Delete photo endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * PUT /photos/:photoId/visibility
 * Update photo visibility
 */
router.put(
  '/:photoId/visibility',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const userId = (req as any).user.id;
      const { photoId } = req.params;
      const { isVisible } = req.body;

      if (isVisible === undefined) {
        return res.status(400).json({
          success: false,
          message: 'isVisible is required',
        });
      }

      const result = await updatePhotoVisibility(photoId, userId, isVisible);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Update photo visibility endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

export default router;
