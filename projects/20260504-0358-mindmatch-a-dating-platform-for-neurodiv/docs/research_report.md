# ACTIONABLE FEATURE SUGGESTIONS FOR MINDMATCH

## TABLE-STAKES FEATURES
*These are mandatory. Every competitor has them; users expect them.*

### 1. Swipe-Based Matching Interface
**What it is:** Tinder-style left/right swipe card interface for profile discovery.

**Why it matters:** This is the standard UX pattern users expect from dating apps. Hiki, Feeld, and Dateability all use it. Users are trained on this interaction model—removing it would create friction.

**Implementation detail:** Build swipe cards showing profile photo, name, age, role, mental health conditions (if shared), and 2-3 key interests. Swipe right = interested, left = pass. Matches only occur on mutual swipes.

**Reference:** Hiki, Feeld, Dateability all employ this pattern; it's now table-stakes for dating apps.

---

### 2. MBTI Personality Assessment Integration
**What it is:** Built-in MBTI test (or link to official test) with results stored in user profile for compatibility matching.

**Why it matters:** Your project spec explicitly mentions MBTI as part of the matching algorithm. Users in neurodivergent/mental health communities actively seek personality-based compatibility—this is non-negotiable.

**Implementation detail:** Embed a 5-minute MBTI quiz in onboarding (or allow users to input their known type). Store result on profile. Use in matching algorithm weighting.

**Reference:** Hiki users appreciate deep personality profiling; Feeld lacks personality-specific matching (focuses on sexuality/roles instead). This is a gap to fill.

---

### 3. Reporting & User Moderation System
**What it is:** In-app "Report User" button on every profile with clear categories (harassment, fake profile, predatory behavior, etc.).

**Why it matters:** Safety is non-negotiable. Hiki users explicitly complained about predatory users and insufficient moderation. You MUST have this visible, functional system from day one to build trust.

**Implementation detail:** 
- Report button on profile view (3-dot menu)
- Categories: Fake/Inactive Profile, Harassment, Inappropriate Content, Predatory Behavior, Spam
- Flagged profiles reviewed within 24 hours by moderation team
- Repeat offenders auto-banned after 2 substantiated reports
- Transparent moderation policy published on website

**Reference:** Hiki's biggest weakness; this is a trust-builder for MindMatch.

---

### 4. Profile Creation with Mental Health Disclosure
**What it is:** Structured profile form where users can disclose mental health conditions (BPD, bipolar, depression, anxiety, ADHD, autism, etc.) with optional severity/stage disclosure.

**Why it matters:** This is the core differentiator of MindMatch vs. mainstream apps. Users need to feel safe disclosing conditions without judgment. Hiki does this for neurodivergence; MindMatch extends it to serious mental health conditions.

**Implementation detail:**
- Dropdown/checkbox list of conditions (BPD, bipolar I/II, depression, anxiety, hypersexuality, autism, ADHD, OCD, PTSD, etc.)
- Optional: "Currently managing" vs. "In recovery" vs. "Stable" status
- Optional: "Open to discussing" toggle (users can disclose condition but prefer not to discuss it upfront)
- Privacy control: Show condition to all matches, specific matches only, or hide entirely
- Bio section for elaboration (e.g., "I'm managing BPD with DBT; looking for someone who understands emotional intensity")

**Reference:** Inspired by Hiki's detailed profile creation, but applied to mental health instead of just neurodivergence.

---

### 5. Role Selection & Display
**What it is:** Users select a primary relationship role (dominant, submissive, switch, caregiver, dependent, explorer, etc.) displayed on profile.

**Why it matters:** Your project explicitly mentions "role-based profiles." This is core to matching users in non-traditional dynamics. Feeld does this for sexuality/kink; MindMatch does it for relationship dynamics + mental health compatibility.

**Implementation detail:**
- Role dropdown at profile creation: Dominant, Submissive, Switch, Caregiver, Dependent, Equal Partner, Explorer, Undecided
- Allow users to select multiple roles or "flexible"
- Display role prominently on profile card (below name/age)
- Filter by role in discovery (e.g., "Show me Submissives" or "Show me Caregivers")

**Reference:** Feeld's role-based matching; adapted for mental health context.

---

### 6. Location-Based Proximity Filtering
**What it is:** Show users only matches within X miles/kilometers; allow distance customization.

**Why it matters:** Your project spec mentions "location proximity" as part of the algorithm. Users need to filter by geography to find meetable matches. This is standard in all dating apps.

**Implementation detail:**
- GPS-based location (with privacy toggle: "Show my exact location" vs. "Show city only")
- Distance filter: Users set max distance (5, 10, 25, 50, 100+ miles)
- For UK-first launch: Default to miles, allow metric toggle
- Show distance on profile card ("15 miles away")

**Reference:** Standard in Hiki, Feeld, Dateability; required for facilitating real-life meetups.

---

### 7. Direct Messaging
**What it is:** 1-on-1 private chat between matched users.

**Why it matters:** Users need a way to communicate after matching. This is table-stakes for dating apps.

