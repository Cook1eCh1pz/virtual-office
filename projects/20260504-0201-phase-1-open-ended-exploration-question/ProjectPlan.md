# Project Plan: Dating App for Mentally Ill Community

## Project Overview
**Project Name:** Dating App for Mentally Ill Community  
**Target:** Adults 18-28 with serious mental health conditions seeking role-based relationships  
**MVP Market:** UK with international scalability  
**Key Features:** Role-based matching, MBTI compatibility, privacy-focused photo sharing, asymmetric messaging, shadowban moderation  

## Team Topology & Workstreams

Based on the scope and natural coupling boundaries, I recommend **3 parallel development teams**:

### Team 1: Core Platform & User Management (3 developers)
- **Focus:** Authentication, profiles, user data, settings, moderation
- **Technologies:** Backend API, database, authentication services
- **Dependencies:** Foundational - other teams depend on this

### Team 2: Matching & Discovery Engine (2 developers) 
- **Focus:** Swiping algorithm, MBTI assessment, role compatibility, location services
- **Technologies:** Matching algorithms, recommendation engine, geolocation
- **Dependencies:** Requires user profiles from Team 1

### Team 3: Messaging & Real-time Features (2 developers)
- **Focus:** Chat system, notifications, real-time updates, TUI interface
- **Technologies:** WebSocket, real-time messaging, terminal UI framework
- **Dependencies:** Requires user authentication and matching from Teams 1 & 2

---

## Epic Breakdown

### E1: User Authentication & Account Management
**Owner:** Team 1  
**Size:** XL (120 hours)  
**Priority:** Must-have  
**Dependencies:** None (foundational)

#### S1.1: User Registration System
**Size:** L (24 hours)
- **T1.1.1:** Implement email/social login registration (8h)
- **T1.1.2:** Add age verification (18+ confirmation) (4h)
- **T1.1.3:** Create username/password validation (4h)
- **T1.1.4:** Build account activation flow (4h)
- **T1.1.5:** Add registration API endpoints (4h)

#### S1.2: User Profile Management
**Size:** XL (32 hours)
- **T1.2.1:** Design profile data model (role, MBTI, interests, location) (8h)
- **T1.2.2:** Build profile creation API (8h)
- **T1.2.3:** Implement profile update functionality (6h)
- **T1.2.4:** Add profile validation rules (4h)
- **T1.2.5:** Create profile deletion/deactivation (6h)

#### S1.3: Role Selection System
**Size:** M (16 hours)
- **T1.3.1:** Define role taxonomy (therapist, caretaker, pet, etc.) (4h)
- **T1.3.2:** Implement role selection during onboarding (6h)
- **T1.3.3:** Add role permanence enforcement (4h)
- **T1.3.4:** Create role display on profiles (2h)

#### S1.4: Privacy & Security Controls
**Size:** L (24 hours)
- **T1.4.1:** Implement data encryption at rest (8h)
- **T1.4.2:** Add privacy settings management (6h)
- **T1.4.3:** Build user blocking functionality (6h)
- **T1.4.4:** Create account deletion with GDPR compliance (4h)

#### S1.5: User Settings & Preferences
**Size:** M (16 hours)
- **T1.5.1:** Build settings management interface (6h)
- **T1.5.2:** Implement preference updates (4h)
- **T1.5.3:** Add notification preferences (4h)
- **T1.5.4:** Create privacy toggle controls (2h)

#### S1.6: Support & Help System
**Size:** S (8 hours)
- **T1.6.1:** Create support ticket system (4h)
- **T1.6.2:** Build FAQ/help center (2h)
- **T1.6.3:** Add user appeal process for shadowbans (2h)

---

### E2: Photo Management & Privacy
**Owner:** Team 1  
**Size:** L (64 hours)  
**Priority:** Must-have  
**Dependencies:** E1 (User Authentication)

#### S2.1: Photo Upload System
**Size:** M (20 hours)
- **T2.1.1:** Build photo upload API with validation (8h)
- **T2.1.2:** Implement image storage and CDN integration (6h)
- **T2.1.3:** Add photo ordering and management (4h)
- **T2.1.4:** Create photo deletion functionality (2h)

#### S2.2: Photo Privacy Controls
**Size:** L (24 hours)
- **T2.2.1:** Implement photo visibility toggles (8h)
- **T2.2.2:** Build connection-based photo reveal system (8h)
- **T2.2.3:** Add photo blur/anonymization features (6h)
- **T2.2.4:** Create private photo album functionality (2h)

