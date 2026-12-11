# DATING APP FOR MENTALLY ILL COMMUNITY
## Complete Requirements Elicitation Transcript

---

## PHASE 1: OPEN-ENDED EXPLORATION

### Question 1: Problem Statement & Vision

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

### Question 2: User Base & Community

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

### Question 3: Safety, Safeguarding & Moderation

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

### Question 4: Core Features & Matching

**BA:** Now that I understand the safety philosophy, let me dig into the core features. You mentioned role-based relationships. How should the role system work, and what's your vision for matching?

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

### Question 5: Roles, Interests & Discovery

**BA:** Let's clarify the role system and how users discover each other. What interests or characteristics should be searchable or matchable?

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

### Question 6: Technical & Personality Framework

**BA:** Now let me dig into some technical and functional specifics around personality assessment, location matching, and the swiping algorithm. Should we use Myers-Briggs for the personality framework?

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

## PHASE 2: NARROWING & SPECIFICS

### Question 7: User Flow & Discovery Features

**BA:** Let me clarify the user flow and some additional features. I have a few specific questions:

1. **Discovery & Browsing:** Should users be able to search/filter by specific criteria (role, location, interests)? Or just browse profiles one-by-one with the swiping interface? Should there be a "discover" feed or "explore" section?

2. **Matching & Notifications:** When two users match (mutual swipe), what happens? Instant notification? Match screen? Automatic messaging unlock? Should users see who liked them before they like back?

3. **Additional Features:** Should there be a "favorites" or "like" feature separate from swipe? Should users be able to "undo" a swipe? Should there be a "super like" or "boost" feature?

4. **Onboarding Flow:** What's the sequence? Sign up → Create profile → Take personality test → Upload photos → Start swiping? Or different order?

5. **Blocking & Reporting:** How should blocking work? (Mutual block, one-way block?) Should reported users be immediately shadowbanned or reviewed first? Can blocked users still see your profile?

**User Response:** [Awaiting detailed response on user flow specifics]

---

### Question 8: Messaging & Communication

**BA:** Let's dig deeper into the messaging experience:

1. **Message Visibility:** You mentioned messages are visible immediately. Should messages be organized in a "chat" or "inbox" view? Should there be a conversation history?

2. **Message Restrictions:** You said "no restrictions"—does that mean:
   - No character limits?
   - No image/media sharing restrictions?
   - No rate limiting on messages?
   - Users can send as many messages as they want to anyone?

3. **Message Notifications:** Should users get notifications for new messages? Push notifications? In-app notifications?

4. **Read Receipts:** Should users see if a message has been read? Should there be "typing" indicators?

5. **Conversation Deletion:** Can users delete conversations or messages? Should there be a permanent record?

**User Response:** [Awaiting detailed response on messaging specifics]

---

### Question 9: Profile Completeness & Data Requirements

**BA:** Let me clarify what data we're collecting and how complete a profile needs to be:

1. **Required vs. Optional Fields:**
   - Required: Age, role, location?
   - Optional: Photos, interests, mental health disclosure, relationship preference?
   - Should users be able to start swiping with an incomplete profile?

2. **Bio/About Section:** Should users have a free-text bio section? Character limit? Should it be searchable?

3. **Photo Requirements:** You said photos are optional—but is at least ONE photo required for the profile to be visible? Or can users have zero photos?

4. **Role Selection:** When selecting a role, should there be a predefined list (therapist, caretaker, kitten, etc.) or can users type custom roles?

5. **Interest Tags:** Should interests be free-form text (like a bio), or should users select from predefined tags, or both?

**User Response:** [Awaiting detailed response on profile data]

---

### Question 10: Scalability & Technical Architecture

**BA:** You mentioned scalability is critical. Let me understand the technical vision:

1. **Scale Expectations:** What's your vision for user growth?
   - MVP launch: How many users do you expect in the first 3 months?
   - 1-year target?
   - 5-year vision?

2. **International Expansion:** You said UK-first, but international scaling. Which countries/regions are you targeting next?

3. **Technical Stack Preferences:** Do you have any preferences for:
   - Backend (Node.js, Python, Go, etc.)?
   - Frontend (React, Vue, Flutter, etc.)?
   - Database (PostgreSQL, MongoDB, etc.)?
   - Hosting (AWS, GCP, Azure, etc.)?

4. **Real-Time Requirements:** Do you need:
   - Real-time messaging (WebSockets)?
   - Real-time notifications?
   - Real-time location updates?

5. **Performance Requirements:** Any specific targets for:
   - Page load times?
   - Message delivery latency?
   - Swipe responsiveness?

**User Response:** [Awaiting detailed response on scalability]

---

### Question 11: Moderation & Safety Operations

**BA:** Let's dig deeper into how moderation and safety will actually work operationally:

1. **Shadowban Details:**
   - When a user is shadowbanned, do they:
     - Still see their own profile?
     - Still see other profiles?
     - Still receive messages from non-banned users?
     - Not appear in anyone else's swipe deck?
   - Can shadowbans be reversed?
   - Is there an appeal process?

2. **Reporting System:**
   - What reasons can users report for? (Predatory behavior, fake age, inappropriate messages, etc.)
   - Who reviews reports? (Manual moderation team? Automated system?)
   - What's the response time?
   - Should reports be anonymous?

3. **Age Verification (Future):**
   - When you move past MVP, how will you verify age? (ID verification? Selfie verification?)
   - What's your plan for the transition?

4. **Predatory Behavior Detection:**
   - You mentioned detecting age lies and message patterns. What specific patterns are you looking for?
   - Should the system flag certain keywords or phrases as suspicious?
   - Should there be an automated alert system?

5. **User Appeals & Support:**
   - If a user is shadowbanned, how do they appeal?
   - Should there be a support email or form?

**User Response:** [Awaiting detailed response on moderation operations]

---

### Question 12: Business Model & Monetization

**BA:** Let me understand the business model:

1. **Monetization Strategy:**
   - Will this be free-to-use?
   - Freemium (free with premium features)?
   - Subscription-based?
   - Ad-supported?
   - Other?

2. **Premium Features (if applicable):**
   - If freemium, what would be behind a paywall?
   - Unlimited swipes?
   - Boost/visibility features?
   - Advanced filters?
   - Removing ads?

3. **Revenue Targets:**
   - Is profitability a goal, or is this community-driven?
   - Are you seeking investment or self-funding?

4. **Pricing:**
   - If subscription, what price point are you targeting?
   - Monthly? Annual? Both?

**User Response:** [Awaiting detailed response on business model]

---

### Question 13: Launch Timeline & MVP Scope

**BA:** Let me understand your timeline and MVP scope:

1. **MVP Launch Date:** When are you targeting for MVP launch?

2. **MVP Feature Set:** Which features are MUST-HAVE for MVP?
   - Profiles + swiping?
   - Messaging?
   - Personality test?
   - Photo upload?
   - Location matching?
   - All of the above?

3. **Post-MVP Roadmap:** What features are you planning for Phase 2, Phase 3, etc.?

4. **Team & Resources:**
   - How many developers/designers are working on this?
   - Do you have a backend engineer, frontend engineer, designer?
   - What's your timeline for hiring?

5. **Testing & QA:**
   - Do you have a testing plan?
   - Will you do beta testing with real users from the community?
   - How will you gather feedback?

**User Response:** [Awaiting detailed response on timeline and MVP scope]

---

### Question 14: Accessibility & Inclusivity

**BA:** Given that you're serving a vulnerable population, let me ask about accessibility:

1. **Accessibility Features:**
   - Should the app support screen readers (for visually impaired users)?
   - Should there be high-contrast mode options?
   - Should text be adjustable in size?
   - Should there be captions for any video content?

2. **Language Support:**
   - Should the MVP support multiple languages?
   - Just English for UK launch?
   - Any specific languages for international expansion?

3. **Neurodivergence Considerations:**
   - Should the interface be designed with ADHD-friendly features (less clutter, clear CTAs)?
   - Should there be options for users with anxiety (like the photo-hiding feature you already mentioned)?

4. **Content Warnings:**
   - Should users be able to add content warnings to their messages?
   - Should there be trigger warnings on profiles?

**User Response:** [Awaiting detailed response on accessibility]

---

## PHASE 3: VALIDATION & CONFIRMATION

### Question 15: Comprehensive Understanding Check

**BA:** Let me do a final comprehensive mirror-back to ensure I understand the full vision:

**Project Name:** Dating app for mentally ill community (18-28 year-olds with conditions like BPD, hypersexuality, etc.)

**Core Value Proposition:**
- Safe, judgment-free platform for role-based relationships
- Bridges gap between e-dating and real-life meetings
- Designed specifically for people with serious mental health conditions
- Emphasis on complementary relationship dynamics (caregiver/dependent, therapist/patient, pet/owner, etc.)

**Target Users:**
- Age: 18-28
- Location: UK-first, international scaling planned
- Mental health conditions: BPD, hypersexuality, and similar
- Primary pain points: Appearance-based judgment, encountering predatory users

**Core Features (MVP):**
1. **Profile System:**
   - One profile per user, permanent role selection
   - Roles: Therapist, caretaker, daddy/mommy, kitten/pet, mental support, etc.
   - Optional photos (hidden until connection, toggle on/off)
   - Free-form interests/hobbies (video games, entertainment focus)
   - MBTI personality type (16-question assessment)
   - Location (city/area level)
   - Relationship preference (casual, serious, friendship, roleplay, etc.)
   - Optional mental health disclosure