**Implementation detail:**
- Chat only available after mutual match
- Message history persists
- Basic features: text, emoji, photo sharing
- Block user option
- Report message option (for harassment tracking)

**Reference:** All competitors have this; it's non-negotiable.

---

## DIFFERENTIATORS
*Features that set MindMatch apart from Hiki, Feeld, and Dateability.*

### 1. Mental Health + Role Compatibility Algorithm
**What it is:** Multi-factor matching algorithm that weights: (1) role compatibility, (2) mental health condition compatibility, (3) MBTI match, (4) shared interests, (5) location proximity.

**Why it matters:** NO competitor does this. Hiki focuses on neurodivergence only. Feeld focuses on sexuality/roles but ignores mental health. Dateability addresses disability but not mental health or roles. MindMatch is the ONLY app that combines mental health + role dynamics in matching.

**Implementation detail:**
- Algorithm weights:
  - Role compatibility (40%): Dominant-Submissive pairs score higher; Caregiver-Dependent pairs score higher
  - Mental health alignment (30%): Users with similar conditions (e.g., two BPD users) OR users with complementary coping styles (e.g., anxious + grounding-focused) score higher
  - MBTI match (15%): Use established MBTI compatibility theory (e.g., INFP-ENFJ pairs)
  - Shared interests (10%): Common hobbies, values, music taste
  - Location (5%): Closer matches ranked higher
- Display match score to users: "85% Compatible" with breakdown (e.g., "Role match: 90%, Mental health alignment: 75%")

**Why this works:** Users in this space are tired of vague matching. Transparency + specificity build trust and lead to better matches.

**Reference:** Inspired by your project spec; no competitor does this combination.

---

### 2. Transparent Predator Detection & Safety Scoring
**What it is:** Visible safety metrics on profiles to help users identify potential risks. Not a "ban hammer" but a transparency tool.

**Why it matters:** Hiki users complained about predatory users. MindMatch can differentiate by being transparent about safety. This builds trust and addresses the #1 pain point in neurodivergent/mental health dating spaces.

**Implementation detail:**
- **Safety Score** (visible to all users): 1-5 stars based on:
  - Profile age (newer = lower score initially)
  - Verification status (phone/email verified = higher)
  - Number of reports (0 reports = 5 stars; 1 report = 4 stars; etc.)
  - Response rate to messages (active users = higher)
- **Verification badges**: 
  - ✓ Email verified
  - ✓ Phone verified
  - ✓ ID verified (optional, for users who want to prove they are who they say)
- **Red flags** (automated): 
  - Profile less than 1 week old + multiple matches = alert
  - User blocking multiple people rapidly = alert
  - Multiple reports = profile under review
- Users can see: "This user was verified on [date]" and "Safety score: 4.8/5"

**Why this works:** Transparent safety metrics empower users to make informed decisions. It's not accusatory; it's informative. Hiki lacks this; MindMatch leads with it.

**Reference:** Inspired by Hiki's weakness (safety concerns); differentiates MindMatch as the "safe choice."

---

### 3. Mental Health Crisis Support Integration
**What it is:** In-app access to crisis resources (hotlines, therapy finder, grounding techniques) for users in distress.

**Why it matters:** Users with serious mental health conditions (BPD, bipolar, depression) may experience crises. MindMatch can differentiate by offering immediate support, not just dating. This is a trust-builder and a safety feature.

**Implementation detail:**
- **Crisis Resources Tab** (accessible from main menu):
  - Emergency hotlines (988 Suicide & Crisis Lifeline for US; Samaritans for UK)
  - Therapy finder (link to Psychology Today, TherapyDen, etc.)
  - Grounding techniques (5-4-3-2-1 method, breathing exercises, etc.)
  - Peer support groups (link to DBSA, NAMI, etc.)
- **In-Chat Support Trigger**: If a user sends a message containing crisis keywords ("kill myself," "can't take it," etc.), offer a popup: "Are you okay? Here are some resources [link]"
- **Safety Plan Builder**: Optional feature where users create a personal crisis plan (emergency contacts, coping strategies) stored in-app

**Why this works:** Mental health dating users are vulnerable. Offering support differentiates MindMatch as a platform that cares about wellbeing, not just hookups.

**Reference:** No competitor does this; it's a genuine gap.

---

### 4. Online-to-Offline Meetup Facilitation
**What it is:** Built-in tools to help users transition from app to real-life meetings safely.

**Why it matters:** Your project spec explicitly mentions "bridging the gap from online communities (Discord, Reddit) to in-person meetups." Hiki and Feeld are purely digital. MindMatch can own the offline transition.

**Implementation detail:**
- **Meetup Planning Tools** (in chat):
  - Suggested public venues near both users (parks, coffee shops, restaurants)
  - Meetup date/time scheduler with reminders
  - "Safety check-in" feature: User can set a timer to text a friend "I'm safe" after meetup; friend gets alert if they don't check in
