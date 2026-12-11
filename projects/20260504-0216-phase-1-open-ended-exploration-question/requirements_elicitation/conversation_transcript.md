# Dating App for Mentally Disabled Community - Requirements Elicitation Conversation

## PHASE 1: OPEN-ENDED EXPLORATION

### Question 1 (Open-Ended): Problem Statement & Vision

**BA:** Can you tell me about the problem you're trying to solve with this dating app? What gap or need have you identified for mentally disabled people in the dating space?

**User Response:** "We are trying to solve the problem for people who have serious mentally ill issues such as BPD, hypersexuality... essentially the people who are like chronically online and edate but an official platform for them, except we want them to meet in real life. The idea is inspired by the community I'm in which is people like this."

**BA Reflection & Understanding:** 

So if I'm hearing you correctly, you're identifying a specific community of people with conditions like BPD and hypersexuality who are currently engaging in online dating and e-dating (emotional dating/online relationships), but there's no dedicated, safe platform that actually facilitates real-life meetings for them. You want to create an official platform that bridges that gap—moving them from purely online interactions to actual in-person connections. And this is inspired by your own community that you're part of. Is that accurate?

**Assumptions Flagged:**
- You're targeting adults with serious mental health conditions (BPD, hypersexuality, and similar)
- Current alternatives (mainstream dating apps) are not meeting this community's needs
- There's a trust/safety concern with mainstream platforms for this population
- The community is currently scattered across Discord, Reddit, or other online spaces

---

### Question 2 (Open-Ended): User Base & Community

**BA:** Before we go deeper into features, help me understand the community better. Who exactly are the people you want to serve?

**User Response:** "18-28, it's international range, but for now we can cap it to UK. Their primary needs when it comes to dating is their partner either being therapist, daddy, mommy, kitten, caretaker, mental support, pet, etc.. along those lines. Toxic relationship but that works. We need to emphasize scalability. Being judged or criticised for their looks is their main cause of feeling unsafe, or meeting creeps."

**BA Reflection & Understanding:** 

Let me mirror back what I'm hearing: Your users are 18-28 years old, currently UK-focused but designed for international expansion. Critically, they're seeking role-based relationships—caregiver dynamics (therapist, daddy, mommy, caretaker), emotional support roles, or pet/kitten dynamics. You're acknowledging that some of these dynamics might be considered "toxic" by mainstream standards, but they work for this community. The platform needs to be built with scalability as a core architectural concern from day one. And on the safety side, the primary concerns are: (1) being judged/criticized for their appearance, and (2) encountering predatory users ("creeps"). Is that correct?

**Assumptions Flagged:**
- Age range: 18-28 (adults, some potentially vulnerable)
- Geographic: UK-first, but architecture must support international scaling
- Relationship dynamics are non-traditional and role-based (caregiver/dependent, pet play, etc.)
- Appearance-based judgment is a significant pain point
- Safety from predatory behavior is critical
- Scalability is a non-negotiable architectural requirement

---

### Question 3 (Clarifying): Safety, Safeguarding & Moderation

**BA:** This is important—you're serving a vulnerable population with specific relationship needs. Help me understand your approach to safety and safeguarding.

**User Response:** "For now we can just assume they are. This won't be published yet so we can skip the age verification for now. For creeps detection—lying on age, the messages they send and the way they interact. The easiest way to catch them off is by making a report system that will just shadowban them. No, we want profiles. We can do photos optional but hidden until connection, that can be toggle on and off option. Nah, this system is to get people who are in the same boat to just meet someone like them to be with."

**BA Reflection & Understanding:** 

Okay, so let me mirror this back:

1. **Age Verification:** For MVP/pre-launch, you're skipping formal age verification—assuming users are honest about their age.

2. **Predator Detection & Moderation:** You'll catch predatory behavior through:
   - Detecting age lies in messages/interactions
   - Analyzing message content and interaction patterns
   - User reporting system
   - Consequence: shadowban (user appears banned to others but can't see they're banned)

3. **Photos/Profiles:** You DO want profiles, but photos are optional and can be toggled on/off by the user. Photos remain hidden until a connection is made between users.

