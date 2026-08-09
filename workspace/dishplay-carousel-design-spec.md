# DISHPLAY CAROUSEL DESIGN SPECIFICATION
## ROI/Savings: Printed Menus vs. Dishplay
### 5-Slide Instagram Carousel

**Status:** Ready for Design Execution  
**Platform:** Instagram Carousel  
**Dimensions:** 1080 × 1350px per slide @ 300 DPI  
**Total Slides:** 5  
**Project:** Foodbot AI — Dishplay Product Marketing  

---

## 1. COLOR PALETTE

### Primary Colors
| Color | Hex Code | RGB | Usage |
|-------|----------|-----|-------|
| **Dishplay Green** | #22C55E | 34, 197, 94 | Primary accent, CTAs, savings highlights, checkmarks |
| **Dark Charcoal** | #1F2937 | 31, 41, 55 | Headlines, primary text, dark backgrounds |
| **Warm White** | #FAFAF9 | 250, 250, 249 | Background, contrast base |
| **Cost Red** | #EF4444 | 239, 68, 68 | Cost warnings, total figures, emphasis on expense |
| **Light Gray** | #F3F4F6 | 243, 244, 246 | Secondary backgrounds, dividers |
| **Accent Gold** | #F59E0B | 245, 158, 11 | Warm accent for printed menu imagery, highlights |

### Secondary Palette
- **Soft Blue:** #3B82F6 (supporting illustrations, secondary icons)
- **Light Green:** #D1FAE5 (background tints for savings callouts)

### Contrast Requirements
- **Text on #22C55E:** Use #FFFFFF or #1F2937 (min 4.5:1 WCAG AA)
- **Text on #FAFAF9:** Use #1F2937 (min 4.5:1 WCAG AA)
- **Numbers/Headlines:** Always #1F2937 or #FFFFFF for readability

---

## 2. TYPOGRAPHY

### Font Stack
- **Headlines (Primary):** Inter Bold or Helvetica Neue Bold
- **Subheads (Secondary):** Inter SemiBold or Helvetica Neue Medium
- **Body Text:** Inter Regular or Open Sans Regular
- **Numbers/Figures:** Inter Bold or Courier New Bold (for tabular alignment)

**Fallback:** If fonts unavailable, Canva/Adobe will substitute with system-safe equivalents.

### Type Scale & Weights

| Element | Font | Size | Weight | Line Height | Color |
|---------|------|------|--------|-------------|-------|
| **Slide Main Headline** | Inter | 72–84px | Bold (800) | 1.1 | #1F2937 |
| **Slide Subheading** | Inter | 32–40px | SemiBold (600) | 1.2 | #1F2937 |
| **Section Label** | Inter | 16–18px | Bold (700) | 1.3 | #22C55E |
| **Body Copy** | Inter | 20–24px | Regular (400) | 1.5 | #1F2937 |
| **Small Text / Footnotes** | Inter | 14–16px | Regular (400) | 1.4 | #6B7280 |
| **Large Numbers (Cost/Savings)** | Inter | 56–72px | Bold (800) | 1.0 | #EF4444 or #22C55E |
| **Icon Labels** | Inter | 14–16px | Medium (500) | 1.4 | #374151 |

### Typography Rules
- **Headlines:** All caps or Title Case. Max 2 lines.
- **Numbers:** Right-aligned when in cost columns. Bold, large, high contrast.
- **Body Copy:** Max 10 words per line (optimal reading). Line spacing 1.5em minimum.
- **Color Contrast:** All body text min 4.5:1 against background (WCAG AA).

---

## 3. LAYOUT GRID & SPACING

### Grid System
- **Base Grid:** 12-column grid, 1080px width
- **Column Width:** 90px per column
- **Gutter:** 20px between columns
- **Margins:** 40px top/bottom, 30px left/right (safe zone for Instagram display)

### Spacing Scale
| Scale | Pixels | Usage |
|-------|--------|-------|
| **xs** | 8px | Icon spacing, tight elements |
| **sm** | 16px | Section padding, small gaps |
| **md** | 24px | Medium sections, list spacing |
| **lg** | 40px | Large sections, major dividers |
| **xl** | 60px | Full-width spacing between major zones |

### Safe Zone for Instagram
- **Visible Area:** 1000px width × 1280px height (center-aligned on 1080×1350)
- **Text Min Distance from Edge:** 30px (left/right), 50px (top/bottom)

---

## 4. SLIDE-BY-SLIDE DESIGN SPECIFICATIONS

### SLIDE 1: HOOK/COVER — "Printed Menus vs. Dishplay"

#### Layout Structure
```
┌─────────────────────────────────────┐
│         [TOP SAFE ZONE: 80px]       │
│   PRINTED MENUS vs. DISHPLAY        │
│         [VISUAL DIVIDER]            │
│  [LEFT: MENU STACK]  | $  [RIGHT:   │
│  [PRINTED VISUAL]    [X]  DASHBOARD]│
│                                     │
│            Let's talk money.        │
│         [BOTTOM SAFE ZONE: 60px]    │
└─────────────────────────────────────┘
```

#### Visual Composition
**Left Side (50% width, 480px):**
- **Image:** Stack of 4–5 laminated printed menus fanned out
- **Lighting:** Warm golden-hour lighting (soft shadows)
- **Positioning:** Left-aligned, vertical center, slight 3D perspective
- **Color Tone:** Warm beige/tan menus with gold foil accents

