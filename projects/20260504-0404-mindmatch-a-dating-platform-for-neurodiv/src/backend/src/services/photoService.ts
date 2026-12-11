import { PrismaClient } from '@prisma/client';
import fs from 'fs';
import path from 'path';

const prisma = new PrismaClient();

export interface PhotoUploadInput {
  userId: string;
  filename: string;
  fileData: Buffer;
  mimeType: string;
}

export interface PhotoResponse {
  success: boolean;
  message: string;
  photo?: any;
}

// Directory for storing uploaded photos
const UPLOAD_DIR = path.join(process.cwd(), 'uploads', 'photos');

// Ensure upload directory exists
if (!fs.existsSync(UPLOAD_DIR)) {
  fs.mkdirSync(UPLOAD_DIR, { recursive: true });
}

function validatePhotoFile(
  filename: string,
  mimeType: string,
  fileSize: number
): { valid: boolean; error?: string } {
  if (fileSize > 5 * 1024 * 1024) {
    return { valid: false, error: 'File size must not exceed 5MB' };
  }
  const allowedMimes = ['image/jpeg', 'image/png'];
  if (!allowedMimes.includes(mimeType)) {
    return { valid: false, error: 'Only JPEG and PNG files are allowed' };
  }
  const ext = path.extname(filename).toLowerCase();
  if (!['.jpg', '.jpeg', '.png'].includes(ext)) {
    return { valid: false, error: 'Invalid file extension' };
  }
  return { valid: true };
}

export async function uploadPhoto(input: PhotoUploadInput): Promise<PhotoResponse> {
  try {
    const validation = validatePhotoFile(input.filename, input.mimeType, input.fileData.length);
    if (!validation.valid) {
      return { success: false, message: validation.error || 'Invalid photo file' };
    }

    const profile = await prisma.profile.findUnique({ where: { userId: input.userId } });
    if (!profile) {
      return { success: false, message: 'Profile not found' };
    }

    const timestamp = Date.now();
    const randomStr = Math.random().toString(36).substring(7);
    const ext = path.extname(input.filename);
    const storedFilename = `${input.userId}_${timestamp}_${randomStr}${ext}`;

    const filePath = path.join(UPLOAD_DIR, storedFilename);
    fs.writeFileSync(filePath, input.fileData);

    // Get current photo count for ordering
    const photoCount = await prisma.photo.count({ where: { profileId: profile.id } });

    const photo = await prisma.photo.create({
      data: {
        profileId: profile.id,
        url: `/uploads/photos/${storedFilename}`,
        order: photoCount,
        isVisible: false, // Hidden until connection by default
      },
    });

    return { success: true, message: 'Photo uploaded successfully', photo };
  } catch (error) {
    console.error('Upload photo error:', error);
    return { success: false, message: 'Failed to upload photo' };
  }
}

export async function getUserPhotos(userId: string): Promise<PhotoResponse> {
  try {
    const profile = await prisma.profile.findUnique({
      where: { userId },
      include: {
        photos: { orderBy: { order: 'asc' } },
      },
    });

    if (!profile) {
      return { success: false, message: 'Profile not found' };
    }

    return { success: true, message: 'Photos retrieved successfully', photo: profile.photos };
  } catch (error) {
    console.error('Get photos error:', error);
    return { success: false, message: 'Failed to retrieve photos' };
  }
}

export async function deletePhoto(photoId: string, userId: string): Promise<PhotoResponse> {
  try {
    const photo = await prisma.photo.findUnique({
      where: { id: photoId },
      include: { profile: true },
    });

    if (!photo) {
      return { success: false, message: 'Photo not found' };
    }
    if (photo.profile.userId !== userId) {
      return { success: false, message: 'Unauthorized' };
    }

    // Try to delete file from disk
    const filename = photo.url.split('/').pop();
    if (filename) {
      const filePath = path.join(UPLOAD_DIR, filename);
      if (fs.existsSync(filePath)) {
        fs.unlinkSync(filePath);
      }
    }

    await prisma.photo.delete({ where: { id: photoId } });
    return { success: true, message: 'Photo deleted successfully' };
  } catch (error) {
    console.error('Delete photo error:', error);
    return { success: false, message: 'Failed to delete photo' };
  }
}

export async function updatePhotoVisibility(
  photoId: string,
  userId: string,
  isVisible: boolean
): Promise<PhotoResponse> {
  try {
    const photo = await prisma.photo.findUnique({
      where: { id: photoId },
      include: { profile: true },
    });

    if (!photo) {
      return { success: false, message: 'Photo not found' };
    }
    if (photo.profile.userId !== userId) {
      return { success: false, message: 'Unauthorized' };
    }

    const updatedPhoto = await prisma.photo.update({
      where: { id: photoId },
      data: { isVisible },
    });

    return { success: true, message: 'Photo visibility updated', photo: updatedPhoto };
  } catch (error) {
    console.error('Update photo visibility error:', error);
    return { success: false, message: 'Failed to update photo visibility' };
  }
}

export async function getVisiblePhotos(
  viewingUserId: string,
  profileUserId: string
): Promise<PhotoResponse> {
  try {
    // Check for mutual match
    const match = await prisma.match.findFirst({
      where: {
        OR: [
          { user1Id: viewingUserId, user2Id: profileUserId },
          { user1Id: profileUserId, user2Id: viewingUserId },
        ],
        unmatchedAt: null,
      },
    });

    const isMatched = !!match;

    const profile = await prisma.profile.findUnique({
      where: { userId: profileUserId },
    });

    if (!profile) {
      return { success: false, message: 'Profile not found' };
    }

    const photos = await prisma.photo.findMany({
      where: { profileId: profile.id },
      orderBy: { order: 'asc' },
    });

    // If matched, show all photos. Otherwise only visible ones.
    const visiblePhotos = isMatched ? photos : photos.filter((p) => p.isVisible);

    return { success: true, message: 'Photos retrieved successfully', photo: visiblePhotos };
  } catch (error) {
    console.error('Get visible photos error:', error);
    return { success: false, message: 'Failed to retrieve photos' };
  }
}
