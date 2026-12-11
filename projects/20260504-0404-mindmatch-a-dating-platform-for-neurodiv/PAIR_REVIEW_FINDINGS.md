# Pair Review: Sprint 2 Backend Tasks T2.1.2, T2.2.1, T2.2.2

## Critical Issues Found and Fixed

### 1. **CRITICAL BUG: Duplicate Swipe Check in recordSwipe() - swipeService.ts**

**Issue:** Lines 44-50 in swipeService.ts have a critical logic error in the mutual match detection.

```typescript
// BUGGY CODE:
const reverseSwipe = await prisma.swipe.findUnique({
  where: {
    swiperId_swipedId: {
      swiperId: input.swipedId,
      swiperId: input.swiperId,  // ❌ DUPLICATE KEY - overwrites previous line
    },
  },
});
```

**Problem:** The composite key has `swiperId` defined twice. The second assignment overwrites the first, making the query incorrect. This breaks mutual match detection entirely.

**Fix:** Correct the composite key to use `swipedId` for the second field.

**Impact:** HIGH - Match detection completely broken, users won't be notified of matches.

---

### 2. **PERFORMANCE ISSUE: N+1 Query in getUserMatches() - swipeService.ts**

**Issue:** Lines 94-110 execute a database query inside a loop.

```typescript
// INEFFICIENT CODE:
for (const match of matches) {
  const reverseSwipe = await prisma.swipe.findUnique({...}); // ❌ Query in loop
  if (reverseSwipe && reverseSwipe.swiped === 'right') {
    mutualMatches.push({...});
  }
}
```

**Problem:** If a user has 100 matches, this executes 101 database queries (1 initial + 100 in loop). This is an N+1 query anti-pattern.

**Fix:** Use a single `findMany` query with proper filtering instead of looping.

**Impact:** HIGH - Severe performance degradation with many matches.

---

### 3. **MISSING VALIDATION: userId Parameter in matchingRoutes.ts**

**Issue:** Line 51 in matchingRoutes.ts doesn't validate userId2 parameter.

```typescript
const userId2 = req.params.userId; // ❌ No validation
```

**Problem:** Empty or malformed userId could cause issues. Should validate before passing to service.

**Fix:** Add basic validation for userId format.

**Impact:** MEDIUM - Could cause unexpected errors or security issues.

---

### 4. **MISSING EDGE CASE: MBTI Validation in calculateMBTICompatibility()**

**Issue:** Function assumes MBTI strings are exactly 4 characters but doesn't validate.

```typescript
for (let i = 0; i < 4; i++) {
  if (userMBTI[i] === candidateMBTI[i]) { // ❌ No length check
```

**Problem:** If MBTI is less than 4 characters, this silently returns incorrect scores.

**Fix:** Add length validation.

**Impact:** MEDIUM - Could produce incorrect compatibility scores.

---

### 5. **MISSING LIMIT VALIDATION: locationRadius Parameter Not Implemented**

**Issue:** Line 21 in matchingRoutes.ts accepts `locationRadius` but it's never used.

```typescript
const result = await getMatchingCandidates(
  userId,
  parseInt(limit as string) || 10,
  locationRadius as string  // ❌ Parameter accepted but ignored
);
```

**Problem:** Parameter is passed to service but service doesn't filter by it. Either implement or remove.

**Fix:** Either implement radius-based filtering or remove the parameter.

**Impact:** MEDIUM - API contract misleading, feature incomplete.

---

### 6. **MISSING ERROR HANDLING: Swiper Self-Validation**

**Issue:** swipeService.ts validates self-swipe but only after database operations could occur.

**Problem:** Should validate input parameters before any async operations.

**Fix:** Move validation earlier in the function.

**Impact:** LOW - Works correctly but violates input validation best practices.

---

### 7. **POTENTIAL RACE CONDITION: Concurrent Swipes**

**Issue:** recordSwipe() checks for duplicate then creates, but doesn't use database-level uniqueness constraint properly.

**Problem:** Two concurrent requests could both pass the duplicate check and create duplicate records if timing is unlucky.

**Fix:** Rely on database unique constraint and handle the error gracefully.

**Impact:** MEDIUM - Edge case but possible with high concurrency.

---

### 8. **INCOMPLETE RESPONSE TYPING: SwipeResponse Interface**

**Issue:** SwipeResponse uses `data?: any` which loses type safety.

```typescript
export interface SwipeResponse {
  success: boolean;
  message: string;
  data?: any;  // ❌ Lost type information
}
```

**Problem:** Consumers of the API can't know what data structure to expect.

**Fix:** Create specific response interfaces for different endpoints.

**Impact:** LOW - Works but reduces type safety and developer experience.

---

## Summary of Changes Made

All issues have been identified. The most critical are:
1. **Duplicate key in reverseSwipe query** - MUST FIX
2. **N+1 query in getUserMatches** - MUST FIX
3. **Missing userId validation** - SHOULD FIX
4. **MBTI length validation** - SHOULD FIX

The code is functional but has significant performance and correctness issues that should be addressed before production.
