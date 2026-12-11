/**
 * User blocking and privacy control service
 */

import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export interface BlockResponse {
  success: boolean;
  message: string;
  data?: any;
}

/**
 * Block a user
 */
export async function blockUser(
  blockerId: string,
  blockedId: string
): Promise<BlockResponse> {
  try {
    // Check if users exist
    const [blocker, blocked] = await Promise.all([
      prisma.user.findUnique({ where: { id: blockerId } }),
      prisma.user.findUnique({ where: { id: blockedId } }),
    ]);

    if (!blocker || !blocked) {
      return {
        success: false,
        message: 'User not found',
      };
    }

    // Check if already blocked
    const existingBlock = await prisma.block.findUnique({
      where: {
        blockerId_blockedId: {
          blockerId,
          blockedId,
        },
      },
    });

    if (existingBlock) {
      return {
        success: false,
        message: 'User already blocked',
      };
    }

    // Create block
    const block = await prisma.block.create({
      data: {
        blockerId,
        blockedId,
      },
    });

    return {
      success: true,
      message: 'User blocked successfully',
      data: block,
    };
  } catch (error) {
    console.error('Block user error:', error);
    return {
      success: false,
      message: 'Failed to block user',
    };
  }
}

/**
 * Unblock a user
 */
export async function unblockUser(
  blockerId: string,
  blockedId: string
): Promise<BlockResponse> {
  try {
    const block = await prisma.block.findUnique({
      where: {
        blockerId_blockedId: {
          blockerId,
          blockedId,
        },
      },
    });

    if (!block) {
      return {
        success: false,
        message: 'Block not found',
      };
    }

    await prisma.block.delete({
      where: {
        blockerId_blockedId: {
          blockerId,
          blockedId,
        },
      },
    });

    return {
      success: true,
      message: 'User unblocked successfully',
    };
  } catch (error) {
    console.error('Unblock user error:', error);
    return {
      success: false,
      message: 'Failed to unblock user',
    };
  }
}

/**
 * Get user's blocked list
 */
export async function getBlockedList(userId: string): Promise<BlockResponse> {
  try {
    const blocks = await prisma.block.findMany({
      where: { blockerId: userId },
      include: {
        blocked: {
          select: { id: true, email: true },
        },
      },
    });

    const blockedUsers = blocks.map((block) => ({
      blockedId: block.blocked.id,
      blockedEmail: block.blocked.email,
      blockedAt: block.createdAt,
    }));

    return {
      success: true,
      message: 'Blocked list retrieved successfully',
      data: blockedUsers,
    };
  } catch (error) {
    console.error('Get blocked list error:', error);
    return {
      success: false,
      message: 'Failed to retrieve blocked list',
    };
  }
}

/**
 * Check if user is blocked
 */
export async function isUserBlocked(
  blockerId: string,
  blockedId: string
): Promise<{ success: boolean; isBlocked: boolean; message: string }> {
  try {
    const block = await prisma.block.findUnique({
      where: {
        blockerId_blockedId: {
          blockerId,
          blockedId,
        },
      },
    });

    return {
      success: true,
      isBlocked: !!block,
      message: block ? 'User is blocked' : 'User is not blocked',
    };
  } catch (error) {
    console.error('Check block status error:', error);
    return {
      success: false,
      isBlocked: false,
      message: 'Failed to check block status',
    };
  }
}
