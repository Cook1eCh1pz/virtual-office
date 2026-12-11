# ACTIONABLE FEATURE SUGGESTIONS FOR MINDMATCH

---

## TABLE-STAKES FEATURES
*(Must-have parity with competitors)*

### 1. Dual-Mode Profile (Dating + Friendship)
**What it is:** Users toggle between seeking romantic matches and platonic connections on the same profile.
**Why it matters:** Hiki proves this is expected for ND communities; many neurodivergent users struggle with social isolation and may want friendship-first pathways. Removes friction of managing separate accounts.
**Implementation:** Simple toggle in profile settings; separate match queues per mode; messaging works across both modes.
**Inspired by:** Hiki

### 2. Neurodivergence & Mental Health Filters
**What it is:** Explicit checkboxes for ADHD, autism, BPD, depression, anxiety, bipolar disorder, etc. Users can filter matches by diagnosis/condition.
**Why it matters:** 85% of ND users abandon mainstream apps because they can't filter for shared experience. This is table-stakes for credibility in this market.
**Implementation:** Multi-select dropdown in profile setup; searchable filter on discovery page; optional privacy toggle (show/hide from public profile but use for matching).
**Inspired by:** Hiki, Atypikoo

### 3. Real-Time Messaging with Read Receipts & Typing Indicators
**What it is:** WebSocket-based chat with online status, read receipts, and live typing indicators.
**Why it matters:** Atypikoo users complain about messaging lag; Feeld users expect this as standard. Poor messaging = users bounce to WhatsApp/Discord (loses platform stickiness).
**Implementation:** Leverage your Node.js/WebSocket architecture; include message history, block/report buttons, auto-delete option after 30 days.
**Inspired by:** Feeld

