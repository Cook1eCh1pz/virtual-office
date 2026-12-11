/**
 * Matching algorithm service
 */

import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export interface MatchCandidate {
  userId: string;
  compatibilityScore: number;
  roleCompatibility: number;
  interestMatch: number;
  mbtiCompatibility: number;
  locationMatch: number;
}

export interface MatchingResponse {
  success: boolean;
  message: string;
  candidates?: MatchCandidate[];
}

/**
 * Calculate role compatibility score
 * Complementary roles are ranked higher
 */
function calculateRoleCompatibility(
  userRole: string,
  candidateRole: string
): number {
  // Define role compatibility pairs (higher score = more compatible)
  const compatibilityMatrix: Record<string, Record<string, number>> = {
    caretaker: { kitten: 90, pet: 85, 'mental support': 75 },
    kitten: { caretaker: 90, daddy: 85, mommy: 80 },
    therapist: { 'mental support': 80, pet: 70 },
    daddy: { kitten: 85, pet: 80, 'mental support': 70 },
    mommy: { kitten: 80, pet: 75, 'mental support': 70 },
    pet: { caretaker: 85, daddy: 80, mommy: 75, therapist: 70 },
    'mental support': { caretaker: 75, therapist: 80, daddy: 70, mommy: 70 },
    custom: { custom: 50 },
  };

  return compatibilityMatrix[userRole]?.[candidateRole] || 30;
}

/**
 * Calculate MBTI compatibility score
 * Validates MBTI format before processing
 */
function calculateMBTICompatibility(userMBTI: string, candidateMBTI: string): number {
  if (!userMBTI || !candidateMBTI) return 50;

  // Validate MBTI format (must be exactly 4 characters)
  if (userMBTI.length !== 4 || candidateMBTI.length !== 4) {
    return 50;
  }

  // Same type = high compatibility
  if (userMBTI === candidateMBTI) return 90;

  // Calculate dimension differences
  let matchingDimensions = 0;
  for (let i = 0; i < 4; i++) {
    if (userMBTI[i] === candidateMBTI[i]) {
      matchingDimensions++;
    }
  }

  // Score based on matching dimensions
  return 50 + matchingDimensions * 10;
}

/**
 * Calculate interest match score using keyword matching
 */
function calculateInterestMatch(
  userInterests: string[],
  candidateInterests: string[]
): number {
  if (userInterests.length === 0 || candidateInterests.length === 0) {
    return 50;
  }

  const userInterestsLower = userInterests.map((i) => i.toLowerCase());
  const candidateInterestsLower = candidateInterests.map((i) => i.toLowerCase());

  // Count exact matches
  const exactMatches = userInterestsLower.filter((i) =>
    candidateInterestsLower.includes(i)
  ).length;

  // Count keyword matches (partial)
  let keywordMatches = 0;
  for (const userInterest of userInterestsLower) {
    for (const candidateInterest of candidateInterestsLower) {
      const userWords = userInterest.split(/\s+/);
      const candidateWords = candidateInterest.split(/\s+/);

      for (const userWord of userWords) {
        if (userWord.length > 3 && candidateWords.some((w) => w.includes(userWord))) {
          keywordMatches++;
          break;
        }
      }
    }
  }

  const totalMatches = exactMatches * 2 + keywordMatches;
  const maxPossible = Math.max(userInterests.length, candidateInterests.length) * 2;

  return Math.min(100, Math.round((totalMatches / maxPossible) * 100));
}

/**
 * Calculate location match score
 */
function calculateLocationMatch(userLocation: string, candidateLocation: string): number {
  if (!userLocation || !candidateLocation) return 50;

  // Exact location match
  if (userLocation.toLowerCase() === candidateLocation.toLowerCase()) {
    return 100;
  }

  // Same city (first word)
  const userCity = userLocation.split(',')[0].toLowerCase();
  const candidateCity = candidateLocation.split(',')[0].toLowerCase();

  if (userCity === candidateCity) {
    return 80;
  }

  // Partial match (same region/country)
  if (userLocation.toLowerCase().includes(candidateCity) ||
      candidateLocation.toLowerCase().includes(userCity)) {
    return 60;
  }

  return 30;
}

