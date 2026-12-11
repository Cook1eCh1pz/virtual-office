import { PrismaClient } from '@prisma/client';
import {
  isValidRole,
  isValidAge,
  isValidBio,
  isValidLocation,
  isValidInterestName,
  isValidRelationshipPreference,
} from '../utils/validators';

const prisma = new PrismaClient();

export interface CreateProfileInput {
  userId: string;
  role: string;
  age?: number;
  bio?: string;
  location?: string;
  relationshipPreferences: string[];
}

export interface UpdateProfileInput {
  age?: number;
  bio?: string;
  location?: string;
  relationshipPreferences?: string[];
}

export interface ProfileResponse {
  success: boolean;
  message: string;
  profile?: any;
}

/**
 * Create a new user profile
 */
export async function createProfile(
  input: CreateProfileInput
): Promise<ProfileResponse> {
  try {
    // Check if profile already exists
    const existingProfile = await prisma.profile.findUnique({
      where: { userId: input.userId },
    });

    if (existingProfile) {
      return {
        success: false,
        message: 'Profile already exists for this user',
      };
    }

    // Validate role
    if (!isValidRole(input.role)) {
      return {
        success: false,
        message: 'Invalid role. Must be one of: caretaker, kitten, therapist, daddy, mommy, pet, mental support, custom',
      };
    }

    // Validate age if provided
    if (input.age !== undefined && !isValidAge(input.age)) {
      return {
        success: false,
        message: 'Age must be between 18 and 120',
      };
    }

    // Validate bio if provided
    if (input.bio && !isValidBio(input.bio)) {
      return {
        success: false,
        message: 'Bio must be between 1 and 5000 characters',
      };
    }

    // Validate location if provided
    if (input.location && !isValidLocation(input.location)) {
      return {
        success: false,
        message: 'Location must be between 1 and 255 characters',
      };
    }

    // Validate relationship preferences
    for (const pref of input.relationshipPreferences) {
      if (!isValidRelationshipPreference(pref)) {
        return {
          success: false,
          message: 'Invalid relationship preference. Must be one of: casual, serious, friendship, roleplay/online',
        };
      }
    }

    // Create profile with relationship preferences using transaction
    const profile = await prisma.profile.create({
      data: {
        userId: input.userId,
        role: input.role,
        age: input.age,
        bio: input.bio,
        location: input.location,
        relationshipPreferences: {
          create: input.relationshipPreferences.map((pref) => ({
            preference: pref,
          })),
        },
      },
      include: {
        relationshipPreferences: true,
      },
    });

    return {
      success: true,
      message: 'Profile created successfully',
      profile,
    };
  } catch (error) {
    console.error('Create profile error:', error);
    return {
      success: false,
      message: 'Failed to create profile',
    };
  }
}

/**
 * Get user profile
 */
export async function getProfile(userId: string): Promise<ProfileResponse> {
  try {
    const profile = await prisma.profile.findUnique({
      where: { userId },
      include: {
        interests: true,
        relationshipPreferences: true,
      },
    });

    if (!profile) {
      return {
        success: false,
        message: 'Profile not found',
      };
    }

    return {
      success: true,
      message: 'Profile retrieved successfully',
      profile,
    };
  } catch (error) {
    console.error('Get profile error:', error);
    return {
      success: false,
      message: 'Failed to retrieve profile',
    };
  }
}

/**
 * Update user profile
 */
export async function updateProfile(
  userId: string,
  input: UpdateProfileInput
): Promise<ProfileResponse> {
  try {
    const profile = await prisma.profile.findUnique({
      where: { userId },
    });

    if (!profile) {
      return {
        success: false,
        message: 'Profile not found',
      };
    }

    // Validate age if provided
    if (input.age !== undefined && !isValidAge(input.age)) {
      return {
        success: false,
        message: 'Age must be between 18 and 120',
      };
    }

    // Validate bio if provided
    if (input.bio !== undefined && input.bio && !isValidBio(input.bio)) {
      return {
        success: false,
        message: 'Bio must be between 1 and 5000 characters',
      };
    }

    // Validate location if provided
    if (input.location !== undefined && input.location && !isValidLocation(input.location)) {
      return {
        success: false,
        message: 'Location must be between 1 and 255 characters',
      };
    }

    // Validate relationship preferences if provided
    if (input.relationshipPreferences) {
      for (const pref of input.relationshipPreferences) {
        if (!isValidRelationshipPreference(pref)) {
          return {
            success: false,
            message: 'Invalid relationship preference. Must be one of: casual, serious, friendship, roleplay/online',
          };
        }
      }

      // Delete existing preferences
      await prisma.relationshipPreference.deleteMany({
        where: { profileId: profile.id },
      });

      // Create new preferences
      await prisma.relationshipPreference.createMany({
        data: input.relationshipPreferences.map((pref) => ({
          profileId: profile.id,
          preference: pref,
        })),
      });
    }

    // Update profile
    const updatedProfile = await prisma.profile.update({
      where: { userId },
      data: {
        age: input.age !== undefined ? input.age : profile.age,
        bio: input.bio !== undefined ? input.bio : profile.bio,
        location: input.location !== undefined ? input.location : profile.location,
      },
      include: {
        interests: true,
        relationshipPreferences: true,
      },
    });

    return {
      success: true,
      message: 'Profile updated successfully',
      profile: updatedProfile,
    };
  } catch (error) {
    console.error('Update profile error:', error);
    return {
      success: false,
      message: 'Failed to update profile',
    };
  }
}

/**
 * Add interest to profile
 */
export async function addInterest(
  userId: string,
  interestName: string
): Promise<ProfileResponse> {
  try {
    const profile = await prisma.profile.findUnique({
      where: { userId },
    });

    if (!profile) {
      return {
        success: false,
        message: 'Profile not found',
      };
    }

    // Validate interest name
    if (!isValidInterestName(interestName)) {
      return {
        success: false,
        message: 'Interest must be between 1 and 100 characters',
      };
    }

    const interest = await prisma.interest.create({
      data: {
        profileId: profile.id,
        name: interestName,
      },
    });

    return {
      success: true,
      message: 'Interest added successfully',
      profile: interest,
    };
  } catch (error) {
    console.error('Add interest error:', error);
    return {
      success: false,
      message: 'Failed to add interest',
    };
  }
}

/**
 * Remove interest from profile
 */
export async function removeInterest(interestId: string): Promise<ProfileResponse> {
  try {
    const interest = await prisma.interest.findUnique({
      where: { id: interestId },
    });

    if (!interest) {
      return {
        success: false,
        message: 'Interest not found',
      };
    }

    await prisma.interest.delete({
      where: { id: interestId },
    });

    return {
      success: true,
      message: 'Interest removed successfully',
    };
  } catch (error) {
    console.error('Remove interest error:', error);
    return {
      success: false,
      message: 'Failed to remove interest',
    };
  }
}

/**
 * Get user interests
 */
export async function getUserInterests(userId: string): Promise<ProfileResponse> {
  try {
    const profile = await prisma.profile.findUnique({
      where: { userId },
      include: {
        interests: true,
      },
    });

    if (!profile) {
      return {
        success: false,
        message: 'Profile not found',
      };
    }

    return {
      success: true,
      message: 'Interests retrieved successfully',
      profile: profile.interests,
    };
  } catch (error) {
    console.error('Get interests error:', error);
    return {
      success: false,
      message: 'Failed to retrieve interests',
    };
  }
}