4. **Core Mission:** This isn't about judgment or filtering by appearance—it's about creating a judgment-free space where people with similar mental health struggles can find each other and connect authentically.

**Assumptions Flagged:**
- MVP will skip formal age verification (risk acknowledged for pre-launch)
- Moderation is reactive (user reporting) + pattern detection (age lies, message analysis)
- Shadowban is preferred over visible bans
- Photo visibility is user-controlled and connection-gated
- Core value proposition: judgment-free matching for vulnerable population

---

### Question 4 (Clarifying): Core Features & Matching

**BA:** Now that I understand the safety philosophy, let me dig into the core features. You mentioned role-based relationships. Can you walk me through how that works?

**User Response:** "Selecting which roles wishing to play, only one profile and need to stick their role, no secondaries. Shared interest and complementary roles is good as well. It should be swiping. Swipe, if both swipe each other then you get to message each other. But give them the right to message each other first as well, even if not swiped mutually. It can be lust based, we can allow them love bomb each other."

**BA Reflection & Understanding:** 

Let me confirm my understanding:

1. **Profile & Role System:**
   - Users select ONE primary role and must stick with it (no secondary roles, no profile switching)
   - Examples: "I'm a caretaker," "I'm a kitten," "I'm a therapist," etc.
   - This role is permanent for that profile

2. **Matching Logic:**
   - Match by complementary roles (caretaker + dependent, therapist + patient, etc.)
   - Also consider shared interests/vibes
   - Manual browsing with swiping interface

3. **Connection & Messaging Flow:**
   - Primary flow: Mutual swipe → unlock messaging
   - Alternative flow: Users can message each other even without mutual swipes (one-way message requests)
   - Tone: The app explicitly allows and encourages "lust-based" connections and "love bombing" (intense, fast emotional escalation)

**Assumptions Flagged:**
- One profile per user, role is permanent and non-negotiable
- Matching combines role compatibility + shared interests
- Asymmetric messaging is allowed (message without mutual swipe)
- The app is explicitly permissive of intense emotional dynamics and lust-based connections

---

### Question 5 (Clarifying): Roles, Interests & Discovery

**BA:** Let's clarify the role system and how users discover each other. What interests or characteristics should we track?

**User Response:** "Shared interest and hobbies mostly focused around video games, and type of stuff they're interested in. This can be added customizable so the user can type it in. We can have 16 personality question thing for personality questionnaire. Yeah, the recipient sees the message immediately, they can respond without swiping back to keep their algo safe. No restrictions. We should put in similar locations together so they can go on dates. Relationship preference we need to have like any other dating app. Mental health conditions they can disclose it or not, it's up to the user."

**BA Reflection & Understanding:** 

Let me mirror back what I'm hearing:

1. **Shared Interests & Hobbies:**
   - Primary focus: video games and entertainment
   - Users can add custom interests/hobbies in their own text (open-ended, not predefined list)
   - This is searchable/matchable for discovering similar people

2. **Personality Questionnaire:**
   - 16-question personality assessment (possibly Myers-Briggs style or similar framework)
   - Helps with matching and understanding compatibility

3. **One-Way Messaging:**
   - Messages are visible immediately to recipient (no pending state)
   - Recipient can respond WITHOUT swiping back (asymmetric interaction)
   - No message limits or restrictions
   - Rationale: Users want to keep their swiping algorithm "safe" (not influenced by message interactions)

4. **Location-Based Matching:**
   - Users with similar locations should be grouped together
   - Goal: Facilitate real-life dates
   - Presumably UK-based for MVP, with international scaling in mind

5. **Relationship Preferences:**
   - Standard dating app relationship preference fields (looking for casual, serious, etc.)
   - Can be customized similar to other dating apps

6. **Mental Health Disclosure:**
   - Optional field
   - Users choose whether to disclose their conditions or not
   - Not required, not mandatory

