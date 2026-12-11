# MindMatch Backend API

A judgment-free, role-based dating platform backend for neurodivergent and mentally ill adults aged 18-28.

## Project Structure

```
src/backend/
├── src/
│   ├── config/          # Configuration files
│   ├── middleware/      # Express middleware
│   ├── routes/          # API route handlers
│   ├── services/        # Business logic services
│   ├── types/           # TypeScript type definitions
│   ├── utils/           # Utility functions
│   └── server.ts        # Express server setup
├── prisma/
│   └── schema.prisma    # Prisma database schema
├── package.json         # Dependencies
├── tsconfig.json        # TypeScript configuration
└── .env.example         # Environment variables template
```

## Features

### Authentication & Authorization (T1.1.1)
- User registration with email verification
- Login with JWT token generation
- Password reset via email
- Email verification tokens
- SendGrid email integration

### Profile Management (T1.2.1, T1.2.2)
- User profile creation with immutable role selection
- Profile CRUD operations
- Interests management (unlimited free-form interests)
- Relationship preferences (casual, serious, friendship, roleplay/online)
- MBTI personality assessment integration

### MBTI Assessment (T1.2.1, T1.2.2)
- 16-question Myers-Briggs questionnaire
- Automatic MBTI type calculation
- Scoring logic with dimension weights
- Assessment history and retrieval

### Matching & Discovery
- Multi-factor compatibility algorithm
  - Role compatibility scoring
  - Interest keyword matching
  - MBTI personality compatibility
  - Location-based matching
- Configurable algorithm weights
- Candidate ranking by compatibility score

### Swiping & Matching
- Tinder-style swipe interface (like/pass)
- Mutual match detection
- Match history tracking
- Unmatch functionality

### Messaging System
- Asymmetric messaging (no mutual swipe required)
- Real-time message delivery
- Message read status tracking
- Conversation history
- Unread message counts
- Message deletion

### Privacy & Safety
- User blocking system
- Report user functionality with categorization
- Report status tracking (pending, reviewed, resolved, dismissed)
- Report statistics and moderation tools

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/verify-email` - Verify email with token
- `POST /api/auth/request-password-reset` - Request password reset
- `POST /api/auth/reset-password` - Reset password with token
- `POST /api/auth/verify-token` - Verify JWT token

### Profiles
- `POST /api/profiles` - Create profile
- `GET /api/profiles/me` - Get current user's profile
- `GET /api/profiles/:userId` - Get user profile by ID
- `PUT /api/profiles/me` - Update profile
- `POST /api/profiles/interests` - Add interest
- `DELETE /api/profiles/interests/:interestId` - Remove interest
- `GET /api/profiles/interests` - Get user's interests

### MBTI Assessment
- `POST /api/mbti/initialize` - Initialize MBTI questions
- `GET /api/mbti/questions` - Get all MBTI questions
- `POST /api/mbti/assess` - Submit assessment
- `GET /api/mbti/assessment` - Get user's assessment

### Matching
- `GET /api/matching/candidates` - Get matching candidates
- `GET /api/matching/compatibility/:userId` - Get compatibility score

### Swiping & Matches
- `POST /api/swipes` - Record a swipe
- `GET /api/swipes` - Get user's swipes
- `GET /api/swipes/matches` - Get user's matches
- `POST /api/swipes/unmatch/:matchedUserId` - Unmatch with user
- `GET /api/swipes/check/:userId` - Check if users are matched

### Messaging
- `POST /api/messages` - Send message
- `GET /api/messages/conversations` - Get all conversations
- `GET /api/messages/conversation/:userId` - Get conversation with user
- `PUT /api/messages/:messageId/read` - Mark message as read
- `DELETE /api/messages/:messageId` - Delete message
- `GET /api/messages/unread-count` - Get unread message count

### Blocking
- `POST /api/blocks` - Block user
- `DELETE /api/blocks/:blockedId` - Unblock user
- `GET /api/blocks` - Get blocked list
- `GET /api/blocks/check/:userId` - Check if user is blocked

### Reporting
- `POST /api/reports` - Report user
- `GET /api/reports` - Get all reports (admin)
- `GET /api/reports/user/:userId` - Get reports about user
- `GET /api/reports/:reportId` - Get report details
- `PUT /api/reports/:reportId/status` - Update report status (admin)
- `GET /api/reports/statistics` - Get report statistics (admin)

## Setup & Installation

### Prerequisites
- Node.js 16+
- npm or yarn
- SQLite (included with Prisma for development)

### Installation

1. Install dependencies:
```bash
npm install
```

2. Create `.env` file from `.env.example`:
```bash
cp .env.example .env
```

3. Update environment variables in `.env`:
```
DATABASE_URL="file:./dev.db"
JWT_SECRET="your-secret-key"
SENDGRID_API_KEY="your-sendgrid-key"
SENDGRID_FROM_EMAIL="noreply@mindmatch.com"
FRONTEND_URL="http://localhost:3000"
PORT=3001
NODE_ENV="development"
```

4. Generate Prisma client:
```bash
npm run prisma:generate
```

5. Run database migrations:
```bash
npm run prisma:migrate
```

### Running the Server

Development mode (with auto-reload):
```bash
npm run dev
```

Production mode:
```bash
npm run build
npm start
```

### Database Management

View database in Prisma Studio:
```bash
npm run prisma:studio
```

## Authentication

All protected endpoints require a JWT token in the `Authorization` header:

```
Authorization: Bearer <token>
```

## Error Handling

The API uses standard HTTP status codes:
- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `409` - Conflict
- `500` - Internal Server Error

Error responses follow this format:
```json
{
  "success": false,
  "message": "Error description",
  "error": "Detailed error (development only)"
}
```

## Security Considerations

- Passwords are hashed using bcrypt (10 salt rounds)
- JWT tokens expire after 7 days
- Email verification tokens expire after 24 hours
- Password reset tokens expire after 24 hours
- All inputs are validated and sanitized
- CORS is enabled for frontend communication
- Rate limiting should be implemented in production

## Database Schema

The database uses SQLite with Prisma ORM and includes models for:
- User (authentication and account)
- Profile (user profile with role and interests)
- Interest (free-form user interests)
- RelationshipPreference (relationship type preferences)
- MBTIQuestion (MBTI assessment questions)
- MBTIAssessment (user assessment results)
- Message (asymmetric messaging)
- Swipe (like/pass actions)
- Match (mutual matches)
- Block (user blocking)
- Report (user reports)

## Performance Optimization

- Database queries use proper indexing
- Pagination support on list endpoints
- Lazy loading of relationships
- Caching opportunities for MBTI questions
- Connection pooling for database

## Testing

```bash
npm test
```

## Deployment

For production deployment:

1. Use PostgreSQL instead of SQLite
2. Enable HTTPS/TLS
3. Set `NODE_ENV=production`
4. Use strong JWT secret
5. Configure SendGrid API key
6. Set up proper error logging
7. Enable rate limiting
8. Configure CORS properly
9. Use environment-specific configurations

## Contributing

Follow these guidelines:
- Use TypeScript for type safety
- Follow existing code style
- Add comments for complex logic
- Test before submitting
- Update documentation

## License

MIT
