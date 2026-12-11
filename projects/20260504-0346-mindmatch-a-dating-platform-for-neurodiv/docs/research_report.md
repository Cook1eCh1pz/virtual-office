# ACTIONABLE FEATURE SUGGESTIONS FOR MINDMATCH

## TABLE-STAKES FEATURES
*(Every competitor has these; we must have them to be viable)*

### 1. Real-Time Messaging with WebSocket Support
**Why it matters:** Feeld excels here; Hiki and Dateability lag badly. Users expect instant message delivery, typing indicators, and read receipts. This is baseline expectation for 2025 dating apps.

**Implementable spec:**
- WebSocket-based real-time chat (already in your tech stack)
- Typing indicators ("User is typing...")
- Message read receipts with timestamps
- Message history persistence (last 100 messages visible on load)
- Push notifications for new messages (with user preference controls)
- Offline message queuing (messages sent while offline sync on reconnect)

**Reference:** Feeld users praise "robust chat features"; Hiki/Dateability users complain about delays and lack of real-time feedback.

---

### 2. Swipe-Based Discovery Interface (Tinder-Style)
**Why it matters:** All three competitors use swipe/like mechanics. Users expect frictionless, fast-paced discovery. This is the interaction model your target audience knows.

**Implementable spec:**
- Card-based swipe UI (left = pass, right = like)
- Batch loading (preload 5-10 profiles in background)
- Gesture support (swipe on mobile, click on desktop)
- Undo button (last 5 swipes recoverable)
- Profile carousel (multiple photos, swipe through images)
- Profile detail modal (tap card to expand before swiping)

**Reference:** All three competitors use this; it's table-stakes. Your project already includes it.

---

### 3. User Verification & Profile Authenticity
**Why it matters:** All three competitors struggle with safety. Users report encountering fake/bad-faith profiles. Photo verification is baseline trust-building.

**Implementable spec:**
- Photo verification badge (user takes selfie matching uploaded photo)
- Email/phone verification (SMS or email confirmation)
- Optional video verification (30-second intro video)
- Report/block functionality visible and easy to find
- Profile review queue (new profiles manually reviewed before going live)
- Banned user list (prevent re-registration of bad actors)

**Reference:** Feeld/Hiki/Dateability all criticized for safety gaps. This is non-negotiable for a mental-health-focused app.

---

### 4. Profile Customization & Self-Expression
**Why it matters:** Feeld's tagging system and Hiki's ND-specific fields show users need nuanced ways to express themselves beyond photos.

**Implementable spec:**
- Bio text field (500 character limit)
- Photo upload (min 3, max 10 photos with drag-to-reorder)
- Age, location, pronouns (required fields)
- Relationship status/openness (single, open to poly, etc.)
- Interests/hobbies (multi-select tags)
- Verification badges displayed prominently

**Reference:** Feeld excels here with extensive tagging; Hiki/Dateability are more limited. Your MBTI + role-based system will build on this.

---

### 5. Search & Filter Functionality
**Why it matters:** Users need to narrow discovery by location, age, preferences. Without filters, swipe fatigue sets in fast.

**Implementable spec:**
- Filter by age range (slider, 18-65)
- Filter by distance (location radius: 5-100 km)
- Filter by relationship openness (single, poly, open, etc.)
- Filter by online status (show only active users)
- Saved filters (users can save 3 default filter sets)
- Search by username (optional feature for later)

**Reference:** All three competitors offer this. Hiki users complain about limited filtering options.

---

### 6. Notification System
**Why it matters:** Users need to stay engaged. Notifications drive retention and prevent app churn.

**Implementable spec:**
- New match notifications (with user photo thumbnail)
- New message alerts (with message preview, if user enabled)
- Profile view notifications (optional; users can disable)
- Like notifications (optional; can be batched hourly/daily)
- In-app notification center (bell icon, last 20 notifications)
- Notification settings per notification type (push, email, in-app)

**Reference:** Standard across all three; users expect this.

---

## DIFFERENTIATORS
*(Features that set MindMatch apart from existing solutions)*

### 1. Mental Health Condition + Relationship Role Matching Algorithm
**Why it matters:** **UNIQUE TO MINDMATCH.** No competitor matches based on mental health diagnosis (BPD, hypersexuality, etc.) + relationship role preferences (caregiver/dependent, Dom/sub). This is your core differentiator.

**Implementable spec:**
- Condition selection (multi-select from curated list: BPD, anxiety, depression, hypersexuality, bipolar, PTSD, OCD, etc.)
- Role preference selection (Caregiver, Dependent, Switch, Independent, Dominant, Submissive, Nurturing, Mentee, Mentor)
- Compatibility scoring (algorithm weights: condition compatibility 40%, role compatibility 40%, MBTI 20%)
- Match reason display (show user why they matched: "You're both BPD + seeking caregiver dynamics")
- Condition privacy control (users choose if condition is visible on profile or only to matches)