**Assumptions Flagged:**
- Interests are user-typed (free-form text), not predefined tags
- Personality assessment is 16 questions (standardized framework)
- Location matching is critical for MVP (UK-focused)
- Relationship preferences follow standard dating app conventions
- Mental health disclosure is voluntary and privacy-respecting

---

### Question 6 (Clarifying): Technical & Functional Details

**BA:** Now let me dig into some technical and functional specifics around personality assessment, location matching, and the swiping algorithm.

**User Response:** "Yeah Myers Briggs. By combination of all for swiping algo. For relationship all of them. Profile should have all you mentioned. Location matching should see city area, just like how any other dating app would do pretty much."

**BA Reflection & Understanding:** 

Perfect, let me confirm:

1. **Personality Framework:**
   - Myers-Briggs Type Indicator (MBTI)
   - 16 personality types
   - Users complete a 16-question assessment to determine their type
   - Type is displayed on profile (e.g., INFP, ESTJ, etc.)
   - Used for matching and compatibility assessment

2. **Swiping Algorithm:**
   - Combines MULTIPLE factors (not single-factor):
     - Role compatibility (complementary roles prioritized)
     - Shared interests/hobbies (keyword matching on custom interests)
     - Personality type compatibility (MBTI matching)
     - Location proximity (city/area level)
   - Not influenced by message history
   - Presumably shows profiles in some order based on this combination

3. **Relationship Preference Options:**
   - All standard options available:
     - Casual dating
     - Serious relationship
     - Friendship
     - Roleplay/online only
     - (Any others standard to dating apps)
   - Users select what they're looking for

4. **Profile Display:**
   - Shows: Age, role, location (city/area), interests, personality type (MBTI)
   - Photos: Optional and hidden until connection/match
   - Bio/about me: Available
   - Mental health disclosure: Optional

5. **Location Matching:**
   - Standard dating app approach: city/area level visibility
   - Not exact address/coordinates
   - Users can filter by proximity or browse by area

**Assumptions Flagged:**
- MBTI is the personality framework (16 types)
- Swiping algorithm is multi-factor (role + interests + personality + location)
- All standard relationship preferences are supported
- Location is shown at city/area granularity, not exact coordinates
- Profile visibility is similar to mainstream dating apps

---

## PHASE 2: NARROWING DOWN WITH CLOSED QUESTIONS

### Question 7 (Clarifying): User Flow & Features

**BA:** Let me clarify the user flow and some additional features. I have a few specific questions:

**1. Discovery & Browsing:**
   - Should users be able to search/filter by specific criteria (role, location, interests)?
   - Or just browse profiles one-by-one with the swiping interface?
   - Should there be a "discover" feed or "explore" section?

**2. Matching & Notifications:**
   - When two users match (mutual swipe), what happens?
   - Instant notification?
   - Match screen?
   - Automatic messaging unlock?
   - Should users see who liked them before they like back?

**3. Additional Features:**
   - Should there be a "favorites" or "like" feature separate from swipe?
   - Should users be able to "undo" a swipe?
   - Should there be a "super like" or "boost" feature?

**4. Onboarding Flow:**
   - What's the sequence?
   - Sign up → Create profile → Take personality test → Upload photos → Start swiping?
   - Or different order?

**5. Blocking & Reporting:**
   - How should blocking work? (Mutual block, one-way block?)
   - Should reported users be immediately shadowbanned or reviewed first?
   - Can blocked users still see your profile?

**User Response:** [Awaiting user input on Question 7]

---

## PHASE 3: EDGE CASES & ACCEPTANCE CRITERIA

### Question 8 (Probing): Role Complementarity & Edge Cases

**BA:** I want to understand the role system better, especially edge cases:

**1. Role Complementarity:**
   - Which roles are considered "complementary"? Can you give me a matrix?
   - Example: Therapist ↔ Patient, Caretaker ↔ Dependent, Daddy ↔ Kitten
   - What about two users with the SAME role? (e.g., two kittens, two caretakers)
   - Should the algorithm show them to each other, or deprioritize?

**2. Role Permanence:**
   - You said "stick their role"—does this mean they can NEVER change it?
   - Or can they change it, but only by deleting and recreating the profile?
   - What if someone's needs evolve over time?

