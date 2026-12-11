import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export interface SwipeInput {
  swiperId: string;
  swipedId: string;
  direction: 'like' | 'pass';
}

export interface SwipeResponse {
  success: boolean;
  message: string;
  data?: any;
}

/**
 * Record a swipe
 */
export async function recordSwipe(input: SwipeInput): Promise<SwipeResponse> {
  try {
    if (input.swiperId === input.swipedId) {
      return { success: false, message: 'Cannot swipe on yourself' };
    }

    const existingSwipe = await prisma.swipe.findUnique({
      where: {
        swiperId_swipedId: {
          swiperId: input.swiperId,
          swipedId: input.swipedId,
        },
      },
    });

    if (existingSwipe) {
      return { success: false, message: 'You have already swiped on this user' };
    }

    const swipe = await prisma.swipe.create({
      data: {
        swiperId: input.swiperId,
        swipedId: input.swipedId,
        direction: input.direction,
      },
    });

    let isMatch = false;
    if (input.direction === 'like') {
      const reverseSwipe = await prisma.swipe.findUnique({
        where: {
          swiperId_swipedId: {
            swiperId: input.swipedId,
            swipedId: input.swiperId,
          },
        },
      });

      if (reverseSwipe && reverseSwipe.direction === 'like') {
        isMatch = true;
      }
    }

    return {
      success: true,
      message: isMatch ? "It's a match!" : 'Swipe recorded',
      data: { swipe, isMatch },
    };
  } catch (error) {
    console.error('Record swipe error:', error);
    return { success: false, message: 'Failed to record swipe' };
  }
}

/**
 * Get user's swipes
 */
export async function getUserSwipes(userId: string): Promise<SwipeResponse> {
  try {
    const swipes = await prisma.swipe.findMany({
      where: { swiperId: userId },
      include: {
        swiped: {
          select: {
            id: true,
            email: true,
            profile: {
              select: {
                id: true,
                role: true,
                age: true,
                location: true,
              },
            },
          },
        },
      },
      orderBy: { createdAt: 'desc' },
    });

    return { success: true, message: 'Swipes retrieved successfully', data: swipes };
  } catch (error) {
    console.error('Get swipes error:', error);
    return { success: false, message: 'Failed to retrieve swipes' };
  }
}

/**
 * Get user's matches (mutual swipes)
 */
export async function getUserMatches(userId: string): Promise<SwipeResponse> {
  try {
    const userLikeSwipes = await prisma.swipe.findMany({
      where: {
        swiperId: userId,
        direction: 'like',
      },
      include: {
        swiped: {
          select: {
            id: true,
            email: true,
            profile: {
              include: {
                interests: true,
                photos: {
                  where: { isVisible: true },
                },
              },
            },
          },
        },
      },
    });

    const swipedUserIds = userLikeSwipes.map((s) => s.swipedId);

    const mutualSwipes = await prisma.swipe.findMany({
      where: {
        swiperId: { in: swipedUserIds },
        swipedId: userId,
        direction: 'like',
      },
    });

    const mutualMatchIds = new Set(mutualSwipes.map((s) => s.swiperId));

    const mutualMatches = userLikeSwipes.filter((match) =>
      mutualMatchIds.has(match.swipedId)
    );

    return { success: true, message: 'Matches retrieved successfully', data: mutualMatches };
  } catch (error) {
    console.error('Get matches error:', error);
    return { success: false, message: 'Failed to retrieve matches' };
  }
}

/**
 * Undo last swipe
 */
export async function undoSwipe(
  userId: string,
  swipedId: string
): Promise<SwipeResponse> {
  try {
    const swipe = await prisma.swipe.findUnique({
      where: {
        swiperId_swipedId: {
          swiperId: userId,
          swipedId: swipedId,
        },
      },
    });

    if (!swipe) {
      return { success: false, message: 'Swipe not found' };
    }

    await prisma.swipe.delete({
      where: {
        swiperId_swipedId: {
          swiperId: userId,
          swipedId: swipedId,
        },
      },
    });

    return { success: true, message: 'Swipe undone' };
  } catch (error) {
    console.error('Undo swipe error:', error);
    return { success: false, message: 'Failed to undo swipe' };
  }
}

/**
 * Get swipe statistics
 */
export async function getSwipeStats(userId: string): Promise<SwipeResponse> {
  try {
    const allSwipes = await prisma.swipe.findMany({
      where: { swiperId: userId },
    });

    const totalSwipes = allSwipes.length;
    const likeSwipes = allSwipes.filter((s) => s.direction === 'like').length;
    const passSwipes = totalSwipes - likeSwipes;

    const likeSwipeIds = allSwipes
      .filter((s) => s.direction === 'like')
      .map((s) => s.swipedId);

    const mutualMatches = await prisma.swipe.findMany({
      where: {
        swiperId: { in: likeSwipeIds },
        swipedId: userId,
        direction: 'like',
      },
    });

    return {
      success: true,
      message: 'Statistics retrieved',
      data: {
        totalSwipes,
        likeSwipes,
        passSwipes,
        matchCount: mutualMatches.length,
        likePercentage:
          totalSwipes > 0 ? Math.round((likeSwipes / totalSwipes) * 100) : 0,
      },
    };
  } catch (error) {
    console.error('Get swipe stats error:', error);
    return { success: false, message: 'Failed to retrieve statistics' };
  }
}
