import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

export interface MBTIQuestion {
  questionNumber: number;
  text: string;
  optionA: string;
  optionB: string;
}

export interface MBTIResponse {
  success: boolean;
  message: string;
  data?: any;
}

export interface AssessmentInput {
  userId: string;
  responses: Record<string, 'A' | 'B'>;
}

/**
 * Initialize MBTI questions in database
 */
export async function initializeMBTIQuestions(): Promise<MBTIResponse> {
  try {
    // Check if questions already exist
    const existingCount = await prisma.mBTIQuestion.count();
    if (existingCount > 0) {
      return {
        success: true,
        message: 'MBTI questions already initialized',
      };
    }

    const questions: MBTIQuestion[] = [
      {
        questionNumber: 1,
        text: 'At a party, do you interact with many, including strangers, or do you interact with a few, known to you?',
        optionA: 'Interact with many, including strangers',
        optionB: 'Interact with a few, known to me',
      },
      {
        questionNumber: 2,
        text: 'Is it worse to be in the clouds all the time or to be in a rut?',
        optionA: 'In the clouds all the time',
        optionB: 'In a rut',
      },
      {
        questionNumber: 3,
        text: 'Which appeals to you more?',
        optionA: 'Practical importance',
        optionB: 'Symbolic significance',
      },
      {
        questionNumber: 4,
        text: 'Are you more drawn to making a practical decision quickly or exploring many options?',
        optionA: 'Making a practical decision quickly',
        optionB: 'Exploring many options',
      },
      {
        questionNumber: 5,
        text: 'In your social groups do you',
        optionA: 'Keep abreast of other people\'s happenings and their feelings about each other',
        optionB: 'Get behind on the news about people',
      },
      {
        questionNumber: 6,
        text: 'When taking a trip, would you prefer to',
        optionA: 'Plan every detail in advance',
        optionB: 'Decide what to do as you go',
      },
      {
        questionNumber: 7,
        text: 'Does the idea of making up conversations as you go along with a group sound',
        optionA: 'Enjoyable and energizing',
        optionB: 'Uncomfortable and exhausting',
      },
      {
        questionNumber: 8,
        text: 'Are you more interested in',
        optionA: 'What is real and can be verified as fact',
        optionB: 'What could be possible or theoretically interesting',
      },
      {
        questionNumber: 9,
        text: 'In making decisions, do you find yourself talking more about',
        optionA: 'Objective pros and cons of a situation',
        optionB: 'How the decision might affect the people involved',
      },
      {
        questionNumber: 10,
        text: 'Do you prefer to work',
        optionA: 'To deadlines',
        optionB: 'Just whenever',
      },
      {
        questionNumber: 11,
        text: 'Do you tend to have',
        optionA: 'Lots of friends with brief conversations',
        optionB: 'Few friends with deep conversations',
      },
      {
        questionNumber: 12,
        text: 'Which is more admirable: a person of',
        optionA: 'Clearly practical judgment',
        optionB: 'Imaginative insight',
      },
      {
        questionNumber: 13,
        text: 'Are you more frequently',
        optionA: 'A practical realist',
        optionB: 'A dreamer',
      },
      {
        questionNumber: 14,
        text: 'Which seems the greater fault: to be',
        optionA: 'Too passionate',
        optionB: 'Too objective',
      },
      {
        questionNumber: 15,
        text: 'Do you prefer things to be',
        optionA: 'Settled and decided',
        optionB: 'Unsettled and undecided',
      },
      {
        questionNumber: 16,
        text: 'In phoning, do you',
        optionA: 'Enjoy it; rarely let calls go unreturned',
        optionB: 'Tend to let calls go unanswered for days',
      },
    ];

    // Create questions with scoring weights
    for (const q of questions) {
      const weights = calculateWeights(q.questionNumber);

      await prisma.mBTIQuestion.create({
        data: {
          questionNumber: q.questionNumber,
          text: q.text,
          optionA: q.optionA,
          optionB: q.optionB,
          weightA: JSON.stringify(weights.optionA),
          weightB: JSON.stringify(weights.optionB),
        },
      });
    }

    return {
      success: true,
      message: 'MBTI questions initialized successfully',
    };
  } catch (error) {
    console.error('Initialize MBTI questions error:', error);
    return {
      success: false,
      message: 'Failed to initialize MBTI questions',
    };
  }
}

/**
 * Get all MBTI questions
 */
export async function getMBTIQuestions(): Promise<MBTIResponse> {
  try {
    const questions = await prisma.mBTIQuestion.findMany({
      orderBy: { questionNumber: 'asc' },
      select: {
        id: true,
        questionNumber: true,
        text: true,
        optionA: true,
        optionB: true,
      },
    });

    return {
      success: true,
      message: 'Questions retrieved successfully',
      data: questions,
    };
  } catch (error) {
    console.error('Get MBTI questions error:', error);
    return {
      success: false,
      message: 'Failed to retrieve questions',
    };
  }
}

/**
 * Submit MBTI assessment
 */