**Why users will love it:**
- Eliminates need to repeatedly explain mental health needs to matches
- Matches people with shared understanding of psychiatric challenges
- Enables transparent negotiation of power dynamics upfront
- Reduces mismatched expectations (e.g., person seeking caregiver doesn't match with independent-only user)

**Reference:** Feeld has role/dynamic tagging but ignores mental health. Hiki ignores role dynamics. Dateability ignores both. MindMatch owns this.

---

### 2. Asymmetric Messaging (One-Way Initiation Rights)
**Why it matters:** **UNIQUE TO MINDMATCH.** Power-dynamic dating requires asymmetric communication. In caregiver/dependent or Dom/sub pairings, users may want the "dependent" or "submissive" role to not initiate messages (safety, power negotiation). No competitor offers this.

**Implementable spec:**
- Message initiation setting per user (can I initiate messages? can matches initiate to me?)
- Role-based defaults (Dependent role: receive-only by default; Caregiver role: can initiate)
- Override per match (allow specific user to message you despite role settings)
- Clear UI indicator (when viewing profile, show if you can message them or if they can message you)
- Notification on mismatch (if both users have initiation disabled, show friendly message: "You both prefer to receive messages. One of you will need to adjust settings to start chatting.")

**Why users will love it:**
- Enables safe power-dynamic exploration (submissive user doesn't have to manage initiating contact)
- Reduces pressure on users with anxiety/depression (can opt to receive-only)
- Aligns with consent-focused design (explicit control over who can contact you)
- Unique safety feature: prevents harassment (user can set to receive-only, blocking unsolicited contact)

**Reference:** Feeld's "Like" system allows browsing without pressure, but doesn't restrict initiation rights. This is a novel MindMatch feature.

---

### 3. MBTI-Based Personality Compatibility Scoring
**Why it matters:** Your project spec includes MBTI matching. Competitors don't use personality frameworks in matching. This adds another layer of compatibility beyond condition/role.

**Implementable spec:**
- MBTI quiz on signup (16 Personalities test, 12-minute assessment)
- Compatibility scoring (algorithm: compatible pairs like INFP-ENFJ, INTJ-ENFP get +compatibility boost)
- Display MBTI on profile (with brief description: "The Mediator" or "The Logistician")
- Filter by MBTI (optional: users can filter by specific types)
- Compatibility breakdown in match reason ("You're both INFP (both Mediators) - high emotional alignment")

**Why users will love it:**
- Adds psychological depth to matching (not just swipes + condition)
- Helps users understand communication style differences upfront
- MBTI is popular in mental health communities (therapists often discuss it)
- Reduces friction: "Why do we clash?" → "INTJ + ENFP often need to communicate expectations clearly"

**Reference:** Feeld ignores MBTI; Hiki/Dateability ignore it. MindMatch can own personality-based matching in this niche.

---

### 4. Community Forum + Peer Support Spaces
**Why it matters:** Hiki has community features; Feeld has events/discussions. Users want to connect beyond dating—seek advice, share experiences, reduce isolation. Mental health users especially need peer support.

**Implementable spec:**
- Condition-specific forums (BPD support thread, anxiety community, etc.)
- Role-specific forums (Caregivers' lounge, Dependents' space, etc.)
- Moderated discussion boards (topics: communication tips, boundary-setting, managing flare-ups)
- Weekly themed discussions (e.g., "Managing BPD in relationships," "Hypersexuality and consent")
- Peer support matching (connect with non-romantic mentors in your condition)
- Content library (curated articles, videos, resources on mental health + relationships)

**Why users will love it:**
- Reduces stigma (seeing others with same condition normalizes struggles)
- Provides education (learn how others manage relationships with BPD, etc.)
- Builds community beyond dating (some users may not find matches but find support)
- Increases retention (users stay for community even if dating stalls)

**Reference:** Hiki excels here; Feeld has it; Dateability lacks it. MindMatch should lean into this for mental health users.

---

### 5. Role-Based Profile Templates & Guidance
**Why it matters:** Users new to non-traditional relationship dynamics may not know how to express their role/needs. Templates reduce friction and improve match quality.

**Implementable spec:**
- Role-specific profile prompts (Caregiver: "What does caregiving mean to you?", Dependent: "What support do you need?")
- Pre-filled bio suggestions (e.g., "I'm a BPD individual seeking a caregiver partner who understands emotional dysregulation")
- Condition-specific tips (e.g., "BPD folks: be transparent about your triggers to set expectations")
- Example profiles (anonymized examples of well-filled caregiver/dependent profiles)
- Guided setup flow (step through condition → role → MBTI → interests → bio in order)

**Why users will love it:**
- Reduces anxiety about "doing it right" (templates provide scaffolding)
- Improves match quality (users articulate needs clearly → better matches)
- Onboarding feels supportive, not clinical (tone is warm, not diagnostic)

**Reference:** Dateability has condition-focused guidance; Hiki has ND-specific onboarding. MindMatch combines this with role-based templates.

---

### 6. Safety Toolkit: Reporting, Blocking, Safety Planning
**Why it matters:** All three competitors struggle with safety. Mental health users are vulnerable (may be in crisis, medication-dependent, emotionally dysregulated). MindMatch needs robust safety tools.

**Implementable spec:**
- One-tap block (block user, remove from matches, prevent re-contact)
- Detailed reporting (report for: harassment, fake profile, inappropriate content, safety concern)
- Report reason + description field (users can provide context)
- Moderation response notifications (user notified when report is reviewed)
- Safety resources link (in-app access to crisis hotlines, mental health resources)
- Trusted contact feature (optional: add emergency contact, visible only to you)
- "Safety mode" toggle (hide online status, disable location sharing, receive-only messaging)

**Why users will love it:**
- Empowers users (they control their safety, not just relying on app moderation)
- Mental health-specific (crisis resources built-in, not generic)
- Transparency (users know reports are taken seriously)
- Reduces fear of bad actors (clear path to remove them)

**Reference:** All three competitors criticized for weak safety tools. MindMatch can be the safest option in this niche.

---

## DELIGHTERS
*(Unexpected features that would wow users)*

### 1. Relationship Readiness Quiz & Compatibility Report
**Why it matters:** Users with mental illness often struggle with relationship readiness. A pre-match assessment could be therapeutic and prevent mismatches.

**Implementable spec:**
- Optional 10-minute quiz on signup (assess: emotional stability, communication skills, commitment readiness, trigger awareness)
- Generates personalized "Readiness Report" (e.g., "You score high on emotional awareness but low on conflict resolution—consider therapy before dating")
- Report shareable with matches (optional: "I'm working on X, would you be patient with me?")
- Readiness score displayed on profile (0-100, helps matches understand where you're at)
- Resource recommendations (if low readiness: suggest therapy apps, books, support groups)

**Why it delights:**
- Positions MindMatch as genuinely caring about user wellbeing, not just matchmaking
- Reduces failed relationships (users understand their own needs better)
- Therapy-adjacent (users feel supported, not judged)
- Unique positioning (no dating app does this)

---

### 2. Condition Flare-Up Pause Feature
**Why it matters:** Mental health is cyclical. Users may need to pause dating during a depressive episode, manic episode, or BPD crisis. Most apps don't accommodate this.

**Implementable spec:**
- "Pause account" button (hide profile, disable new matches, keep existing chats visible)
- Set pause duration (1 week, 1 month, custom)
- Auto-reactivation (profile goes live again after pause ends)
- Pause reason (optional: "Managing a flare-up—back soon!")
- Notification to existing matches (optional: "I'm taking a break; I'll be back [date]")
- No penalty (paused accounts don't affect match algorithms or ranking)

**Why it delights:**
- Acknowledges mental health reality (not everyone is dating-ready all the time)
- Reduces ghosting (users can pause instead of abandoning matches)
- Supportive tone (app says "take care of yourself")
- Reduces app abandonment (users come back instead of deleting)

---

### 3. Guided Conversation Starters for Role-Based Dynamics
**Why it matters:** Users exploring caregiver/dependent or Dom/sub dynamics may not know how to negotiate boundaries. Conversation prompts reduce awkwardness.

**Implementable spec:**
- Prompt library (curated questions for different role combinations)
- Examples:
  - Caregiver/Dependent: "What does emotional support look like to you?" "How do you prefer to be comforted during a crisis?"
  - Dom/Sub: "What are your hard limits?" "How do you prefer to communicate during scenes?"
  - General: "How do you handle conflict?" "What are your deal-breakers?"
- One-tap send (user can send prompt to match with one click)
- Response tracking (see if match answered, when they answered)
- Optional: AI-generated follow-ups (app suggests follow-up questions based on answers)

**Why it delights:**
- Reduces anxiety (users don't have to invent questions)
- Improves communication (structured prompts lead to deeper conversations)
- Normalizes boundary-setting (framing it as expected part of dating)
- Unique to MindMatch (no competitor does this)

---

### 4. Mood Check-In & Match Timing
**Why it matters:** Users with depression/anxiety may avoid dating when in bad headspace. Gentle check-ins could improve experience.

**Implementable spec:**
- Optional daily mood check-in (emoji-based: 😭😞😐😊😄)
- Mood history (users can see their own trends over time)
- Smart matching pause (if user consistently sad/anxious, gently suggest pause: "We noticed you've been struggling. Want to take a break?")
- Match filtering (optional: only show matches when user is in "good headspace")
- Mood-based recommendations (if sad: suggest community forum instead of swiping)

**Why it delights:**
- Therapeutic (users gain insight into patterns)
- Supportive (app shows it cares about emotional state, not just engagement)
- Reduces regrettable matches (users don't swipe during depressive episodes)
- Data-driven wellness (users see their own mental health trends)

---

### 5. Verified Therapist Network (Optional)
**Why it matters:** Users dating while managing serious mental illness may benefit from therapist support. Partner with therapists to offer discounted sessions or referrals.

**Implementable spec:**
- Directory of participating therapists (filtered by specialty: BPD, couples therapy, etc.)
- "Get therapy support" link in-app (users can book sessions at reduced rate)
- Therapist-