**3. Non-Complementary Matches:**
   - If someone is a "kitten" and they match with another "kitten," should they still be able to message?
   - Or should the app prevent/discourage non-complementary matches?

**User Response:** [Awaiting user input]

---

### Question 9 (Probing): Message Restrictions & Harassment

**BA:** You mentioned "no restrictions" on messaging. I want to clarify some safety boundaries:

**1. Message Content:**
   - Are there ANY restrictions on message content?
   - Should the app filter/block messages containing:
     - Explicit sexual content?
     - Slurs or hate speech?
     - Links to external sites?
     - Phone numbers or contact info?

**2. Message Spam:**
   - Can one user send unlimited messages to another user?
   - Should there be rate limiting (e.g., max 5 messages per hour)?
   - Or truly "no restrictions"?

**3. Harassment & Blocking:**
   - If someone receives unwanted messages, can they block the sender?
   - Should blocked users be able to see that they're blocked?
   - Can they unblock themselves or appeal?

**User Response:** [Awaiting user input]

---

### Question 10 (Probing): Photo Visibility & Privacy

**BA:** Let me clarify the photo system, as it's critical for safety:

**1. Photo Visibility Timeline:**
   - You said photos are "hidden until connection"—what exactly is a "connection"?
   - Is it: mutual swipe → photos unlock?
   - Or: first message sent/received → photos unlock?
   - Or: mutual agreement to meet → photos unlock?

**2. Photo Toggling:**
   - When you say users can "toggle on and off," do you mean:
     - They can toggle their OWN photos visibility for everyone?
     - Or they can toggle visibility per-match (different for each person)?

**3. Photo Requirements:**
   - Can a user have ZERO photos and still use the app?
   - Should the algorithm deprioritize users with no photos?
   - Or is it truly optional with no penalty?

**4. Photo Moderation:**
   - Will you moderate photos for inappropriate content?
   - Or is it user-reported only?

**User Response:** [Awaiting user input]

---

### Question 11 (Probing): Scalability & Technical Constraints

**BA:** You mentioned scalability is critical. Let me understand the technical vision:

**1. Current Scale:**
   - What's your target user base for MVP launch?
   - 100 users? 1,000? 10,000?
   - What's the growth trajectory you're planning for?

**2. Geographic Scaling:**
   - After UK, which countries/regions are next?
   - Should the app support multiple languages from day one?
   - Or English-only initially?

**3. Infrastructure:**
   - Do you have preferences for tech stack (cloud provider, database, etc.)?
   - Or is this open to the development team?

**4. Real-Time Features:**
   - Do you need real-time notifications for messages?
   - Or is polling/background refresh acceptable?

**User Response:** [Awaiting user input]

---

### Question 12 (Probing): Monetization & Business Model

**BA:** Before we finalize, I want to understand the business model:

**1. Revenue Model:**
   - Is this free-to-use?
   - Freemium with premium features?
   - Subscription-based?
   - Ad-supported?

**2. Premium Features (if applicable):**
   - What would premium unlock?
   - Unlimited likes/swipes?
   - See who liked you?
   - Boost visibility?
   - Remove ads?

**3. User Acquisition:**
   - How are you planning to reach the target community?
   - Discord communities? Reddit? TikTok?
   - Word-of-mouth?

**User Response:** [Awaiting user input]

---

### Question 13 (Probing): Mental Health & Duty of Care

**BA:** This is sensitive but important. How are you thinking about duty of care and mental health support?

**1. Crisis Support:**
   - Should the app have crisis hotline links or mental health resources?
   - Or is that out of scope?

**2. Predator/Abuse Detection:**
   - Beyond shadowbanning, should you have escalation procedures?
   - When should you involve authorities?

**3. User Consent & Expectations:**
   - Should users agree to terms acknowledging this is a dating app, not therapy?
   - Should there be disclaimers about relationship dynamics?

**4. Data Privacy:**
   - How will you handle sensitive mental health disclosures?
   - GDPR compliance?
   - Data retention policies?

**User Response:** [Awaiting user input]

---

