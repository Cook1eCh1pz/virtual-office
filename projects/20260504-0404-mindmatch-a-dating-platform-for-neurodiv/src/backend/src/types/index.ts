/**
 * Type definitions for MindMatch backend
 */

export interface JWTPayload {
  id: string;
  email: string;
  iat?: number;
  exp?: number;
}

export interface ApiResponse<T = any> {
  success: boolean;
  message: string;
  data?: T;
  error?: string;
}

export interface PaginationQuery {
  page?: number;
  limit?: number;
  sort?: string;
  order?: 'asc' | 'desc';
}

export interface PaginatedResponse<T> extends ApiResponse {
  data?: T[];
  pagination?: {
    page: number;
    limit: number;
    total: number;
    totalPages: number;
  };
}

export type RelationshipPreferenceType = 'casual' | 'serious' | 'friendship' | 'roleplay/online';

export type RoleType = 'caretaker' | 'kitten' | 'therapist' | 'daddy' | 'mommy' | 'pet' | 'mental support' | 'custom';

export type ReportReason = 'harassment' | 'inappropriate content' | 'underage' | 'predatory behavior' | 'other';

export type ReportStatus = 'pending' | 'reviewed' | 'resolved' | 'dismissed';

export type SwipeDirection = 'like' | 'pass';