#### S2.3: Photo Display & Security
**Size:** M (20 hours)
- **T2.3.1:** Build secure photo serving with access controls (8h)
- **T2.3.2:** Implement photo watermarking/protection (6h)
- **T2.3.3:** Add photo reporting functionality (4h)
- **T2.3.4:** Create photo moderation queue (2h)

---

### E3: MBTI Assessment & Personality Matching
**Owner:** Team 2  
**Size:** L (72 hours)  
**Priority:** Must-have  
**Dependencies:** E1 (User Profiles)

#### S3.1: MBTI Questionnaire System
**Size:** M (20 hours)
- **T3.1.1:** Design 16-question MBTI assessment (6h)
- **T3.1.2:** Build questionnaire interface and logic (8h)
- **T3.1.3:** Implement MBTI type calculation algorithm (4h)
- **T3.1.4:** Add assessment results storage (2h)

#### S3.2: Personality Compatibility Engine
**Size:** L (28 hours)
- **T3.2.1:** Research and implement MBTI compatibility matrix (12h)
- **T3.2.2:** Build personality matching algorithm (8h)
- **T3.2.3:** Create compatibility scoring system (6h)
- **T3.2.4:** Add personality insights display (2h)

#### S3.3: Assessment Integration
**Size:** M (16 hours)
- **T3.3.1:** Integrate MBTI into onboarding flow (6h)
- **T3.3.2:** Add MBTI display on profiles (4h)
- **T3.3.3:** Build assessment retake functionality (4h)
- **T3.3.4:** Create MBTI-based filtering options (2h)

#### S3.4: Personality Analytics
**Size:** S (8 hours)
- **T3.4.1:** Build personality distribution analytics (4h)
- **T3.4.2:** Create compatibility success metrics (2h)
- **T3.4.3:** Add personality-based recommendations (2h)

---

### E4: Location Services & Proximity Matching
**Owner:** Team 2  
**Size:** M (48 hours)  
**Priority:** Must-have  
**Dependencies:** E1 (User Profiles)

#### S4.1: Location Data Management
**Size:** M (20 hours)
- **T4.1.1:** Implement city/area level location storage (8h)
- **T4.1.2:** Build location anonymization system (6h)
- **T4.1.3:** Add location update functionality (4h)
- **T4.1.4:** Create location validation and geocoding (2h)

#### S4.2: Proximity Matching Algorithm
**Size:** M (16 hours)
- **T4.2.1:** Build distance calculation engine (6h)
- **T4.2.2:** Implement proximity-based sorting (6h)
- **T4.2.3:** Add location preference settings (2h)
- **T4.2.4:** Create location-based filtering (2h)

#### S4.3: Location Privacy & Security
**Size:** S (12 hours)
- **T4.3.1:** Implement location data encryption (4h)
- **T4.3.2:** Add location sharing controls (4h)
- **T4.3.3:** Build location anonymization for display (2h)
- **T4.3.4:** Create location-based blocking (2h)

---

### E5: Matching Algorithm & Discovery Engine
**Owner:** Team 2  
**Size:** XL (96 hours)  
**Priority:** Must-have  
**Dependencies:** E1, E3, E4 (Profiles, MBTI, Location)

#### S5.1: Multi-Factor Matching Algorithm
**Size:** XL (32 hours)
- **T5.1.1:** Design role compatibility matrix (8h)
- **T5.1.2:** Implement interest matching algorithm (8h)
- **T5.1.3:** Build composite scoring system (role + MBTI + location + interests) (12h)
- **T5.1.4:** Add algorithm performance optimization (4h)

#### S5.2: Swiping Interface Backend
**Size:** L (24 hours)
- **T5.2.1:** Build swipe deck generation algorithm (8h)
- **T5.2.2:** Implement swipe action processing (6h)
- **T5.2.3:** Add swipe history tracking (4h)
- **T5.2.4:** Create swipe analytics and metrics (4h)
- **T5.2.5:** Build undo swipe functionality (2h)

#### S5.3: Match Creation & Management
**Size:** M (20 hours)
- **T5.3.1:** Implement mutual match detection (6h)
- **T5.3.2:** Build match notification system (6h)
- **T5.3.3:** Create match list management (4h)
- **T5.3.4:** Add match expiration handling (2h)
- **T5.3.5:** Build super like/boost functionality (2h)