### 4. Transparent, Clear Pricing Model
**What it is:** Upfront pricing with NO hidden micro-transactions. One clear tier or freemium model with explicit feature gates.
**Why it matters:** Hiki's hidden costs are the #1 complaint. Users in this demographic are often financially vulnerable; trust is critical.
**Implementation:** Display all costs at signup; no surprise charges; consider free core (matching + messaging) with optional premium (advanced filters, priority support).
**Inspired by:** Atypikoo (as a counter to Hiki's failures)

### 5. Profile Verification & Safety Features
**What it is:** Photo verification, ID verification option, report/block functionality, community guidelines enforcement.
**Why it matters:** Vulnerable populations (mental illness, neurodivergence) are targets for scams and predatory behavior. Feeld's moderation strength is a differentiator; you need parity.
**Implementation:** Selfie verification on signup; optional government ID verification for trust badges; 24/7 moderation queue; one-click report with category (catfish, harassment, unsafe behavior).
**Inspired by:** Feeld

---

## DIFFERENTIATORS
*(Features that set MindMatch apart)*

### 6. Role-Based Relationship Dynamics Framework
**What it is:** Structured "role" selection system beyond traditional binary (dominant/submissive, caregiver/care-receiver, mentor/mentee, etc.) with explicit boundary-setting per role.
**Why it matters:** No competitor offers this. Users with BPD, hypersexuality, and other conditions often seek specific dynamics (e.g., structured caregiver relationships). This directly addresses your target market's unmet need.
**Implementation:** 
- Multi-select role picker during profile creation (e.g., "I'm exploring: caregiver role, dominant role, mentee")
- Companion "boundaries" section per role (e.g., "As caregiver, I need: clear communication about emotional capacity, weekly check-ins")
- Match algorithm weights role compatibility heavily
- Example: User A selects "caregiver role" + BPD diagnosis; User B selects "care-receiver role" + BPD diagnosis → algorithm flags this as potentially unstable, suggests educational content instead
**Inspired by:** Feeld's preference system, but mental-health-aware

### 7. Diagnosis-Specific Matching Algorithm
**What it is:** Matching logic that considers compatibility between specific mental health conditions, not just personality.
**Why it matters:** BPD + BPD couples often struggle (shared emotional dysregulation). Hypersexuality + avoidant-attachment can be mismatched. This is the ONLY app addressing this gap.
**Implementation:**
- Collect structured data: primary diagnosis, secondary conditions, medication status (optional), therapy engagement level
- Build compatibility matrix (e.g., BPD + secure attachment = higher compatibility; BPD + BPD = flag for educational content; hypersexuality + low libido = mismatch)
- Show "compatibility score" with breakdown (e.g., "68% match: shared ADHD, but different attachment styles")
- Include educational tooltips (e.g., "Both BPD? Consider this resource on relational patterns")
**Inspired by:** Atypikoo's structured matching, but diagnosis-forward

### 8. Guided Offline Meetup Coordination
**What it is:** Built-in event creation, RSVP, and location-based group discovery with mental-health-aware safety features.
**Why it matters:** Your entire value prop is bridging online→offline. No competitor has this. Users want structured, moderated in-person experiences.
**Implementation:**
- Users can create "meetups" (e.g., "Coffee date in Manchester, March 15, 2-4pm, max 4 people, BPD/ADHD friendly")
- Meetup creator sets safety rules (e.g., "public location only," "no alcohol," "first-time meeters must video-call first")
- RSVP system with attendance confirmation
- Post-meetup feedback (rate experience, flag safety concerns)
- Moderation: all meetups reviewed before posting; flagged if creator has safety reports
- Geo-clustering: "3 meetups happening this week in your area"
**Inspired by:** Gap analysis (Feeld has events but not mental-health-moderated; Hiki/Atypikoo have none)

### 9. Mental Health Crisis Resources Integration
**What it is:** In-app access to crisis hotlines, therapist directories, and peer support resources contextualized to user's conditions.
**Why it matters:** Users with BPD, severe depression, etc. may be in crisis. Duty of care + user retention. No competitor addresses this.
**Implementation:**
- Floating "Help" button in app (always accessible)
- Contextual resources: user selects their primary condition → shown relevant crisis lines (e.g., DBT skills for BPD, bipolar support groups)
- Partner with NAMI, Crisis Text Line, local UK mental health orgs
- Log access (don't force it) for user safety awareness
**Inspired by:** Gap analysis (no competitor does this)

### 10. Hypersexuality-Aware Matching & Boundaries
**What it is:** Explicit checkbox for hypersexuality/compulsive sexuality; boundary-setting around sexual communication frequency, content type, and expectations.
**Why it matters:** Your target market explicitly mentions hypersexuality. This is taboo on mainstream apps but essential here. Prevents mismatches (hypersexual user overwhelms asexual user).
**Implementation:**
- Profile question: "Do you identify with hypersexuality or compulsive sexuality?" (optional disclosure)
- If yes: present boundary-setting modal (e.g., "I prefer sexual communication: daily / weekly / only when meeting in person")
- Match algorithm flags mismatches (hypersexual + asexual = low compatibility, suggest as friends instead)
- Messaging filter: users can opt-in to "sexual content warnings" (e.g., blurred explicit messages until confirmed)
**Inspired by:** Gap analysis (no competitor addresses this; Feeld is kink-positive but not condition-aware)

---

## DELIGHTERS
*(Unexpected features that create loyalty)*

### 11. Peer Support Circles (Condition-Specific Moderated Groups)
**What it is:** In-app groups for specific diagnoses (e.g., "BPD Support Circle," "ADHD Dating Tips") moderated by trained peer facilitators and licensed therapists.
**Why it matters:** Creates community beyond matching. Users stay in app for support, not just dating. Builds brand loyalty and positions MindMatch as a holistic platform.
**Implementation:**
- Moderated discussion boards per condition
- Weekly prompts (e.g., "How do you manage emotional dysregulation on dates?")
- Monthly live Q&As with therapists (video or audio)
- Peer moderators (trained users) earn badges/recognition
- Strict moderation: no toxic positivity, no medical advice, supportive tone enforced
**Inspired by:** Reddit/Discord communities that users currently use; brings that value in-app

### 12. "Compatibility Prep" Guided Conversations
**What it is:** AI-suggested conversation starters and discussion guides tailored to shared conditions and role dynamics.
**Why it matters:** Neurodivergent users often struggle with conversation initiation and small talk. This removes friction and increases match conversion.
**Implementation:**
- After match, show optional "conversation starter pack" (e.g., "You both have ADHD. Try: 'What's one thing you hyperfocus on?' or 'How do you manage time blindness?'")
- Deeper: guided conversation flow for role-based dynamics (e.g., if both selected caregiver role, suggest: "Let's talk about what support looks like to you")
- No forced use; just suggestions
- Track which starters lead to longest conversations (A/B test)
**Inspired by:** Atypikoo's educational approach; Feeld's vibe-matching philosophy

### 13. Medication & Therapy Status Transparency (Optional)
**What it is:** Optional fields: "Currently on medication (yes/no/prefer not to say)," "In therapy (yes/no)," "Therapy type" (DBT, CBT, psychodynamic, etc.).
**Why it matters:** Users with serious mental illness often want partners who are actively managing their health. This signals stability and commitment to recovery.
**Implementation:**
- Non-judgmental framing: "Share your treatment approach (optional, for compatibility)"
- Privacy-first: toggle visibility per field
- Filter option: "Show me people actively in therapy"
- No shaming language (e.g., not taking meds is not a dealbreaker, just a data point)
**Inspired by:** Gap analysis (no competitor tracks this; highly relevant for your demographic)

### 14. "Relationship Readiness" Self-Assessment Tool
**What it is:** Pre-match quiz assessing user's current emotional capacity, attachment style, and relationship goals. Results inform match recommendations and set expectations.
**Why it matters:** Prevents users in crisis from making poor matches. Shows you understand mental health complexity. Reduces regretful matches.
**Implementation:**
- Optional 10-question quiz on signup or before first match
- Questions: "How stable is your mental health right now? (1-10)," "What's your primary attachment style?," "Are you seeking serious relationship or casual dating?"
- Results: color-coded readiness score (green/yellow/red)
- Red = suggested resources before matching; yellow = matched with similar readiness level; green = all matches available
- Can retake quarterly
**Inspired by:** Atypikoo's structured approach; gap analysis (no competitor assesses readiness)

### 15. Anonymous Feedback Loop Post-Meetup
**What it is:** After offline meetup, both users rate experience anonymously and can flag safety concerns. Data informs safety score and moderation.
**Why it matters:** Builds trust in offline experience. Creates accountability for in-person behavior. Unique to your platform.
**Implementation:**
- Post-meetup survey (3 days later): "How did it go? (Great / OK / Not for me)," "Would you meet again?," "Any safety concerns?"
- Safety flag option: report harassment, misrepresentation, boundary violations
- Flagged users reviewed; repeated flags → account suspension
- Aggregate data: users with high "great meetup" ratings get priority in recommendations
**Inspired by:** Gap analysis (Feeld has events but no post-event accountability)

---

## GAPS (Things No Competitor Does Well)

### 16. Neurodivergent-Optimized UX (Sensory Accessibility)
**What it is:** Dark mode as default, reduced animations, high-contrast text, large font options, alt text for all images, no auto-play videos, minimal notification spam.
**Why it matters:** Many ND users (especially autism, ADHD) have sensory sensitivities. Mainstream apps and even Hiki/Atypikoo don't prioritize this. Accessibility = market advantage.
**Implementation:**
- Dark mode toggle on login
- Settings: "Reduce animations" (disables swipe transitions, fades)
- Settings: "Accessibility mode" (larger text, higher contrast, no videos, text-only profiles option)
- All images require alt text (enforced during profile upload)
- No autoplay; all media requires explicit click
- Notification settings: disable all non-essential notifications by default
**Inspired by:** Gap analysis (no competitor prioritizes ND sensory needs)

### 17. Structured Onboarding for Mental Health Disclosure
**What it is:** Step-by-step, non-judgmental guide helping users decide what to disclose, when, and how.
**Why it matters:** Users with stigmatized conditions (BPD, hypersexuality) fear rejection. Good onboarding reduces anxiety and increases honest profiles.
**Implementation:**
- Onboarding flow: "Sharing your story"
- Step 1: "What would you like potential matches to know about you?" (optional, not mandatory)
- Step 2: "When do you want to share this? (in profile / after matching / on first message / in person)"
- Step 3: "Here's how others with [condition] describe themselves" (examples of honest, non-stigmatizing language)
- Step 4: "Preview your profile as others see it"
- Tone: "Your truth matters. Share what feels safe."
**Inspired by:** Gap analysis (Hiki/Atypikoo assume disclosure; Feeld doesn't address mental health specifically)

### 18. Geographic Expansion Roadmap (UK-First, Then Scalable)
**What it is:** Built-in support for multiple countries, time zones, and local resources (crisis lines, therapist directories, meetup cultures).
**Why it matters:** Atypikoo and Hiki are geographically limited. Your architecture should scale internationally from day one, but launch UK-first to build credibility.
**Implementation:**
- Backend: store user location as (country, region, city); support multiple languages from v1
- Frontend: geo-specific crisis resources (e.g., if UK user: show Samaritans; if US user: show 988 Suicide & Crisis Lifeline)
- Meetup features: respect local cultures (e.g., UK pub meetups vs. US coffee shop norms)
- Phase 1: UK only
- Phase 2: Ireland, Nordic countries (similar healthcare systems, English-speaking)
- Phase 3: US, Canada
- Phase 4: EU (requires GDPR compliance, multi-language support)
**Inspired by:** Your stated UK-first launch strategy + Atypikoo's multi-language approach

### 19. Therapist/Counselor Directory Integration
**What it is:** Curated list of therapists specializing in relationship dynamics, neurodivergence, and mental illness. Users can find providers and link to profiles (optional).
**Why it matters:** Couples therapy is often needed for successful non-traditional relationships. No competitor offers this. Positions you as holistic mental health partner.
**Implementation:**
- Partner with therapist networks (e.g., Psychology Today, BetterHelp, local UK counseling associations)
- Directory: searchable by specialty (e.g., "BPD couples therapy," "ADHD-aware counseling," "alternative relationship dynamics")
- Optional link: therapists can add their profile to MindMatch (verified), appear in directory
- Users can note "I'm working with a therapist" (builds trust signal)
- Referral partnership: MindMatch gets small % of therapy bookings (ethical monetization)
**Inspired by:** Gap analysis (no dating app does this; huge opportunity)

### 20. Relapse/Crisis Prevention Tools
**What it is:** Users can set "safety plans" (contacts to reach out to, coping strategies) accessible in-app during crisis moments.
**Why it matters:** Users with serious mental illness may spiral during dating stress. Providing in-app resources reduces harm and positions you as a responsible platform.
**Implementation:**
- Optional "Safety Plan" section (inspired by DBT/crisis planning)
- Fields: "When I'm struggling, I will: [contact therapist, call crisis line, text trusted friend]"
- Trigger log: "Dating-related triggers for me" (e.g., rejection, abandonment fears)
- One-click access during crisis: "I'm struggling right now" button → shows safety plan + crisis resources
- No data collection on triggers (privacy-first)
**Inspired by:** Gap analysis (no competitor addresses crisis prevention; essential for your demographic)

---

## SUMMARY TABLE

| Category | Feature | Why It Matters | Competitor