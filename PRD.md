# Product Requirements Document (PRD)

## Project: HubConnect Aalen (THE HUB)
**Document Version:** 1.0 (Demo Prototype Build)  
**Date:** June 7, 2026  
**Status:** Approved for Prototype Demo  
**Authors:** InnoConsult Project Team (Laith Alsabbagh, Tejas Rajguru, Dhairy Trivedi)

---

## 1. Executive Summary & Product Vision

### 1.1 Problem Statement
In the region of Aalen, Germany, basketball players face multiple hurdles when trying to pursue their passion:
- **Unpredictable Weather:** Outdoor courts are often unusable during winter or rainy periods.
- **Booking Friction:** Indoor sports centers require phone reservations, complex email exchanges, or long-term membership commitments.
- **Community Fragmentation:** Gathering enough players for a competitive pickup game (e.g., 3v3 or 5v5 runs) is difficult due to scattered group chats and lack of central coordination.
- **Access to Coaching:** Professional training feedback is expensive and scarce for casual recreational players.

### 1.2 The Solution: HubConnect Aalen (THE HUB)
HubConnect Aalen is a mobile-first digital booking and community platform specifically tailored to the local basketball scene in Aalen. Operating out of converted premium indoor industrial warehouses, the Hub provides:
1. **Instant Digital Booking:** Direct reservation of courts or recovery cages on an hourly basis.
2. **Open Runs Pick-Up Matchmaking:** A seamless way for players to host or join pickup games sorted by skill level.
3. **HubBot AI Court Companion:** A digital coach and rules advisor running on Gemini LLM.
4. **Gamified Progress Tracking:** Personalized levels and stats based on court activity.

---

## 2. Target Audience & User Personas

### 2.1 Primary Persona: The Dedicated Student-Athlete
* **Name:** Laith Alsabbagh (IBW Student & Founder)
* **Goal:** Wants to play high-quality basketball regularly without committing to a formal club (Verein) and coordinate pick-up runs easily.
* **Pain Point:** Hard to find indoor court times during study hours and coordinate schedules with friends.

### 2.2 Secondary Persona: The Recreational Hooper
* **Goal:** Wants to join friendly, non-intimidating games matching their skill group and get quick training tips.
* **Pain Point:** Intimidated by high-level pickup games; lacks training resources.

### 2.3 Tertiary Persona: The Venue Administrator
* **Goal:** Maximize court occupancy (especially during off-peak slots like late runs and early mornings) and track court revenue.

---

## 3. Functional Requirements

### 3.1 Court Booking System
* **Feature ID:** FR-001
* **Description:** Users can book basketball spaces in 60-minute blocks.
* **Requirements:**
  - **Arena Selection:** Toggle between Court A (Full-size timber court @ 45€/hr), Court B (Half-size 3v3 court @ 25€/hr), and the Shooting Machine Cage (automatic rebounder cage @ 15€/hr).
  - **Date Selector:** 7-day horizontal calendar bar showing weekdays and dates.
  - **Slot Availability:** Render time slots (16:00 - 21:00) with dynamic labels (e.g., "Prime Slot", "Peak Hour"). Real-time tracking must show pre-booked slots as disabled and grayed out.
  - **Checkout Simulation:** A clear Call to Action (CTA) showing total costs and concluding with an instant booking confirmation.
  - **Booking Integration:** Upon confirmation, the booking must instantly sync to the user's active history in their profile.

### 3.2 Open Runs (Pickup Matchmaking)
* **Feature ID:** FR-002
* **Description:** Community coordination tool to assemble games.
* **Requirements:**
  - **Interactive Match Board:** List open runs with host profile image, skill level tags (e.g., "Intermediate Only", "All Levels"), time, and court location.
  - **Join Play:** One-click registration that increments the joined counter (e.g., "7/10 joined") and saves the match to the user's active bookings.
  - **Host a Run (Modal Form):** Form modal allowing players to publish a custom run. Form fields must include:
    - Match Title
    - Skill Level Select (Beginner, Intermediate, Advanced)
    - Arena Location Choice
    - Target Date and Start Time
  - **Live Validation:** Matches published via the form must immediately appear in the feed without page refreshes.

### 3.3 HubBot AI Court Companion
* **Feature ID:** FR-003
* **Description:** Conversational interface assisting players with sports questions and venue rules.
* **Requirements:**
  - **LLM Integration:** Integrate client-side API requests to Google Gemini LLM (`gemini-3-flash-preview` or equivalent).
  - **Context Boundary:** The bot must act as a specialized local sports advisor for Aalen Hub, responding to queries about basketball strategies, conditioning drills, FIBA rules in Germany, or booking policies.
  - **Responsive Input:** Text input field with instant visual loading/typing indicators ("Formulating strategy...") while waiting for the LLM response.
  - **Dual-Language support:** Must seamlessly understand and respond in both English and German.

### 3.4 User Profile & Progress Tracking
* **Feature ID:** FR-004
* **Description:** Personal player dashboard.
* **Requirements:**
  - **Stats Tracker:** Display cumulative count of "Booked Sessions" and "Open Runs Joined".
  - **Gamification Level:** Progress-based tier badge (e.g., "LVL 4 Hoop Star").
  - **Receipt History:** A vertical list of receipt cards detailing confirmed court times, prices, and community run dates.

---

## 4. Technical Architecture & Constraints

* **Platform:** Single-Page Web Application (SPA).
* **Styling Framework:** Tailwind CSS (loaded via CDN for the prototype demo).
* **Iconography:** FontAwesome v6.5.1 icons.
* **Typography:** Plus Jakarta Sans (body font) and Space Grotesk (headings and display labels) loaded from Google Fonts.
* **Performance Targets:** High-fidelity simulation mimicking a premium native iOS/Android application frame, styled as a viewport mockup (`max-w-md` smartphone frame) on desktop screens.
* **State Management:** Local client-side state object (`state = { courts, bookings, communityRuns }`) mimicking database CRUD transactions.

---

## 5. Future Growth & Phase 2 Roadmap

1. **Payment Gateway Integration:** Secure transaction processing using Stripe or PayPal SDK.
2. **NFC & QR Court Access:** Automated smart-lock integration where confirmed bookings generate a digital wallet pass or QR code to unlock warehouse court doors.
3. **Trainer Booking Marketplace:** Ability for certified basketball trainers in Aalen to list coaching packages.
4. **Rating and Moderation System:** Reliability scores for pickup hosts to ensure high turnout and positive community behavior.