#### S5.4: Discovery Optimization
**Size:** M (20 hours)
- **T5.4.1:** Implement search and filter capabilities (8h)
- **T5.4.2:** Build favorites/like system (6h)
- **T5.4.3:** Add discovery algorithm tuning (4h)
- **T5.4.4:** Create discovery analytics (2h)

---

### E6: Messaging System & Real-Time Communication
**Owner:** Team 3  
**Size:** XL (88 hours)  
**Priority:** Must-have  
**Dependencies:** E1, E5 (Authentication, Matching)

#### S6.1: Core Messaging Infrastructure
**Size:** L (28 hours)
- **T6.1.1:** Design message data model and storage (6h)
- **T6.1.2:** Build WebSocket server for real-time messaging (10h)
- **T6.1.3:** Implement message encryption (end-to-end) (8h)
- **T6.1.4:** Add message delivery confirmation system (4h)

#### S6.2: Asymmetric Messaging System
**Size:** M (20 hours)
- **T6.2.1:** Build one-way message request system (8h)
- **T6.2.2:** Implement message without mutual swipe functionality (6h)
- **T6.2.3:** Add message permission controls (4h)
- **T6.2.4:** Create message request notifications (2h)

#### S6.3: Conversation Management
**Size:** M (16 hours)
- **T6.3.1:** Build chat inbox and conversation list (6h)
- **T6.3.2:** Implement conversation history storage (4h)
- **T6.3.3:** Add conversation search functionality (3h)
- **T6.3.4:** Create conversation deletion/archiving (3h)

#### S6.4: Message Features & Controls
**Size:** M (16 hours)
- **T6.4.1:** Add media sharing (images, files) (6h)
- **T6.4.2:** Implement read receipts and typing indicators (4h)
- **T6.4.3:** Build content warnings and trigger warnings (4h)
- **T6.4.4:** Add message reporting functionality (2h)

#### S6.5: Real-Time Notifications
**Size:** S (8 hours)
- **T6.5.1:** Build push notification system (4h)
- **T6.5.2:** Implement in-app notification center (2h)
- **T6.5.3:** Add notification preferences management (2h)

---

### E7: Moderation & Safety System
**Owner:** Team 1  
**Size:** L (80 hours)  
**Priority:** Must-have  
**Dependencies:** E1, E6 (Users, Messaging)

#### S7.1: User Reporting System
**Size:** M (20 hours)
- **T7.1.1:** Build user reporting interface (6h)
- **T7.1.2:** Implement report categorization and processing (6h)
- **T7.1.3:** Create moderation queue and review system (6h)
- **T7.1.4:** Add report analytics and tracking (2h)

#### S7.2: Shadowban System
**Size:** L (24 hours)
- **T7.2.1:** Design shadowban detection algorithms (8h)
- **T7.2.2:** Implement invisible shadowban functionality (8h)
- **T7.2.3:** Build shadowban management interface (4h)
- **T7.2.4:** Add shadowban appeal process (4h)

#### S7.3: Predatory Behavior Detection
**Size:** XL (32 hours)
- **T7.3.1:** Build age lie detection system (8h)
- **T7.3.2:** Implement message pattern analysis (12h)
- **T7.3.3:** Create suspicious activity flagging (8h)
- **T7.3.4:** Add automated moderation triggers (4h)

#### S7.4: Content Moderation
**Size:** S (4 hours)
- **T7.4.1:** Build content filtering system (2h)
- **T7.4.2:** Add inappropriate content detection (2h)

---

### E8: Terminal User Interface (TUI)
**Owner:** Team 3  
**Size:** XL (120 hours)  
**Priority:** Must-have  
**Dependencies:** All backend systems (E1-E7)

#### S8.1: TUI Framework & Architecture
**Size:** L (24 hours)
- **T8.1.1:** Set up Textual framework and project structure (6h)
- **T8.1.2:** Design TUI navigation and layout system (8h)
- **T8.1.3:** Implement theme and styling system (6h)
- **T8.1.4:** Build responsive layout for different terminal sizes (4h)

#### S8.2: Authentication & Onboarding TUI
**Size:** M (20 hours)
- **T8.2.1:** Build login/registration forms (8h)
- **T8.2.2:** Create profile creation wizard (8h)
- **T8.2.3:** Implement MBTI assessment interface (4h)

#### S8.3: Profile Management TUI
**Size:** M (16 hours)
- **T8.3.1:** Build profile viewing and editing screens (8h)
- **T8.3.2:** Create photo management interface (4h)
- **T8.3.3:** Add settings and preferences screens (4h)