2. **Matching & Discovery:**
   - Swiping interface (one-by-one profile browsing)
   - Algorithm combines: role compatibility, shared interests, personality type, location
   - Mutual swipe → messaging unlock
   - Asymmetric messaging: Users can message without mutual swipe

3. **Messaging:**
   - Immediate message visibility
   - Recipient can respond without swiping back
   - No message restrictions
   - Message history/conversation view

4. **Safety & Moderation:**
   - User reporting system
   - Shadowban for predatory users (detected via age lies, message patterns)
   - No formal age verification for MVP (risk acknowledged)
   - Photo hiding until connection (privacy feature)

5. **Tone & Culture:**
   - Explicitly allows "lust-based" connections
   - Permits "love bombing" and intense emotional dynamics
   - Judgment-free space for non-traditional relationship dynamics
   - Emphasis on finding people "in the same boat"

**Architecture & Scalability:**
- Built for international scaling from day one
- Multi-factor matching algorithm
- Real-time or near-real-time messaging
- Location-based discovery

**Is this accurate? Are there any corrections or clarifications needed?**

---

## OPEN QUESTIONS & ASSUMPTIONS SUMMARY

### Critical Open Questions (Awaiting User Input):

1. **User Flow:**
   - How should the onboarding sequence work?
   - Should there be search/filter capabilities, or just swiping?
   - What happens on mutual match? (Notification? Match screen?)
   - Should users see who liked them before they like back?

2. **Messaging Details:**
   - What character/media limits on messages?
   - Should there be read receipts or typing indicators?
   - How are conversations organized?

3. **Profile Data:**
   - Which fields are required vs. optional?
   - Can users start swiping with incomplete profiles?
   - Should roles be predefined or custom?
   - Should interests be tags or free-form text?

4. **Moderation Operations:**
   - How will shadowbans work technically?
   - Who reviews reports? Manual or automated?
   - What's the appeal process?
   - What specific message patterns indicate predatory behavior?

5. **Business Model:**
   - Free vs. freemium vs. paid?
   - If freemium, what features are premium?
   - Revenue targets?

6. **Timeline & MVP:**
   - Launch date target?
   - Which features are MUST-HAVE for MVP?
   - What's the post-MVP roadmap?

7. **Technical Stack:**
   - Any preferences for backend, frontend, database, hosting?
   - Real-time requirements?
   - Performance targets?

8. **Team & Resources:**
   - How many people are working on this?
   - What roles are filled (engineering, design, product)?
   - Hiring plans?

9. **Accessibility:**
   - Should MVP support screen readers, high contrast, adjustable text?
   - Language support?
   - Neurodivergence-friendly features?

### Key Assumptions (Flagged for Confirmation):

1. **Age & Safety:**
   - MVP skips formal age verification (risk acknowledged)
   - Users are assumed to be 18+ and honest about age
   - Moderation is reactive (reporting) + pattern detection (age lies, message analysis)

2. **Relationship Dynamics:**
   - The app explicitly supports and encourages non-traditional, potentially "toxic" relationship dynamics
   - "Love bombing" and lust-based connections are intentional features
   - Users are seeking intense, emotionally enmeshed relationships

3. **Privacy & Appearance:**
   - Core safety feature: Photo hiding until connection (reduces appearance-based judgment)
   - Mental health disclosure is voluntary (not mandatory)
   - Location is shown at city/area level, not exact coordinates

4. **Matching & Algorithm:**
   - One profile per user, role is permanent and non-negotiable
   - Matching is multi-factor (not single-factor)
   - Message history does NOT influence swiping algorithm

5. **Scalability:**
   - Architecture must support international expansion
   - UK is MVP market, but global scaling is planned
   - Real-time or near-real-time messaging is expected

6. **Community Focus:**
   - This is a community-driven platform for people with similar struggles
   - Not a mainstream dating app
   - Judgment-free space is the core value proposition

---

## NEXT STEPS

To finalize requirements, please provide detailed responses to:

1. **Question 7:** User Flow & Discovery Features
2. **Question 8:** Messaging & Communication Details
3. **Question 9:** Profile Data Requirements
4. **Question 10:** Scalability & Technical Architecture
5. **Question 11:** Moderation & Safety Operations
6. **Question 12:** Business Model & Monetization
7. **Question 13:** Launch Timeline & MVP Scope
8. **Question 14:** Accessibility & Inclusivity
9. **Question 15:** Comprehensive Understanding Confirmation

Once these are answered, we can produce a final, detailed requirements specification document ready for development.

---

**Document Status:** DRAFT - Awaiting User Input on Phase 2 & 3 Questions
**Last Updated:** [Current Date]
**BA:** Haiku-4-5 (Senior Business Analyst, 15 years experience)