/**
 * Get matching candidates for a user
 */
export async function getMatchingCandidates(
  userId: string,
  limit: number = 10,
  locationRadius?: string
): Promise<MatchingResponse> {
  try {
    // Get user profile
    const userProfile = await prisma.profile.findUnique({
      where: { userId },
      include: {
        interests: true,
        relationshipPreferences: true,
      },
    });

    if (!userProfile) {
      return {
        success: false,
        message: 'User profile not found',
      };
    }

    // Get all other users' profiles
    const candidates = await prisma.profile.findMany({
      where: {
        userId: { not: userId },
      },
      include: {
        interests: true,
        relationshipPreferences: true,
        user: {
          select: { id: true },
        },
      },
    });

    // Calculate compatibility scores
    const scoredCandidates: MatchCandidate[] = candidates
      .map((candidate) => {
        const userInterestNames = userProfile.interests.map((i) => i.name);
        const candidateInterestNames = candidate.interests.map((i) => i.name);

        const roleScore = calculateRoleCompatibility(
          userProfile.role,
          candidate.role
        );

        const interestScore = calculateInterestMatch(
          userInterestNames,
          candidateInterestNames
        );

        const mbtiScore = calculateMBTICompatibility(
          userProfile.mbtiType || '',
          candidate.mbtiType || ''
        );

        const locationScore = calculateLocationMatch(
          userProfile.location || '',
          candidate.location || ''
        );

        // Weighted average (weights can be configured)
        const weights = {
          role: 0.3,
          interest: 0.3,
          mbti: 0.2,
          location: 0.2,
        };

        const totalScore =
          roleScore * weights.role +
          interestScore * weights.interest +
          mbtiScore * weights.mbti +
          locationScore * weights.location;

        return {
          userId: candidate.userId,
          compatibilityScore: Math.round(totalScore),
          roleCompatibility: roleScore,
          interestMatch: interestScore,
          mbtiCompatibility: mbtiScore,
          locationMatch: locationScore,
        };
      })
      .sort((a, b) => b.compatibilityScore - a.compatibilityScore)
      .slice(0, limit);

    return {
      success: true,
      message: 'Matching candidates retrieved successfully',
      candidates: scoredCandidates,
    };
  } catch (error) {
    console.error('Get matching candidates error:', error);
    return {
      success: false,
      message: 'Failed to get matching candidates',
    };
  }
}

/**
 * Get compatibility score between two users
 */
export async function getCompatibilityScore(
  userId1: string,
  userId2: string
): Promise<{ success: boolean; score?: number; message: string }> {
  try {
    // Validate userId parameters
    if (!userId1 || !userId2) {
      return {
        success: false,
        message: 'Both user IDs are required',
      };
    }

    if (userId1 === userId2) {
      return {
        success: false,
        message: 'Cannot calculate compatibility with yourself',
      };
    }

    const profile1 = await prisma.profile.findUnique({
      where: { userId: userId1 },
      include: { interests: true },
    });

    const profile2 = await prisma.profile.findUnique({
      where: { userId: userId2 },
      include: { interests: true },
    });

    if (!profile1 || !profile2) {
      return {
        success: false,
        message: 'One or both profiles not found',
      };
    }

    const roleScore = calculateRoleCompatibility(profile1.role, profile2.role);
    const interestScore = calculateInterestMatch(
      profile1.interests.map((i) => i.name),
      profile2.interests.map((i) => i.name)
    );
    const mbtiScore = calculateMBTICompatibility(
      profile1.mbtiType || '',
      profile2.mbtiType || ''
    );
    const locationScore = calculateLocationMatch(
      profile1.location || '',
      profile2.location || ''
    );

    const weights = {
      role: 0.3,
      interest: 0.3,
      mbti: 0.2,
      location: 0.2,
    };

    const totalScore =
      roleScore * weights.role +
      interestScore * weights.interest +
      mbtiScore * weights.mbti +
      locationScore * weights.location;

    return {
      success: true,
      score: Math.round(totalScore),
      message: 'Compatibility score calculated',
    };
  } catch (error) {
    console.error('Get compatibility score error:', error);
    return {
      success: false,
      message: 'Failed to calculate compatibility score',
    };
  }
}