#### S8.4: Swiping & Discovery TUI
**Size:** L (24 hours)
- **T8.4.1:** Build interactive swiping interface (12h)
- **T8.4.2:** Create profile card display system (6h)
- **T8.4.3:** Implement search and filter interface (4h)
- **T8.4.4:** Add match notification display (2h)

#### S8.5: Messaging TUI
**Size:** L (24 hours)
- **T8.5.1:** Build chat interface with real-time updates (12h)
- **T8.5.2:** Create conversation list and inbox (6h)
- **T8.5.3:** Implement message composition and sending (4h)
- **T8.5.4:** Add message history and search (2h)

#### S8.6: Advanced TUI Features
**Size:** M (16 hours)
- **T8.6.1:** Build notification center and alerts (6h)
- **T8.6.2:** Create help system and keyboard shortcuts (4h)
- **T8.6.3:** Implement accessibility features (4h)
- **T8.6.4:** Add error handling and connection status (2h)

#### S8.7: TUI Integration & Polish
**Size:** M (16 hours)
- **T8.7.1:** Integrate all TUI components with backend APIs (8h)
- **T8.7.2:** Add loading states and progress indicators (4h)
- **T8.7.3:** Implement keyboard navigation optimization (2h)
- **T8.7.4:** Final TUI testing and bug fixes (2h)

---

### E9: Onboarding & User Experience Flow
**Owner:** Team 1  
**Size:** M (40 hours)  
**Priority:** Must-have  
**Dependencies:** E1, E3, E8 (Authentication, MBTI, TUI)

#### S9.1: Onboarding Sequence Design
**Size:** M (16 hours)
- **T9.1.1:** Design onboarding flow (signup → profile → MBTI → photos → swiping) (4h)
- **T9.1.2:** Build onboarding progress tracking (4h)
- **T9.1.3:** Implement step validation and completion checks (4h)
- **T9.1.4:** Add onboarding skip/resume functionality (4h)

#### S9.2: User Guidance System
**Size:** M (16 hours)
- **T9.2.1:** Create interactive tutorials for key features (8h)
- **T9.2.2:** Build contextual help and tooltips (4h)
- **T9.2.3:** Add first-time user experience optimization (4h)

#### S9.3: Onboarding Analytics
**Size:** S (8 hours)
- **T9.3.1:** Track onboarding completion rates (4h)
- **T9.3.2:** Build onboarding funnel analytics (2h)
- **T9.3.3:** Add user drop-off analysis (2h)

---

## Development Timeline & Dependencies

### Phase 1: Foundation (Weeks 1-4)
**Parallel Development:**
- **Team 1:** E1 (User Authentication) + E2 (Photo Management)
- **Team 2:** E3 (MBTI Assessment) + E4 (Location Services)
- **Team 3:** E6.1 (Core Messaging Infrastructure)

### Phase 2: Core Features (Weeks 5-8)
**Parallel Development:**
- **Team 1:** E7 (Moderation System) + E9 (Onboarding)
- **Team 2:** E5 (Matching Algorithm)
- **Team 3:** E6.2-6.5 (Complete Messaging System)

### Phase 3: TUI & Integration (Weeks 9-12)
**Parallel Development:**
- **Team 1:** Integration testing and bug fixes
- **Team 2:** Algorithm optimization and performance tuning
- **Team 3:** E8 (Complete TUI Implementation)

### Phase 4: Testing & Launch Prep (Weeks 13-14)
**All Teams:** Integration testing, security audit, performance optimization, launch preparation

---

## Resource Allocation Summary

**Total Estimated Hours:** 728 hours
**Team Distribution:**
- **Team 1 (Core Platform):** 304 hours (42%)
- **Team 2 (Matching Engine):** 216 hours (30%)  
- **Team 3 (Messaging & TUI):** 208 hours (28%)

**Critical Path:** E1 → E5 → E8 (Authentication → Matching → TUI)
**Longest Epic:** E8 (TUI) - 120 hours
**Most Complex:** E5 (Matching Algorithm) - high algorithmic complexity

**Risk Mitigation:**
- TUI development starts after core APIs are stable
- Matching algorithm has dedicated performance testing
- Real-time messaging has fallback mechanisms
- Moderation system has manual override capabilities

This plan enables parallel development while respecting natural dependencies and coupling boundaries. The TUI serves as the primary user interface, providing a polished terminal experience for all app functionality.