import { PrismaClient } from '@prisma/client';
import bcrypt from 'bcrypt';

const prisma = new PrismaClient();

const FAKE_USERS = [
  {
    email: 'luna@test.com',
    role: 'kitten',
    age: 24,
    bio: 'Cozy gamer with ADHD brain. I hyperfocus on people I care about. Looking for someone patient who gets that my energy comes in waves. I make really good playlists and terrible puns.',
    location: 'London, UK',
    mbtiType: 'INFP',
    interests: ['gaming', 'music', 'cats', 'anime', 'journaling'],
    prefs: ['Serious', 'Friendship'],
  },
  {
    email: 'kai@test.com',
    role: 'caretaker',
    age: 28,
    bio: 'Software dev by day, plant parent by night. Autistic and proud. I show love through acts of service — I will absolutely cook for you at 2am. Routine is my love language.',
    location: 'Manchester, UK',
    mbtiType: 'INTJ',
    interests: ['coding', 'plants', 'cooking', 'sci-fi', 'board games'],
    prefs: ['Serious'],
  },
  {
    email: 'river@test.com',
    role: 'therapist',
    age: 31,
    bio: 'Psychology grad student with BPD in recovery. I understand emotional intensity because I live it. Looking for deep conversations and someone who isn\'t afraid of feelings.',
    location: 'London, UK',
    mbtiType: 'ENFJ',
    interests: ['psychology', 'reading', 'yoga', 'podcasts', 'art therapy'],
    prefs: ['Serious', 'Friendship'],
  },
  {
    email: 'sage@test.com',
    role: 'daddy',
    age: 35,
    bio: 'Protective, structured, and emotionally available. ADHD + autism combo. I need someone who appreciates directness and doesn\'t play games. Literally — I hate board games.',
    location: 'Edinburgh, UK',
    mbtiType: 'ENTJ',
    interests: ['hiking', 'woodworking', 'dogs', 'history', 'meal prep'],
    prefs: ['Serious', 'Roleplay'],
  },
  {
    email: 'mochi@test.com',
    role: 'pet',
    age: 22,
    bio: 'Art student. Nonverbal sometimes and that\'s okay. I communicate through drawings and memes. Looking for someone who\'ll let me exist quietly next to them. Parallel play is my jam.',
    location: 'Brighton, UK',
    mbtiType: 'ISFP',
    interests: ['drawing', 'memes', 'stim toys', 'nature walks', 'lo-fi music'],
    prefs: ['Casual', 'Friendship', 'Online Only'],
  },
  {
    email: 'phoenix@test.com',
    role: 'mommy',
    age: 29,
    bio: 'Nurse with big nurturing energy. Bipolar type 2 — I know what it\'s like to need someone steady when your brain isn\'t. I\'ll be that person for you. Also I make incredible brownies.',
    location: 'London, UK',
    mbtiType: 'ESFJ',
    interests: ['baking', 'true crime', 'gardening', 'karaoke', 'crochet'],
    prefs: ['Serious', 'Friendship'],
  },
  {
    email: 'echo@test.com',
    role: 'mental_support',
    age: 26,
    bio: 'C-PTSD warrior. Rebuilding my life one day at a time. I need patience, consistency, and someone who won\'t take it personally when I need space. Offering the same in return.',
    location: 'Bristol, UK',
    mbtiType: 'INFJ',
    interests: ['writing', 'therapy', 'cats', 'tea', 'stargazing'],
    prefs: ['Serious', 'Friendship'],
  },
  {
    email: 'nova@test.com',
    role: 'kitten',
    age: 23,
    bio: 'Chaotic creative with ADHD. I have 47 unfinished projects and zero regrets. Looking for someone who can match my energy OR ground me — both work. I\'ll make you laugh, guaranteed.',
    location: 'Manchester, UK',
    mbtiType: 'ENFP',
    interests: ['art', 'tiktok', 'thrifting', 'astrology', 'rollerblading'],
    prefs: ['Casual', 'Friendship', 'Roleplay'],
  },
];

async function seed() {
  console.log('Seeding fake accounts...\n');

  const password = await bcrypt.hash('Test1234', 10);

  for (const u of FAKE_USERS) {
    // Create or find user
    let user = await prisma.user.findUnique({ where: { email: u.email } });
    if (!user) {
      user = await prisma.user.create({
        data: {
          email: u.email,
          password,
          emailVerified: true,
        },
      });
      console.log(`Created user: ${u.email}`);
    } else {
      console.log(`User exists: ${u.email}`);
    }

    // Create profile if missing
    let profile = await prisma.profile.findUnique({ where: { userId: user.id } });
    if (!profile) {
      profile = await prisma.profile.create({
        data: {
          userId: user.id,
          role: u.role,
          age: u.age,
          bio: u.bio,
          location: u.location,
          mbtiType: u.mbtiType,
        },
      });
      console.log(`  Profile: ${u.role}, ${u.age}, ${u.location}, ${u.mbtiType}`);
    }

    // Add interests
    const existingInterests = await prisma.interest.findMany({ where: { profileId: profile.id } });
    if (existingInterests.length === 0) {
      for (const name of u.interests) {
        await prisma.interest.create({ data: { profileId: profile.id, name } });
      }
      console.log(`  Interests: ${u.interests.join(', ')}`);
    }

    // Add relationship preferences
    const existingPrefs = await prisma.relationshipPreference.findMany({ where: { profileId: profile.id } });
    if (existingPrefs.length === 0) {
      for (const pref of u.prefs) {
        await prisma.relationshipPreference.create({ data: { profileId: profile.id, preference: pref } });
      }
      console.log(`  Prefs: ${u.prefs.join(', ')}`);
    }

    console.log('');
  }

  console.log('Done! All accounts use password: Test1234');
  console.log('You can also sign in as any of them to test different perspectives.');
}

seed()
  .catch(console.error)
  .finally(() => prisma.$disconnect());