- **Meetup Guides** (in-app resources):
  - "First Date Safety Checklist" (meet in public, tell a friend, etc.)
  - "Mental Health Disclosure Tips" (how to talk about your condition on a first date)
  - "Red Flags to Watch For" (tailored to mental health dating)
- **Post-Meetup Feedback**: After a scheduled meetup, users can rate the experience (safety, chemistry, etc.) to build community trust data

**Why this works:** Mental health users often struggle with the online-to-offline transition. Providing scaffolding makes real-life connections more likely and safer.

**Reference:** Inspired by your project spec; no competitor explicitly facilitates this.

---

### 5. Judgment-Free Condition-Specific Matching
**What it is:** Allow users to filter/match specifically by mental health condition (e.g., "Show me other BPD users" or "Show me people who understand bipolar").

**Why it matters:** Hiki does this for autism/ADHD. MindMatch extends it to serious mental health conditions (BPD, bipolar, etc.). Users with stigmatized conditions want to connect with people who "get it" without judgment.

**Implementation detail:**
- **Condition-Specific Filters**: 
  - In discovery, add filter: "Match by condition: [BPD / Bipolar / Depression / etc.]"
  - Users can filter for matches with their condition OR filter for matches who understand their condition
- **Condition-Specific Communities** (optional future feature):
  - In-app forums: "BPD Support Group," "Bipolar Dating Tips," etc.
  - Moderated discussions where users share experiences
- **Transparency**: Display on profile: "I have BPD and I'm open to dating others with BPD" or "I'm neurotypical but understand BPD"

**Why this works:** This is a direct response to the gap: Dateability addresses disability but not mental health; Feeld ignores mental health entirely. MindMatch owns this.

**Reference:** Inspired by Hiki's neurodivergence focus; applied to mental health.

---

### 6. Transparent, Affordable Pricing Model
**What it is:** Clear, competitive pricing that doesn't feel exploitative (unlike Hiki's €126/year).

**Why it matters:** Hiki users complained that pricing is "robbery." MindMatch can differentiate by being transparent and affordable, building goodwill.

**Implementation detail:**
- **Free Tier**: 
  - Create profile, swipe, match, message (unlimited)
  - MBTI assessment, role selection
  - Safety score visible
  - Report users
- **Premium Tier** (£4.99/month or £39.99/year):
  - See who liked you
  - Unlimited filters (condition, role, distance)
  - Boost profile (appear higher in discovery for 24h)
  - Rewind last swipe
  - Advanced safety features (ID verification)
- **Pricing transparency**: Publish "Why we charge what we charge" blog post explaining costs (moderation, safety, servers, etc.)

**Why this works:** Undercuts Hiki's pricing by 80%+. Builds trust through transparency. Free core features ensure network effects (more users = better matches).

**Reference:** Hiki's weakness; MindMatch's strength.

---

## DELIGHTERS
*Unexpected features that would delight users and create word-of-mouth.*

### 1. AI-Powered Conversation Starter Suggestions
**What it is:** When users match, the app suggests 3 personalized conversation starters based on shared interests, conditions, and roles.

**Why it matters:** Many neurodivergent and mentally ill users struggle with social initiation. This removes a barrier and increases message quality.

**Implementation detail:**
- After match, both users see: "Suggested openers based on your match:"
  - "I see you're also into [shared interest]—what drew you to that?"
  - "Your role is [role] and so is mine—what does that mean to you?"
  - "We both mentioned [condition]—how do you manage it day-to-day?"
- Users can send suggested message or write their own
- Track which openers lead to longer conversations (optimize over time)

**Why this works:** Reduces friction for users who struggle with social initiation. Increases match quality by encouraging meaningful first messages.

**Reference:** No competitor does this; it's a genuine delight for neurodivergent/anxious users.

---

### 2. Mental Health Milestone Celebrations
**What it is:** In-app notifications celebrating user milestones (e.g., "You've been in recovery for 6 months—celebrate your progress!").

**Why it matters:** Users with mental health conditions face shame and isolation. Celebrating milestones (therapy anniversaries, medication adjustments, time in recovery) builds community and normalizes mental health progress.

**Implementation detail:**
- Optional: Users can set milestones in their profile (therapy start date, recovery anniversary, etc.)
- App sends notification on anniversary: "It's been 1 year since you started therapy—celebrate your progress!"
- Option to share milestone with matches or keep private
- Community feed (optional) shows others' milestones: "Sarah celebrated 6 months of DBT treatment today!"

**Why this works:** Differentiates MindMatch as a platform that cares about wellbeing, not just dating. Creates positive associations with the app.

**Reference:** No competitor does this; it's unique to mental health dating.

---

### 3. Role-Play Scenario Guides
**What it is:** In-app guides for users exploring specific role dynamics (e.g., "Caregiver-Dependent Dating: Communication Tips").

**Why it matters:** Users exploring role-based relationships may feel lost. Guides normalize these dynamics and provide practical advice.

**Implementation detail:**
- **Scenario Guides** (in-app resource library):
  - "Dominant-Submissive Dynamics: Building Trust & Communication"
  - "Caregiver-Dependent Relationships: Healthy Boundaries"
  -