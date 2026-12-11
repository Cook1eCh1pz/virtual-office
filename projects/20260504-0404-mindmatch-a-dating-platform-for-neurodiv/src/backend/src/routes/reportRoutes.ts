/**
 * User reporting and safety system routes
 */

import express, { Request, Response } from 'express';
import { authMiddleware } from '../middleware/authMiddleware';
import {
  reportUser,
  getAllReports,
  getUserReports,
  updateReportStatus,
  getReportDetails,
  getReportStatistics,
} from '../services/reportService';

const router = express.Router();

/**
 * POST /reports
 * Report a user
 */
router.post('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const reporterId = (req as any).user.id;
    const { reportedId, reason, message } = req.body;

    if (!reportedId || !reason) {
      return res.status(400).json({
        success: false,
        message: 'reportedId and reason are required',
      });
    }

    const result = await reportUser({
      reporterId,
      reportedId,
      reason,
      message,
    });

    if (result.success) {
      return res.status(201).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Report user endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /reports
 * Get all reports (admin only)
 */
router.get('/', authMiddleware, async (req: Request, res: Response) => {
  try {
    const { status, limit = 20, offset = 0 } = req.query;

    const result = await getAllReports(
      status as string | undefined,
      parseInt(limit as string) || 20,
      parseInt(offset as string) || 0
    );

    if (result.success) {
      return res.status(200).json(result);
    } else {
      return res.status(400).json(result);
    }
  } catch (error) {
    console.error('Get all reports endpoint error:', error);
    return res.status(500).json({
      success: false,
      message: 'Internal server error',
    });
  }
});

/**
 * GET /reports/user/:userId
 * Get reports about a specific user
 */
router.get(
  '/user/:userId',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const { userId } = req.params;

      const result = await getUserReports(userId);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Get user reports endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

/**
 * GET /reports/:reportId
 * Get report details
 */
router.get(
  '/:reportId',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const { reportId } = req.params;

      const result = await getReportDetails(reportId);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(404).json(result);
      }
    } catch (error) {
      console.error('Get report details endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

/**
 * PUT /reports/:reportId/status
 * Update report status (admin only)
 */
router.put(
  '/:reportId/status',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const { reportId } = req.params;
      const { status, resolution } = req.body;

      if (!status) {
        return res.status(400).json({
          success: false,
          message: 'status is required',
        });
      }

      const result = await updateReportStatus(reportId, status, resolution);

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Update report status endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

/**
 * GET /reports/statistics
 * Get report statistics (admin only)
 */
router.get(
  '/statistics',
  authMiddleware,
  async (req: Request, res: Response) => {
    try {
      const result = await getReportStatistics();

      if (result.success) {
        return res.status(200).json(result);
      } else {
        return res.status(400).json(result);
      }
    } catch (error) {
      console.error('Get report statistics endpoint error:', error);
      return res.status(500).json({
        success: false,
        message: 'Internal server error',
      });
    }
  }
);

export default router;