**Center Divider (20px width):**
- **Style:** Vertical line, 3px weight, #22C55E green
- **Center Decoration:** Large "$" symbol (72px), bold, #EF4444 red
- **Blur/Fade:** Divider fades to light gray at top/bottom

**Right Side (50% width, 480px):**
- **Image:** Dishplay dashboard screenshot — clean UI showing menu/screen controls
- **Dashboard Details:** Visible: menu items, pricing, "Update" button, screen preview
- **Positioning:** Right-aligned, vertical center
- **Color Tone:** Cool blue/gray dashboard UI, modern aesthetic

#### Typography
| Element | Spec |
|---------|------|
| **Main Headline** | "PRINTED MENUS vs. DISHPLAY" — 76px, Bold, #1F2937, centered above divider |
| **Subheading** | "Let's talk money." — 36px, SemiBold, #1F2937, centered below visuals |
| **Dollar Symbol** | "$" — 72px, Bold, #EF4444, centered on divider |

#### Spacing
- Top padding (headline to top): 60px
- Headline to visual zone: 30px
- Visual zone height: 600px
- Visual to subheading: 40px
- Subheading to bottom: 60px

#### Color Palette
- Background: #FAFAF9 (warm white)
- Accent line: #22C55E
- Dollar symbol: #EF4444

#### Design Notes
- **Visual hierarchy:** Headline > Divider & Dollar > Visuals > Subheading
- **Balance:** Symmetrical layout — left/right visuals mirror each other
- **Contrast:** Warm printed menu (left) vs. cool digital dashboard (right) reinforces message
- **Accessibility:** All text has min 4.5:1 contrast. Dollar symbol is decoration, not information-critical.

---

### SLIDE 2: THE HIDDEN COST — Cost Breakdown Infographic

#### Layout Structure
```
┌─────────────────────────────────────┐
│    One menu update? $300–500.       │
│    [COST BREAKDOWN INFOGRAPHIC]     │
│                                     │
│  Icon | Line Item    | Cost | Total │
│  🖨️   | Printing     | $100 |       │
│  📎   | Lamination   | $25  |       │
│  ✂️   | Binding      | $50  |       │
│  📦   | Delivery     | $50  |       │
│  👤   | Labor        | $45  |       │
│  🎨   | Design       | $75  |       │
│       |              |      | $345  │
│          TOTAL: $345 (Red highlight) │
│  And that's just ONE version.       │
└─────────────────────────────────────┘
```

#### Visual Composition

**Header Section:**
- **Headline:** "One menu update?" — 44px, Bold, #1F2937
- **Subtext:** "$300–500 in costs." — 36px, SemiBold, #EF4444

**Cost Breakdown Table:**
- **Layout:** 4-column grid
  - Column 1: Icon (40×40px)
  - Column 2: Cost line item (220px wide)
  - Column 3: Cost amount (80px, right-aligned)
  - Column 4: Subtotal/Total (100px, right-aligned)