### Question 14 (Probing): MVP Scope & Phasing

**BA:** To wrap up, let me clarify what's in scope for MVP vs. future phases:

**1. MVP Features (Must-Have for Launch):**
   - User signup and profile creation
   - Role selection
   - MBTI personality test
   - Swiping interface
   - Mutual match + messaging
   - Photo visibility (hidden until match)
   - Reporting system
   - Basic moderation (shadowban)
   - Location-based matching (UK only)

   Is this correct? Anything missing or should be deprioritized?

**2. Future Phases (Post-MVP):**
   - International expansion (other countries)
   - Advanced search/filtering
   - Video profiles or voice messages?
   - Group chats or community features?
   - In-app event matching?
   - Premium features?
   - Mobile app (if starting with web)?

**3. Known Constraints:**
   - Timeline for MVP launch?
   - Budget constraints?
   - Team size/skills?
   - Technical debt or legacy systems to integrate with?

**User Response:** [Awaiting user input]

---

### Question 15 (Final Confirmation): Acceptance Criteria & Success Metrics

**BA:** Finally, let me confirm what success looks like for this project:

**1. Functional Acceptance Criteria:**
   - Users can sign up, create a profile, and start swiping within 2 minutes?
   - Matches and messaging work reliably?
   - Photos are hidden until connection is made?
   - Shadowban system works as intended?

**2. Non-Functional Acceptance Criteria:**
   - App loads in under 3 seconds?
   - Supports at least 10,000 concurrent users?
   - 99.9% uptime SLA?
   - Complies with GDPR and UK data protection laws?

**3. Success Metrics (Post-Launch):**
   - What KPIs matter most?
   - User retention rate?
   - Match rate?
   - Message frequency?
   - Real-life date conversion?
   - User satisfaction/NPS?

**4. Risk Mitigation:**
   - What are your biggest concerns?
   - Regulatory/legal issues?
   - Safety incidents?
   - Technical failures?
   - User adoption/network effects?

**User Response:** [Awaiting user input]

---

## SUMMARY OF REQUIREMENTS GATHERED

### Core Value Proposition
A judgment-free dating platform for 18-28 year-olds in the UK with serious mental health conditions (BPD, hypersexuality, etc.) who seek role-based relationships (caregiver/dependent dynamics, emotional support, etc.) and want to meet in real life instead of just e-dating.

### Key Design Principles
1. **Judgment-Free:** Photos optional and hidden until connection; no appearance-based filtering
2. **Role-Based Matching:** Complementary role matching (therapist ↔ patient, caretaker ↔ kitten, etc.)
3. **Asymmetric Messaging:** Users can message without mutual swipe; messages visible immediately
4. **Safety-First:** Shadowban system, pattern detection for predators, user reporting
5. **Scalable Architecture:** Built to scale internationally beyond UK MVP

### User Profile
- **Age:** 18-28
- **Geography:** UK (MVP), international (future)
- **Needs:** Role-based relationships, emotional support, caregiver dynamics, judgment-free space
- **Pain Points:** Appearance-based judgment, predatory users, lack of dedicated platform

### Core Features (MVP)
1. User authentication and profile creation
2. One-time role selection (permanent)
3. MBTI personality questionnaire (16 questions)
4. Custom interests/hobbies (free-form text)
5. Location-based matching (city/area level)
6. Swiping interface (multi-factor algorithm)
7. Mutual match → messaging unlock
8. One-way messaging (without mutual swipe)
9. Photos optional, hidden until connection, toggleable
10. Relationship preference selection
11. Optional mental health disclosure
12. User reporting system
13. Shadowban moderation

### Open Questions & Assumptions to Clarify
1. Which roles are complementary? (Matrix needed)
2. Can users change roles, or is it permanent?
3. Message content restrictions (if any)?
4. Photo visibility trigger (mutual swipe vs. first message)?
5. MVP user scale target?
6. Monetization model?
7. Duty of care and mental health support approach?
8. Success metrics and KPIs?

---

**Status:** Awaiting user responses to Questions 7-15 to complete requirements elicitation.