export async function submitAssessment(
  input: AssessmentInput
): Promise<MBTIResponse> {
  try {
    // Validate that all 16 questions are answered
    const answeredQuestions = Object.keys(input.responses).length;
    if (answeredQuestions !== 16) {
      return {
        success: false,
        message: `All 16 questions must be answered. You answered ${answeredQuestions}.`,
      };
    }

    // Validate that all responses are A or B
    for (let i = 1; i <= 16; i++) {
      const response = input.responses[i];
      if (!response || (response !== 'A' && response !== 'B')) {
        return {
          success: false,
          message: `Question ${i} has invalid response. Must be A or B.`,
        };
      }
    }

    // Calculate MBTI type from responses
    const { mbtiType, scores } = calculateMBTIType(input.responses);

    // Store assessment
    const assessment = await prisma.mBTIAssessment.create({
      data: {
        userId: input.userId,
        responses: JSON.stringify(input.responses),
        mbtiType,
        eScore: scores.E,
        sScore: scores.S,
        tScore: scores.T,
        jScore: scores.J,
      },
    });

    // Update user profile with MBTI type
    const profile = await prisma.profile.findUnique({
      where: { userId: input.userId },
    });

    if (profile) {
      await prisma.profile.update({
        where: { id: profile.id },
        data: {
          mbtiType,
          mbtiScore: Math.round((scores.E + scores.S + scores.T + scores.J) / 4),
        },
      });
    }

    return {
      success: true,
      message: 'Assessment submitted successfully',
      data: {
        mbtiType,
        scores,
        assessment,
      },
    };
  } catch (error) {
    console.error('Submit assessment error:', error);
    return {
      success: false,
      message: 'Failed to submit assessment',
    };
  }
}

/**
 * Get user MBTI assessment
 */
export async function getUserAssessment(userId: string): Promise<MBTIResponse> {
  try {
    const assessment = await prisma.mBTIAssessment.findFirst({
      where: { userId },
      orderBy: { createdAt: 'desc' },
    });

    if (!assessment) {
      return {
        success: false,
        message: 'No assessment found for user',
      };
    }

    return {
      success: true,
      message: 'Assessment retrieved successfully',
      data: assessment,
    };
  } catch (error) {
    console.error('Get user assessment error:', error);
    return {
      success: false,
      message: 'Failed to retrieve assessment',
    };
  }
}

/**
 * Calculate MBTI type from responses
 */
function calculateMBTIType(
  responses: Record<string, 'A' | 'B'>
): {
  mbtiType: string;
  scores: Record<string, number>;
} {
  const scores = {
    E: 0,
    I: 0,
    S: 0,
    N: 0,
    T: 0,
    F: 0,
    J: 0,
    P: 0,
  };

  // Question mapping to dimensions
  // Each question contributes to one dimension pair
  const questionMap: Record<number, string[]> = {
    1: ['E', 'I'],    // Extraversion vs Introversion
    2: ['N', 'S'],    // Intuition vs Sensing
    3: ['S', 'N'],    // Sensing vs Intuition
    4: ['T', 'P'],    // Thinking vs Perceiving
    5: ['E', 'I'],    // Extraversion vs Introversion
    6: ['J', 'P'],    // Judging vs Perceiving
    7: ['E', 'I'],    // Extraversion vs Introversion
    8: ['S', 'N'],    // Sensing vs Intuition
    9: ['T', 'F'],    // Thinking vs Feeling (FIXED: was ['F', 'T'])
    10: ['J', 'P'],   // Judging vs Perceiving
    11: ['I', 'E'],   // Introversion vs Extraversion
    12: ['S', 'N'],   // Sensing vs Intuition
    13: ['S', 'N'],   // Sensing vs Intuition
    14: ['F', 'T'],   // Feeling vs Thinking
    15: ['P', 'J'],   // Perceiving vs Judging
    16: ['E', 'I'],   // Extraversion vs Introversion
  };

  // Process responses
  for (let i = 1; i <= 16; i++) {
    const response = responses[i];
    const [optionADim, optionBDim] = questionMap[i];

    if (response === 'A') {
      scores[optionADim as keyof typeof scores]++;
    } else if (response === 'B') {
      scores[optionBDim as keyof typeof scores]++;
    }
  }

  // Determine type
  const type =
    (scores.E > scores.I ? 'E' : 'I') +
    (scores.S > scores.N ? 'S' : 'N') +
    (scores.T > scores.F ? 'T' : 'F') +
    (scores.J > scores.P ? 'J' : 'P');

  // Calculate percentage scores (0-100)
  const percentageScores = {
    E: Math.round((scores.E / 8) * 100),
    S: Math.round((scores.S / 8) * 100),
    T: Math.round((scores.T / 8) * 100),
    J: Math.round((scores.J / 8) * 100),
  };

  return {
    mbtiType: type,
    scores: percentageScores,
  };
}

/**
 * Calculate weight values for MBTI questions
 */
function calculateWeights(
  questionNumber: number
): {
  optionA: Record<string, number>;
  optionB: Record<string, number>;
} {
  const questionMap: Record<
    number,
    { optionA: string; optionB: string }
  > = {
    1: { optionA: 'E', optionB: 'I' },
    2: { optionA: 'N', optionB: 'S' },
    3: { optionA: 'S', optionB: 'N' },
    4: { optionA: 'T', optionB: 'P' },
    5: { optionA: 'E', optionB: 'I' },
    6: { optionA: 'J', optionB: 'P' },
    7: { optionA: 'E', optionB: 'I' },
    8: { optionA: 'S', optionB: 'N' },
    9: { optionA: 'T', optionB: 'F' },
    10: { optionA: 'J', optionB: 'P' },
    11: { optionA: 'I', optionB: 'E' },
    12: { optionA: 'S', optionB: 'N' },
    13: { optionA: 'S', optionB: 'N' },
    14: { optionA: 'F', optionB: 'T' },
    15: { optionA: 'P', optionB: 'J' },
    16: { optionA: 'E', optionB: 'I' },
  };

  const map = questionMap[questionNumber];
  const allDimensions = ['E', 'I', 'S', 'N', 'T', 'F', 'J', 'P'];

  const optionA: Record<string, number> = {};
  const optionB: Record<string, number> = {};

  for (const dim of allDimensions) {
    optionA[dim] = dim === map.optionA ? 1 : 0;
    optionB[dim] = dim === map.optionB ? 1 : 0;
  }

  return { optionA, optionB };
}
