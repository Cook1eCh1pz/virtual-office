/**
 * Validation utilities for input sanitization and verification
 */

/**
 * Validate email format
 */
export function isValidEmail(email: string): boolean {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email) && email.length <= 255;
}

/**
 * Validate password strength
 */
export function validatePassword(password: string): {
  valid: boolean;
  message: string;
} {
  if (password.length < 8) {
    return {
      valid: false,
      message: 'Password must be at least 8 characters long',
    };
  }

  if (!/[a-z]/.test(password)) {
    return {
      valid: false,
      message: 'Password must contain at least one lowercase letter',
    };
  }

  if (!/[A-Z]/.test(password)) {
    return {
      valid: false,
      message: 'Password must contain at least one uppercase letter',
    };
  }

  if (!/[0-9]/.test(password)) {
    return {
      valid: false,
      message: 'Password must contain at least one number',
    };
  }

  return {
    valid: true,
    message: 'Password is valid',
  };
}

/**
 * Validate age is within acceptable range (18-120)
 */
export function isValidAge(age: number): boolean {
  return age >= 18 && age <= 120;
}

/**
 * Sanitize string input to prevent XSS
 */
export function sanitizeString(input: string): string {
  return input
    .trim()
    .replace(/[<>]/g, '')
    .substring(0, 1000);
}

/**
 * Validate MBTI type format
 */
export function isValidMBTIType(type: string): boolean {
  const mbtiRegex = /^[EI][SN][TF][JP]$/;
  return mbtiRegex.test(type);
}

/**
 * Validate role
 */
export function isValidRole(role: string): boolean {
  const validRoles = [
    'caretaker',
    'kitten',
    'therapist',
    'daddy',
    'mommy',
    'pet',
    'mental support',
    'custom',
  ];
  return validRoles.includes(role.toLowerCase());
}

/**
 * Validate relationship preference
 */
export function isValidRelationshipPreference(preference: string): boolean {
  const validPreferences = ['casual', 'casual dating', 'serious', 'serious relationship', 'friendship', 'roleplay/online'];
  return validPreferences.includes(preference.toLowerCase());
}

/**
 * Validate report reason
 */
export function isValidReportReason(reason: string): boolean {
  const validReasons = [
    'harassment',
    'inappropriate content',
    'underage',
    'predatory behavior',
    'other',
  ];
  return validReasons.includes(reason.toLowerCase());
}

/**
 * Validate location string (city/area level)
 */
export function isValidLocation(location: string): boolean {
  return location.length > 0 && location.length <= 255;
}

/**
 * Validate bio text
 */
export function isValidBio(bio: string): boolean {
  return bio.length > 0 && bio.length <= 5000;
}

/**
 * Validate interest name
 */
export function isValidInterestName(interest: string): boolean {
  return interest.length > 0 && interest.length <= 100;
}
