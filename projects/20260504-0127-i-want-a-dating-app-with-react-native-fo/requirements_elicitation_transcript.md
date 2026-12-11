# Requirements Elicitation Conversation Transcript
## Dating App for Mentally Disabled People

**Project Initiated:** Structured Requirements Discovery Session

---

## PHASE 1: OPEN-ENDED EXPLORATION

### **Question 1 (Open-Ended): Problem Statement & Vision**

**BA:** Can you tell me about the problem you're trying to solve with this dating app? What gap or need have you identified for mentally disabled people in the dating space?

**User Response:**
> "We are trying to solve the problem for people who have serious mentally ill issues such as BPD, hypersexuality... essentially the people who are like chronically online and edate but an official platform for them, except we want them to meet in real life. The idea is inspired by the community I'm in which is people like this."

**BA Reflection & Understanding:**
So if I'm hearing you correctly, you're identifying a specific community of people with conditions like BPD and hypersexuality who are currently engaging in online dating and e-dating (emotional dating/online relationships), but there's no dedicated, safe platform that actually facilitates real-life meetings for them. You want to create an official platform that bridges that gap—moving them from purely online interactions to actual in-person connections. And this is inspired by your own community that you're part of. Is that accurate?

**Assumptions Flagged:**
- You're targeting adults with serious mental health conditions (BPD, hypersexuality, and similar)
- Current alternatives (mainstream dating apps) are not meeting this community's needs
- There's a trust/safety concern with mainstream platforms for this population
- The community is currently scattered across Discord, Reddit, or other online spaces

---

### **Question 2 (Open-Ended): User Base & Community**

**BA:** Before we go deeper into features, help me understand the community better. Who exactly are the people you want to serve?

**User Response:**
> "18-28, it's international range, but for now we can cap it to UK. Their primary needs when it comes to dating is their partner either being therapist, daddy, mommy, kitten, caretaker, mental support, pet, etc.. along those lines. Toxic relationship but that works. We need to emphasize scalability. Being judged or criticised for their looks is their main cause of feeling unsafe, or meeting creeps."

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

### **Question 3 (Clarifying): Safety, Safeguarding & Moderation**

**BA:** This is important—you're serving a vulnerable population with specific relationship needs. Help me understand your approach to safety and safeguarding.

**User Response:**
> "For now we can just assume they are. This won't be published yet so we can skip the age verification for now. For creeps detection—lying on age, the messages they send and the way they interact. The easiest way to catch them off is by making a report system that will just shadowban them. No, we want profiles. We can do photos optional but hidden until connection, that can be toggle on and off option. Nah, this system is to get people who are in the same boat to just meet someone like them to be with."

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

### **Question 4 (Clarifying): Core Features & Matching**

**BA:** Now that I understand the safety philosophy, let me dig into the core features. You mentioned role-based relationships.

**User Response:**
> "Selecting which roles wishing to play, only one profile and need to stick their role, no secondaries. Shared interest and complementary roles is good as well. It should be swiping. Swipe, if both swipe each other then you get to message each other. But give them the right to message each other first as well, even if not swiped mutually. It can be lust based, we can allow them love bomb each other."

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
   - **Primary flow:** Mutual swipe → unlock messaging
   - **Alternative flow:** Users can message each other even without mutual swipes (one-way message requests)
   - **Tone:** The app explicitly allows and encourages "lust-based" connections and "love bombing" (intense, fast emotional escalation)

**Assumptions Flagged:**
- One profile per user, role is permanent and non-negotiable
- Matching combines role compatibility + shared interests
- Asymmetric messaging is allowed (message without mutual swipe)
- The app is explicitly permissive of intense emotional dynamics and lust-based connections

---

### **Question 5 (Clarifying): Roles, Interests & Discovery**

**BA:** Let's clarify the role system and how users discover each other.

**User Response:**
> "Shared interest and hobbies mostly focused around video games, and type of stuff they're interested in. This can be added customizable so the user can type it in. We can have 16 personality question thing for personality questionnaire. Yeah, the recipient sees the message immediately, they can respond without swiping back to keep their algo safe. No restrictions. We should put in similar locations together so they can go on dates. Relationship preference we need to have like any other dating app. Mental health conditions they can disclose it or not, it's up to the user."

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

### **Question 6 (Clarifying): Technical & Functional Details**

**BA:** Now let me dig into some technical and functional specifics around personality assessment, location matching, and the swiping algorithm.

**User Response:**
> "Yeah Myers Briggs. By combination of all for swiping algo. For relationship all of them. Profile should have all you mentioned. Location matching should see city area, just like how any other dating app would do pretty much."

**BA Reflection & Understanding:**
Perfect, let me confirm:

1. **Personality Framework:**
   - Myers-Briggs Type Indicator (MBTI) - 16 personality types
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

Is that accurate?

**Assumptions Flagged:**
- MBTI is the personality framework (16 types)
- Swiping algorithm is multi-factor (role + interests + personality + location)
- All standard relationship preferences are supported
- Location is shown at city/area granularity, not exact coordinates
- Profile visibility is similar to mainstream dating apps

**Open Questions Emerging:**
- Should users be able to filter/search by specific criteria (role, location, interests), or just browse swiped profiles?
- What happens after a match? (immediate messaging, match notification, etc.)
- Should there be a "favorites" or "like" feature separate from swiping?
- How should the app handle blocked/reported users?
- What's the onboarding flow? (signup → profile creation → personality test → start swiping?)

---

### **Question 7 (Clarifying): User Flow & Features**

**BA:** Let me clarify the user flow and some additional features:

1. **Discovery & Browsing:**
   - Should users be able to search/filter by specific criteria (role, location, interests)?
   - Or just browse profiles one-by-one with the swiping interface?
   - Should there be a "discover" feed or "explore" section?

2. **Matching & Notifications:**
   - When two users match (mutual swipe), what happens?
     - Instant notification?
     - Match screen?
     - Automatic messaging unlock?
   - Should users see who liked them before they like back?

3. **Additional Features:**
   - Should there be a "favorites" or "like" feature separate from swipe?
   - Should users be able to "undo" a swipe?
   - Should there be a "super like" or "boost" feature?

4. **Onboarding Flow:**
   - What's the sequence?
     - Sign up → Create profile → Take personality test → Upload photos → Start swiping?
     - Or different order?

5. **Blocking & Reporting:**
   - How should blocking work? (Mutual block, one-way block?)
   - Should reported users be immediately shadowbanned or reviewed first?
   - Can blocked users still see your profile?

*Please share your vision on these user flows and features.*

---

## CONVERSATION LOG

