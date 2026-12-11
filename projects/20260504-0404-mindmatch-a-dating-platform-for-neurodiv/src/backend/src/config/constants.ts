/**
 * Application constants
 */

// Authentication
export const SALT_ROUNDS = 10;
export const JWT_EXPIRATION = '7d';
export const TOKEN_EXPIRATION_MS = 24 * 60 * 60 * 1000; // 24 hours

// Validation
export const MIN_PASSWORD_LENGTH = 8;
export const MAX_EMAIL_LENGTH = 255;
export const MAX_BIO_LENGTH = 5000;
export const MAX_INTEREST_LENGTH = 100;
export const MAX_LOCATION_LENGTH = 255;
export const MIN_AGE = 18;
export const MAX_AGE = 120;

// MBTI
export const TOTAL_MBTI_QUESTIONS = 16;
export const MBTI_TYPES = [
  'ISTJ', 'ISFJ', 'INFJ', 'INTJ',
  'ISTP', 'ISFP', 'INFP', 'INTP',
  'ESTP', 'ESFP', 'ENFP', 'ENTP',
  'ESTJ', 'ESFJ', 'ENFJ', 'ENTJ',
];

// Roles
export const VALID_ROLES = [
  'caretaker',
  'kitten',
  'therapist',
  'daddy',
  'mommy',
  'pet',
  'mental support',
  'custom',
];

// Relationship Preferences
export const VALID_RELATIONSHIP_PREFERENCES = [
  'casual',
  'serious',
  'friendship',
  'roleplay/online',
];

// Report Reasons
export const VALID_REPORT_REASONS = [
  'harassment',
  'inappropriate content',
  'underage',
  'predatory behavior',
  'other',
];

// Report Status
export const VALID_REPORT_STATUSES = [
  'pending',
  'reviewed',
  'resolved',
  'dismissed',
];

// Swipe Direction
export const VALID_SWIPE_DIRECTIONS = ['like', 'pass'];

// Message Status
export const MESSAGE_STATUS = {
  SENT: 'sent',
  DELIVERED: 'delivered',
  READ: 'read',
};

// Pagination
export const DEFAULT_PAGE = 1;
export const DEFAULT_LIMIT = 20;
export const MAX_LIMIT = 100;