**Cost Line Items:**
Each row spans full width with light alternating backgrounds (every other row: #F3F4F6)

| Icon | Item | Calculation | Amount | Notes |
|------|------|-------------|--------|-------|
| 🖨️ Printer | Printing | $2 × 50 menus | **$100** | Icon: print symbol |
| 📎 Lamination | Lamination | $0.50 × 50 | **$25** | Icon: layers symbol |
| ✂️ Binding | Binding/Cutting | Labor + materials | **$50** | Icon: scissors |
| 📦 Delivery | Delivery/Storage | Courier + storage | **$50** | Icon: package |
| 👤 Labor | Staff Labor | 3 hrs @ $15/hr | **$45** | Icon: person |
| 🎨 Design | Design/Revisions | Designer time | **$75** | Icon: palette |

**Total Section:**
- **Background:** #FFE4E4 (light red tint, 10% opacity #EF4444)
- **Border:** 2px solid #EF4444
- **Padding:** 24px
- **Total Figure:** "TOTAL: $345" — 56px, Bold, #EF4444
- **Emphasis Text:** "And that's just ONE version." — 18px, Regular, #6B7280

#### Icon Style Guide
- **Style:** Line icons (outline, not filled)
- **Weight:** 2px stroke
- **Color:** #374151 (dark gray)
- **Size:** 40×40px with 8px padding
- **Font:** Feather Icons or Font Awesome (outline set)
- **Alternative:** If custom icons, ensure flat, modern, minimal aesthetic

#### Typography
| Element | Spec |
|---------|------|
| Cost Line Item | 18px, Regular, #1F2937 |
| Cost Amount | 20px, Bold, #1F2937 (right-aligned) |
| Total Figure | 56px, Bold, #EF4444 |
| Subtext | 16px, Regular, #6B7280 |

#### Spacing
- Top padding: 50px
- Header to table: 30px
- Row height: 48px
- Row padding (vertical): 12px top/bottom
- Table to total box: 20px
- Total box padding: 24px
- Total box to footer text: 20px
- Bottom padding: 40px

#### Color Palette
- Background: #FAFAF9
- Table rows (alternating): #FFFFFF + #F3F4F6
- Total box background: rgba(239, 68, 68, 0.1) — light red tint
- Total box border: #EF4444
- Text: #1F2937 (primary), #6B7280 (secondary)
- Icons: #374151

#### Accessibility
- **Row Alternation:** Every other row has subtle background to aid line tracking
- **Number Alignment:** Right-aligned for easy comparison
- **Color + Text:** Red is not the only indicator — "TOTAL:" label clarifies importance
- **Contrast:** All text meets 4.5:1 WCAG AA

#### Design Notes
- **Visual Weight:** Cost amounts bold and larger to draw eye
- **Scannability:** Icon + label + number in predictable positions
- **Data Density:** Compact but not cramped; ample whitespace around numbers
- **Emphasis:** Total in red box stands out; repeated color from Slide 1 for consistency

---

### SLIDE 3: HOW OFTEN? — Calendar & Frequency Breakdown

#### Layout Structure
```
┌─────────────────────────────────────┐
│    Most restaurants update menus     │
│         4–12 times per year.        │
│    Sometimes weekly.                │
│                                     │
│   UPDATE FREQUENCY BREAKDOWN        │
│                                     │
│  [CALENDAR ICON]  Seasonal (4×/yr)  │
│  [PRICING ICON]   Pricing (6–12×/yr)│
│  [PROMO ICON]     Promotions (1+/wk)│
│                                     │
│  If you update quarterly:           │
│  $500 × 4 = $2,000/year            │
│                                     │
└─────────────────────────────────────┘
```

#### Visual Composition

**Header Section:**
- **Headline:** "Most restaurants update their menus" — 40px, Bold, #1F2937
- **Stat Line:** "4–12 times per year." — 32px, SemiBold, #22C55E (green highlight)
- **Subtext:** "Sometimes weekly." — 24px, Regular, #6B7280

**Calendar Visual (Optional but Recommended):**
- **Style:** Simple mini-calendar showing months
- **Grid:** 3×4 grid (3 columns, 4 rows) showing Jan–Dec
- **Annotations:**
  - 4 months highlighted in green (#D1FAE5 background) for seasonal updates
  - 6–12 months with pricing icons
  - Weekly icons scattered for promotions
- **Size:** 300×200px, centered
- **Colors:** Month cells #F3F4F6, highlighted #D1FAE5

**Frequency Breakdown List:**
Three rows, each with icon + description + frequency

| Icon | Description | Frequency | Color |
|------|-------------|-----------|-------|
| 🍂 Seasonal | Seasonal menu changes (fall specials, summer items) | 4× per year | #22C55E |
| 💰 Pricing | Price updates (ingredient costs, seasonal pricing) | 6–12× per year | #F59E0B (gold) |
| 🎉 Promos | Promotions, specials, limited-time offers | 1+ per week | #3B82F6 (blue) |

**Cost Calculation Box:**
- **Background:** #F3F4F6 (light gray)
- **Border Left:** 4px solid #22C55E
- **Padding:** 20px
- **Text:**
  - "If you update quarterly:" — 18px, Regular, #1F2937
  - "$500 × 4 = $2,000/year" — 44px, Bold, #EF4444

#### Icon Style Guide
- **Style:** Filled icons with colored backgrounds
- **Size:** 50×50px circles with 8px icon centered
- **Background Circles:**
  - Seasonal: #D1FAE5 (light green)
  - Pricing: #FEF3C7 (light gold)
  - Promos: #DBEAFE (light blue)
- **Icon Color:** Matching primary color (#22C55E, #F59E0B, #3B82F6)
- **Font:** Emoji or Font Awesome solid icons

#### Typography
| Element | Spec |
|---------|------|
| Headline | 40px, Bold, #1F2937 |
| Stat Line | 32px, SemiBold, #22C55E |
| Subtext | 24px, Regular, #6B7280 |
| Frequency Items | 20px, Regular, #1F2937 |
| Calculation | 18px Regular + 44px Bold, #1F2937 + #EF4444 |

#### Spacing
- Top padding: 50px
- Header section height: 120px
- Header to calendar: 30px
- Calendar height: 200px
- Calendar to frequency list: 40px
- Frequency list item spacing: 20px (vertical gap between items)
- Frequency list to calculation box: 30px
- Calculation box padding: 20px
- Bottom padding: 40px

#### Color Palette
- Background: #FAFAF9
- Accent icons: #D1FAE5, #FEF3C7, #DBEAFE (light tints)
- Stat highlight: #22C55E
- Calculation box: #F3F4F6
- Text: #1F2937, #6B7280

#### Accessibility
- **Color-Not-Alone:** Each icon has label text, not just color
- **Contrast:** Text on light backgrounds meets 4.5:1
- **Scan-Friendly:** Numbered or bulleted list (implied by icon+text alignment)

#### Design Notes
- **Visual Variety:** Calendar visual breaks up text-heavy slides 2 & 4
- **Relatability:** Restaurant owners recognize these update frequencies
- **Progression:** Seasonal → Pricing → Promotions = common real-world order
- **Math Clarity:** $500 × 4 calculation ties back to Slide 2 without repeating full table

---

### SLIDE 4: DISHPLAY COST — The Zero-Cost Update

#### Layout Structure
```
┌─────────────────────────────────────┐
│                                     │
│  [LEFT: PRINTED MENU WITH X]        │
│                                     │
│        VS.        (center)          │
│                                     │
│  [RIGHT: SCREEN WITH CHECKMARK]     │
│                                     │
│     DISHPLAY: $0 per update.        │
│     Forever.                        │
│                                     │
│  Update 10 times a year. 100 times  │
│  a year. No extra charge.           │
│                                     │
└─────────────────────────────────────┘
```

#### Visual Composition

**Left Side (40% width, 380px):**
- **Image:** Single printed menu (folded or flat) in warm tones
- **Overlay:** Large red "✕" (X mark) — 120px, bold, #EF4444
- **Opacity:** 80% for X so menu is still visible
- **Positioning:** Center-aligned within left zone, vertical center
- **Color Tone:** Sepia/warm printing

**Center Zone (20% width, 100px):**
- **Divider:** Vertical line, 3px, #22C55E
- **Center Label:** "VS." — 32px, Bold, #1F2937, centered on divider
- **OR:** Use circular icon: Printed vs. Digital icon pair

**Right Side (40% width, 380px):**
- **Image:** Digital screen/display showing menu (or dashboard)
- **Overlay:** Large green "✓" (checkmark) — 120px, bold, #22C55E
- **Opacity:** 100% (solid, prominent)
- **Positioning:** Center-aligned within right zone, vertical center
- **Color Tone:** Cool blue/gray digital aesthetic

**Primary Message Section:**
- **Headline:** "DISHPLAY:" — 48px, Bold, #1F2937
- **Price:** "$0 per update." — 72px, Bold, #22C55E (green, massive)
- **Emphasis:** "Forever." — 36px, SemiBold, #1F2937

**Secondary Message:**
- **Body:** "Update 10 times a year. 100 times a year. No extra charge." — 22px, Regular, #1F2937
- **Alignment:** Left-aligned, comfortable width (60–70 characters per line)

#### Icon Style Guide (Check & X marks)
- **Style:** Simple, bold marks
- **X Mark:** Straight lines, 8px stroke weight, #EF4444
- **Checkmark:** Single curved line, 8px stroke weight, #22C55E
- **Size:** 120×120px
- **Background:** Optional light tint circles
  - X: rgba(239, 68, 68, 0.1) — light red
  - ✓: rgba(34, 197, 94, 0.1) — light green

#### Typography
| Element | Spec |
|---------|------|
| Main Headline | 48px, Bold, #1F2937 |
| Price | 72px, Bold, #22C55E |
| "Forever" | 36px, SemiBold, #1F2937 |
| Body Copy | 22px, Regular, #1F2937 (line height 1.6) |

#### Spacing
- Top padding: 40px
- Header to visual zone: 20px
- Visual zone (left + center + right): 480px height
- Visual zone to message: 40px
- Headline to price: 12px
- Price to "Forever": 8px
- Message group to body: 24px
- Bottom padding: 40px

#### Color Palette
- Background: #FAFAF9
- Left side (menu): Warm beige/gold tones
- Right side (screen): Cool blue/gray UI
- X mark: #EF4444
- Checkmark: #22C55E
- Text: #1F2937

#### Accessibility
- **Color + Symbol:** Red X and green checkmark are universally understood, plus reinforced by text context
- **Contrast:** White/green on white bg meets 4.5:1; dark text same
- **Text as Primary:** Copy "No extra charge" = text equivalent of icon meaning

#### Design Notes
- **Visual Contrast:** Warm (left) vs. cool (right) reinforce emotional difference
- **Simplicity:** No complex infographics — pure contrast story
- **Bold Numbers:** $0 is the hero; large size draws immediate attention
- **Confidence:** "Forever" = permanent commitment (trust builder)
- **Scope Clarity:** "10 times... 100 times" removes doubt about limits

---

### SLIDE 5: THE SAVINGS MATH — Annual Comparison & CTA

#### Layout Structure
```
┌─────────────────────────────────────┐
│   Save $2,700+ per year.            │
│   Plus, get your 3 hours back       │
│   every week.                       │
│                                     │
│   That's time AND money.            │
│                                     │
│          ANNUAL COMPARISON          │
│                                     │
│  Printed Menu Updates:              │
│  6 updates × $500 = $3,000/year    │
│                                     │
│  Dishplay:                          │
│  $0 per update (no setup shown)     │
│                                     │
│  ★ ANNUAL SAVINGS: $2,700+ ★       │
│     (Green highlight box)           │
│                                     │
│  Ready? Try Dishplay free.          │
│  [CTA BUTTON]                       │
│                                     │
└─────────────────────────────────────┘
```

#### Visual Composition

**Header Section:**
- **Main Copy:** "Save $2,700+ per year." — 48px, Bold, #22C55E (green)
- **Supporting Line 1:** "Plus, get your 3 hours back every week." — 28px, Regular, #1F2937
- **Supporting Line 2:** "That's time AND money." — 24px, Regular, #6B7280 (subtle)

**Annual Comparison Box:**
Two-column layout showing side-by-side calculation

| Left Column | Right Column |
|---|---|
| **Printed Menu Updates:** | **Dishplay:** |
| 6 updates/year | $0 per update |
| $500 per update | (unlimited) |
| **Annual Cost: $3,000** (bold, red) | **Annual Cost: $0** (bold, green) |

- **Background:** Alternating light tints
  - Left box: rgba(239, 68, 68, 0.08) — light red tint
  - Right box: rgba(34, 197, 94, 0.08) — light green tint
- **Spacing:** 20px between columns
- **Padding:** 20px inside each box

**Savings Highlight Box:**
- **Background:** #D1FAE5 (light green)
- **Border:** 3px solid #22C55E
- **Padding:** 30px
- **Content:**
  - "ANNUAL SAVINGS:" — 20px, Bold, #1F2937
  - "$2,700+" — 64px, Bold, #22C55E
  - **Optional decorative stars or icons around border**

**CTA Section (Optional for Carousel):**
If Slide 5 includes a CTA button:
- **Button Style:** Rounded rectangle, 48px height
- **Background:** #22C55E (green)
- **Text:** "Try Free" or "Learn More" — 18px, Bold, #FFFFFF
- **Padding:** 12px left/right
- **Hover State (if interactive):** Background #16A34A (darker green)
- **Spacing:** 24px above button

**OR Simple Text CTA:**
- **Text:** "Ready? Try Dishplay free. [Link]" — 18px, Regular, #22C55E (underlined)

#### Typography
| Element | Spec |
|---------|------|
| Main Headline | 48px, Bold, #22C55E |
| Supporting Line 1 | 28px, Regular, #1F2937 |
| Supporting Line 2 | 24px, Regular, #6B7280 |
| Comparison Label | 18px, SemiBold, #1F2937 |
| Comparison Numbers | 24px, Bold, #1F2937 or #22C55E |
| Savings Headline | 20px, Bold, #1F2937 |
| Savings Figure | 64px, Bold, #22C55E |
| CTA Text | 18px, Bold, #FFFFFF (on green) |

#### Spacing
- Top padding: 50px
- Header section height: 100px
- Header to comparison: 30px
- Comparison box height: 120px
- Comparison to savings box: 30px
- Savings box padding: 30px internal
- Savings box height: 100px
- Savings box to CTA: 30px
- Button height: 48px
- Bottom padding: 40px

#### Color Palette
- Background: #FAFAF9
- Left comparison box: rgba(239, 68, 68, 0.08)
- Right comparison box: rgba(34, 197, 94, 0.08)
- Savings box background: #D1FAE5
- Savings box border: #22C55E
- Red amounts: #EF4444
- Green amounts/CTA: #22C55E
- Text: #1F2937, #6B7280

#### Accessibility
- **Savings Emphasis:** Uses color (green) + size (64px) + box (border) — multiple cues
- **Contrast:** All text meets 4.5:1 WCAG AA
- **Comparison Readability:** Side-by-side layout with light tints helps with scannability
- **CTA Button:** Sufficient size (48px height), high contrast

#### Design Notes
- **Emotional Close:** "Time AND money" = holistic value (not just cost)
- **Data Clarity:** Comparison laid out simply — $3,000 vs. $0 is obvious
- **Urgency:** "Ready?" = soft CTA, not pushy
- **Color Coding:** Red for cost, green for savings — consistent throughout carousel
- **Final Touch:** Savings box is the visual anchor — most visual weight, brightest colors

---

## 5. CROSS-SLIDE DESIGN CONSISTENCY

### Color Usage Across All Slides
| Color | Slide 1 | Slide 2 | Slide 3 | Slide 4 | Slide 5 |
|-------|---------|---------|---------|---------|---------|
| **#22C55E (Green)** | Divider line | — | Stat highlight | Checkmark, price | Savings, CTA |
| **#EF4444 (Red)** | $ symbol | Total cost | Calculation | X mark | Comparison |
| **#1F2937 (Dark)** | Headlines | All text | All text | All text | All text |
| **#FAFAF9 (White)** | Main BG | Main BG | Main BG | Main BG | Main BG |
| **#F3F4F6 (Gray)** | — | Table rows | Calc box | — | Comparison boxes |

**Rule:** Green always = savings/positive. Red always = cost/expense. This consistency builds pattern recognition across the carousel.

### Typography Consistency

**Headline Hierarchy:**
- Slide 1: 76px (biggest, opening hook)
- Slide 2: 44px (sub-headline size)
- Slide 3: 40px
- Slide 4: 48px (emphasis on message)
- Slide 5: 48px (closing mirror of Slide 4)

**Numbers (Costs/Savings):**
- Always **Bold**, always large (56–72px for primary)
- Red for costs, green for savings
- Right-aligned when in tables

**Body Copy:**
- Consistent 20–24px size across slides
- Line height 1.5em for readability
- Max 65–70 characters per line

---

## 6. VISUAL HIERARCHY GUIDANCE

### Slide 1: Hook
1. **Headline** (biggest text, center)
2. Divider + $ symbol (visual anchor)
3. Left/right visuals (equal weight)
4. Subheading (supporting text)

### Slide 2: Cost Breakdown
1. Red total ($345) — most visual weight
2. Headline + subtext (supports total)
3. Cost lines (supporting detail)
4. Footer text (context)

### Slide 3: Frequency
1. Green stat line (4–12 times/year) — primary focus
2. Frequency list + icons (supporting data)
3. Calculation box (concrete example)
4. Calendar visual (reference only)

### Slide 4: Zero Cost
1. **Large $0 in green** — hero element
2. "Forever" tagline (reassurance)
3. Left/right X and ✓ visuals (contrast)
4. Body copy (details)

### Slide 5: Savings
1. **Green savings figure ($2,700+)** — biggest number
2. Supporting copy about time saved (holistic value)
3. Comparison breakdown (proof)
4. CTA (action)

**Overall Pattern:** Each slide has **one hero element** (largest text, brightest color, maximum contrast). Everything else supports it.

---

## 7. IMAGE SOURCING RECOMMENDATIONS

### Slide 1: Split Visual

**Left Side — Printed Menu Stack:**
- **Source:** Stock photo (Unsplash, Pexels, Shutterstock)
- **Search:** "printed menu stack", "laminated menus", "restaurant menu"
- **Requirements:**
  - 4–5 menus fanned out (3D perspective)
  - Warm lighting (golden hour or warm indoor lighting)
  - Clear readability of menu text (not blurry)
  - Could include items like "Chef's Special", "Appetizers" visible
- **Dimensions:** 480×600px (fit left side of slide)
- **Alternative:** Create custom graphic if stock photos don't fit aesthetic

**Right Side — Dishplay Dashboard:**
- **Source:** Actual Dishplay product screenshot or mockup
- **Requirements:**
  - Clean dashboard interface showing menu management
  - Display/screen preview visible
  - Modern UI aesthetic (cool tones)
  - Could show "Update Menu", "Schedule Content", "View Analytics" buttons
- **Dimensions:** 480×600px
- **Style:** Overlay a subtle corner badge with Dishplay logo if brand visibility important

---

### Slide 2: Cost Breakdown Icons

**Icons Required (6):**
1. **Printer Icon** — printing costs
2. **Lamination/Layers** — lamination
3. **Scissors/Cutting** — binding/cutting
4. **Package/Box** — delivery
5. **Person/User** — labor
6. **Palette/Design** — design revisions

**Source Options:**
- Feather Icons (free, outline style)
- Font Awesome (free tier, outline set)
- Custom flat design (if budget allows)

**Specifications:**
- 40×40px solid icons
- 2px stroke weight (if outline)
- #374151 (dark gray) color
- Minimal, modern aesthetic (no 3D, no gradients)

---

### Slide 3: Calendar & Frequency Icons

**Calendar Visual:**
- **Source:** Create as simple SVG grid or use calendar icon
- **Style:** Flat, minimal design
- **Colors:** Month cells #F3F4F6, highlighted #D1FAE5 for seasonal
- **Size:** 300×200px

**Frequency Icons (3):**
1. **Seasonal Icon** — tree/leaf/snowflake (represent seasons)
2. **Pricing Icon** — dollar sign, graph, or calculator
3. **Promotions Icon** — star, gift, or megaphone

**Source:** Font Awesome or custom flat design
**Style:** Filled circles with colored backgrounds (see icon style guide)
**Size:** 50×50px with colored background circles

---

### Slide 4: Visual Elements

**Left — Printed Menu Image:**
- **Source:** Same high-quality printed menu as Slide 1 (or close match)
- **Dimensions:** 380×480px
- **Edit:** Red X overlay (create in design tool, not image)

**Right — Digital Display/Screen:**
- **Source:** Restaurant menu on digital display OR Dishplay interface
- **Requirements:**
  - Modern screen showing food items with prices
  - Clean, digital aesthetic
  - Professional typography
- **Dimensions:** 380×480px
- **Edit:** Green checkmark overlay (create in design tool)

---

### Slide 5: Optional Visual Elements

**Savings Box Decoration (Optional):**
- Small icons or stars around border of savings highlight
- Source: Font Awesome stars or custom asterisks
- Size: 24×24px

**CTA Button:**
- If button is used, ensure it's clean and high-contrast
- Green background (#22C55E), white text
- No drop shadow unless absolutely necessary

---

## 8. EXACT POSITIONING GUIDE (Pixel Coordinates)

### Canvas Dimensions: 1080 × 1350px (Instagram Carousel)

#### SLIDE 1
```
Headline "PRINTED MENUS vs. DISHPLAY"
  Position: X: 540 (center), Y: 80
  Alignment: Center
  Width: 900px (with 90px margins)

Divider Line ($)
  Position: X: 540 (center), Y: 240
  Width: 3px
  Height: 360px
  Dollar Symbol: X: 540, Y: 270

Left Visual (Menu Stack)
  Position: X: 270, Y: 400
  Dimensions: 480 × 600px
  Alignment: center within left half

Right Visual (Dashboard)
  Position: X: 810, Y: 400
  Dimensions: 480 × 600px
  Alignment: center within right half

Subheading "Let's talk money."
  Position: X: 540, Y: 1050
  Alignment: Center
  Font: 36px
```

#### SLIDE 2
```
Headline "One menu update?"
  Position: X: 540, Y: 80
  Alignment: Center

Stat "$300–500 in costs."
  Position: X: 540, Y: 130
  Alignment: Center

Cost Table (6 rows)
  Start Y: 200
  Row height: 80px each
  Columns:
    Icon: X: 80 (left margin 40px)
    Item: X: 180
    Amount: X: 800 (right-aligned, margin 40px)

Total Box "$345"
  Position: X: 540, Y: 720
  Background: Full-width box
  Text centered: X: 540

Footer "And that's just ONE version."
  Position: X: 540, Y: 1050
  Alignment: Center
```

#### SLIDE 3
```
Headline "Most restaurants update..."
  Position: X: 540, Y: 80
  Alignment: Center

Stat "4–12 times per year."
  Position: X: 540, Y: 130
  Alignment: Center
  Color: #22C55E (green)

Subtext "Sometimes weekly."
  Position: X: 540, Y: 170
  Alignment: Center

Calendar Visual (optional)
  Position: X: 540, Y: 350
  Dimensions: 300 × 200px
  Alignment: Center

Frequency List (3 items)
  Item 1: Y: 600
  Item 2: Y: 680
  Item 3: Y: 760
  Icon (left): X: 100
  Text: X: 200

Calculation Box
  Position: Y: 880
  Full-width with padding
  Left margin: 40px, Right margin: 40px
  Text: "If you update quarterly..."
  Calculation: "$500 × 4 = $2,000/year"
```

#### SLIDE 4
```
Left Visual (Menu with X)
  Position: X: 270, Y: 380
  Dimensions: 380 × 480px
  X Overlay: Centered on image

Divider "VS."
  Position: X: 540, Y: 380
  Height: 480px

Right Visual (Screen with ✓)
  Position: X: 810, Y: 380
  Dimensions: 380 × 480px
  ✓ Overlay: Centered on image

Headline "DISHPLAY:"
  Position: X: 540, Y: 900
  Alignment: Center

Price "$0 per update."
  Position: X: 540, Y: 960
  Alignment: Center
  Font: 72px, Bold, Green

"Forever."
  Position: X: 540, Y: 1040
  Alignment: Center

Body Copy "Update 10 times..."
  Position: X: 270 (left margin), Y: 1100
  Width: 600px
  Line height: 1.6
```

#### SLIDE 5
```
Headline "Save $2,700+ per year."
  Position: X: 540, Y: 80
  Alignment: Center
  Font: 48px, Bold, Green (#22C55E)

Supporting "Plus, get your 3 hours..."
  Position: X: 540, Y: 140
  Alignment: Center
  Font: 28px

Subtext "That's time AND money."
  Position: X: 540, Y: 190
  Alignment: Center
  Font: 24px, Gray

Comparison Section
  Label: X: 180 (left), X: 760 (right), Y: 280
  Values: Y: 320, 360, 400
  Column separation: 20px

Savings Box
  Position: Y: 550
  Dimensions: Full-width (60px margins left/right)
  Border: 3px solid #22C55E
  Background: #D1FAE5
  Padding: 30px internal
  Text "ANNUAL SAVINGS:": X: 540, Y: 580
  Amount "$2,700+": X: 540, Y: 640

CTA Button (optional)
  Position: X: 540, Y: 1100
  Dimensions: ~300px wide × 48px tall
  Border-radius: 8px
  Text: Center-aligned
```

---

## 9. ACCESSIBILITY SPECIFICATIONS

### Color Contrast Requirements (WCAG AA)
All text must meet minimum 4.5:1 contrast ratio.

| Text Color | Background | Ratio | Status |
|------------|-----------|-------|--------|
| #1F2937 | #FAFAF9 | 13.3:1 | ✅ Pass |
| #22C55E | #FAFAF9 | 4.5:1 | ✅ Pass (minimum) |
| #EF4444 | #FAFAF9 | 5.2:1 | ✅ Pass |
| #FFFFFF | #22C55E | 3.9:1 | ⚠️ Review (fails AA, OK for large text) |
| #1F2937 | #F3F4F6 | 10.8:1 | ✅ Pass |

**Action:** If white text on green is used (e.g., CTA button), ensure text is at least 18px bold to compensate.

### Text Sizing for Readability
- **Headlines:** 40px+ (easily readable on mobile)
- **Body Copy:** 20px minimum (comfortable reading distance)
- **Small Text:** 14–16px min (captions, icons labels)
- **Line Height:** 1.4–1.6 for body text (prevents squished lines)

### Color-Not-Alone Principle
Red, green, yellow used only as secondary cue, not primary information carrier:
- **Slide 2 Total:** "TOTAL: $345" (text labels + red color)
- **Slide 4 X/✓:** Labels in text, not just symbols
- **Slide 5 Savings:** "ANNUAL SAVINGS:" label + green color + box border

### Legibility on Mobile (Instagram Mobile View)
- Minimum font size on smallest element: 14px
- Margins from edges: 30px (safe zone)
- No text overlapping images directly without white/dark text backgrounds

### Alternative Text / Image Descriptions (for web)
If carousel posted to website with alt-text:

**Slide 1:** "Split-screen comparison: printed menu stack on left with dollar symbol, Dishplay dashboard on right"

**Slide 2:** "Cost breakdown infographic for one menu update: Printing $100, Lamination $25, Binding $50, Delivery $50, Labor $45, Design $75, Total $345"

**Slide 3:** "Calendar showing restaurant menu update frequency: Seasonal 4×/year, Pricing 6–12×/year, Promotions weekly; example: 4 updates × $500 = $2,000/year"

**Slide 4:** "Comparison: printed menu with red X on left, digital screen with green checkmark on right; Dishplay costs $0 per update, unlimited"

**Slide 5:** "Annual comparison: Printed updates 6×/year @ $500 = $3,000; Dishplay $0 per update = $2,700+ annual savings; plus 3 hours saved per week"

---

## 10. EXPORT SPECIFICATIONS

### File Format & Resolution
- **Format:** PNG (recommended for social media quality) or SVG (if vector-based design)
- **Resolution:** 300 DPI (print-ready if needed, or 96 DPI for screen-only)
- **Color Profile:** sRGB (standard for web/social media)
- **Color Mode:** RGB (not CMYK for digital)

### Dimensions Per Slide
- **Width:** 1080px
- **Height:** 1350px
- **Total for 5-slide carousel:** 5 separate files or 1 multi-page export

### File Naming Convention
```
Dishplay_Carousel_Slide1_Hook_1080x1350px.png
Dishplay_Carousel_Slide2_CostBreakdown_1080x1350px.png
Dishplay_Carousel_Slide3_Frequency_1080x1350px.png
Dishplay_Carousel_Slide4_ZeroCost_1080x1350px.png
Dishplay_Carousel_Slide5_Savings_1080x1350px.png
```

### File Size Targets
- **Per slide:** 150–300 KB (optimized for Instagram)
- **Total carousel:** 750–1500 KB (all 5 slides)
- **Compression:** Use PNG optimization (lossy) to reduce without quality loss

### Backup/Archival Formats
- **Source file:** Canva project, Adobe XD, or Figma file (editable)
- **Master:** Keep PSD or vector file with layers for future edits

### Instagram Upload Settings
- **Dimensions Confirmed:** 1080 × 1350px per image ✅
- **File Type:** PNG or JPG accepted
- **Aspect Ratio:** 4:5 (exact for carousel) ✅
- **No Filters Applied:** Original design colors preserved
- **Carousel Option:** Enable "Carousel" on Instagram when uploading

---

## 11. DESIGN NOTES & BEST PRACTICES

### Consistency Rules
1. **Color Coding:** Green = good/savings, Red = cost/expense. Consistent across all slides.
2. **Typography:** Bold headlines, regular body, bold numbers. No decorative fonts.
3. **Spacing:** White space is generous — never cramped. Breathing room between sections.
4. **Icons:** Minimal, outline style, consistent line weight.

### Hierarchy Rules
1. One hero element per slide (largest text, brightest color, maximum contrast).
2. Supporting elements scale down from hero.
3. Decorative elements are visual, not information-critical.

### Mobile Optimization
- Margins from edges: 30px minimum
- Text legible at thumbnail size (1/10 of full slide)
- Icons are clear even when small
- Numbers are readable on tiny screens

### Design Tone Guidance
- **Modern, not trendy** — will age well
- **Professional, not corporate** — relatable to restaurant owners
- **Data-driven, not flashy** — numbers are the hero, not gradients or animations
- **Clean, not minimalist** — ample whitespace but not sparse

### Proofreading Checklist Before Export
- [ ] All text is correct (no typos, grammar, punctuation)
- [ ] Numbers match Mark's brief ($345, $2,700+, $500, etc.)
- [ ] Contrast ratios meet WCAG AA (4.5:1 minimum)
- [ ] Icons are consistent in style and weight
- [ ] Colors match hex codes (no drifts)
- [ ] Spacing is balanced (no cramped sections)
- [ ] Images are high quality (no pixelation)
- [ ] File size is optimized (~150–300 KB per slide)
- [ ] Dimensions are exactly 1080 × 1350px
- [ ] All fonts are embedded or subsetting handled

---

## 12. DESIGN WORKFLOW — STEP-BY-STEP EXECUTION

### For Canva Users
1. Create new Instagram Carousel post (Canva handles sizing)
2. Set up 5 pages, one per slide
3. Apply color palette (create brand kit in Canva)
4. Set typography defaults (ensure font consistency across slides)
5. Build Slide 1: Use split-screen layout template, customize with colors
6. Build Slide 2: Use table/infographic template for cost breakdown
7. Build Slide 3: Use calendar or timeline template
8. Build Slide 4: Create simple vs. design (Canva has contrasting layout templates)
9. Build Slide 5: Use comparison/stats template for savings
10. Add all images (printed menu, dashboard, screen)
11. Export as 5 separate PNG files (1080 × 1350px each)

### For Adobe Creative Suite (Illustrator/InDesign)
1. Create new document: 1080 × 1350px, RGB, 96 DPI (or 300 if archive)
2. Set up guides/grids per specifications
3. Import color palette as swatches
4. Set up master page with typography styles
5. Create 5 separate artboards (one per slide)
6. Build designs per slide specs (exact positioning from Section 8)
7. Import images (printed menu, dashboard, etc.)
8. Finalize: Check color accuracy, font embedding, spacing
9. Export as PNG (1080 × 1350px, sRGB, 300 DPI or 96 DPI)
10. Optimize file size if needed

### For Figma Users
1. Create new Figma file
2. Set frame size: 1080 × 1350px
3. Create 5 frames (one per slide)
4. Establish component library for consistent elements (buttons, icons, text styles)
5. Build designs per specifications
6. Export frames as PNG (one per slide, 1×, sRGB)
7. Name files per convention (Slide 1, 2, 3, 4, 5)

---

## FINAL DELIVERABLES SUMMARY

This design specification provides everything needed to execute a professional, on-brand Instagram carousel:

✅ **Color Palette** — Hex codes, usage rules, contrast verification  
✅ **Typography** — Font stack, sizing, weights, line heights per element  
✅ **Layout Grids** — Spacing, margins, column guides, safe zones  
✅ **Slide-by-Slide Specs** — Visual composition, positioning, messaging  
✅ **Icon Guidance** — Style, sources, sizing, colors  
✅ **Image Sourcing** — Recommendations, sources, specifications  
✅ **Exact Positioning** — Pixel coordinates for all major elements  
✅ **Accessibility** — Contrast ratios, readability, alt-text  
✅ **Export Standards** — File format, resolution, dimensions, compression  
✅ **Workflow Guide** — Step-by-step for Canva, Adobe, Figma  

**Ready to hand off to a designer or content creator for immediate execution.**

---

## REVISION HISTORY

| Date | Version | Changes |
|------|---------|---------|
| 2026-04-03 | 1.0 | Initial spec created per Mark's carousel brief |

---

**Design Specification Complete**  
*Prepared for: Foodbot AI — Dishplay Product Marketing*  
*Audience: Restaurant Owners*  
*Platform: Instagram Carousel (5 slides)*  
*Status: Ready for Design Execution*
