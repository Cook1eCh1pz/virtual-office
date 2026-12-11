/**
 * Database configuration and connection
 */

import { PrismaClient } from '@prisma/client';
import { logger } from '../utils/logger';

let prisma: PrismaClient;

/**
 * Get or create Prisma client singleton
 */
export function getPrismaClient(): PrismaClient {
  if (!prisma) {
    prisma = new PrismaClient({
      log:
        process.env.NODE_ENV === 'development'
          ? ['query', 'error', 'warn']
          : ['error'],
    });

    // Handle disconnect on process termination
    process.on('SIGINT', async () => {
      await prisma.$disconnect();
      process.exit(0);
    });

    logger.info('Prisma client initialized');
  }

  return prisma;
}

/**
 * Disconnect Prisma client
 */
export async function disconnectDatabase(): Promise<void> {
  if (prisma) {
    await prisma.$disconnect();
    logger.info('Database disconnected');
  }
}
