/**
 * User reporting and safety system service
 */

import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export interface ReportInput {
  reporterId: string;
  reportedId: string;
  reason: string;
  message?: string;
}

export interface ReportResponse {
  success: boolean;
  message: string;
  data?: any;
}

/**
 * Report a user
 */
export async function reportUser(input: ReportInput): Promise<ReportResponse> {
  try {
    // Check if users exist
    const [reporter, reported] = await Promise.all([
      prisma.user.findUnique({ where: { id: input.reporterId } }),
      prisma.user.findUnique({ where: { id: input.reportedId } }),
    ]);

    if (!reporter || !reported) {
      return {
        success: false,
        message: 'User not found',
      };
    }

    // Validate reason
    const validReasons = [
      'harassment',
      'inappropriate content',
      'underage',
      'predatory behavior',
      'other',
    ];
    if (!validReasons.includes(input.reason.toLowerCase())) {
      return {
        success: false,
        message: 'Invalid report reason',
      };
    }

    // Create report
    const report = await prisma.report.create({
      data: {
        reporterId: input.reporterId,
        reportedId: input.reportedId,
        reason: input.reason,
        message: input.message,
        status: 'pending',
      },
    });

    return {
      success: true,
      message: 'Report submitted successfully',
      data: report,
    };
  } catch (error) {
    console.error('Report user error:', error);
    return {
      success: false,
      message: 'Failed to submit report',
    };
  }
}

/**
 * Get all reports (admin only)
 */
export async function getAllReports(
  status?: string,
  limit: number = 20,
  offset: number = 0
): Promise<ReportResponse> {
  try {
    const reports = await prisma.report.findMany({
      where: status ? { status } : {},
      include: {
        reporter: { select: { id: true, email: true } },
        reported: { select: { id: true, email: true } },
      },
      orderBy: { createdAt: 'desc' },
      skip: offset,
      take: limit,
    });

    const total = await prisma.report.count({
      where: status ? { status } : {},
    });

    return {
      success: true,
      message: 'Reports retrieved successfully',
      data: {
        reports,
        pagination: {
          total,
          offset,
          limit,
        },
      },
    };
  } catch (error) {
    console.error('Get all reports error:', error);
    return {
      success: false,
      message: 'Failed to retrieve reports',
    };
  }
}

/**
 * Get reports about a specific user
 */
export async function getUserReports(reportedId: string): Promise<ReportResponse> {
  try {
    const reports = await prisma.report.findMany({
      where: { reportedId },
      include: {
        reporter: { select: { id: true, email: true } },
      },
      orderBy: { createdAt: 'desc' },
    });

    return {
      success: true,
      message: 'User reports retrieved successfully',
      data: reports,
    };
  } catch (error) {
    console.error('Get user reports error:', error);
    return {
      success: false,
      message: 'Failed to retrieve user reports',
    };
  }
}

/**
 * Update report status (admin only)
 */
export async function updateReportStatus(
  reportId: string,
  status: string,
  resolution?: string
): Promise<ReportResponse> {
  try {
    const validStatuses = ['pending', 'reviewed', 'resolved', 'dismissed'];
    if (!validStatuses.includes(status)) {
      return {
        success: false,
        message: 'Invalid status',
      };
    }

    const report = await prisma.report.update({
      where: { id: reportId },
      data: {
        status,
        resolution,
        updatedAt: new Date(),
      },
    });

    return {
      success: true,
      message: 'Report status updated successfully',
      data: report,
    };
  } catch (error) {
    console.error('Update report status error:', error);
    return {
      success: false,
      message: 'Failed to update report status',
    };
  }
}

/**
 * Get report details
 */
export async function getReportDetails(reportId: string): Promise<ReportResponse> {
  try {
    const report = await prisma.report.findUnique({
      where: { id: reportId },
      include: {
        reporter: { select: { id: true, email: true } },
        reported: { select: { id: true, email: true } },
      },
    });

    if (!report) {
      return {
        success: false,
        message: 'Report not found',
      };
    }

    return {
      success: true,
      message: 'Report details retrieved successfully',
      data: report,
    };
  } catch (error) {
    console.error('Get report details error:', error);
    return {
      success: false,
      message: 'Failed to retrieve report details',
    };
  }
}

/**
 * Get report statistics
 */
export async function getReportStatistics(): Promise<ReportResponse> {
  try {
    const [totalReports, pendingReports, reviewedReports, resolvedReports] =
      await Promise.all([
        prisma.report.count(),
        prisma.report.count({ where: { status: 'pending' } }),
        prisma.report.count({ where: { status: 'reviewed' } }),
        prisma.report.count({ where: { status: 'resolved' } }),
      ]);

    // Get most reported users
    const mostReportedUsers = await prisma.report.groupBy({
      by: ['reportedId'],
      _count: { reportedId: true },
      orderBy: { _count: { reportedId: 'desc' } },
      take: 10,
    });

    return {
      success: true,
      message: 'Report statistics retrieved successfully',
      data: {
        totalReports,
        pendingReports,
        reviewedReports,
        resolvedReports,
        mostReportedUsers,
      },
    };
  } catch (error) {
    console.error('Get report statistics error:', error);
    return {
      success: false,
      message: 'Failed to retrieve report statistics',
    };
  }
}
