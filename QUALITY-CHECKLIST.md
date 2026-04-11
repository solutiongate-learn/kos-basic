# Quality Checklist: Frame Validation Standards

## Overview

Before submitting a frame to KOS, it must pass this quality checklist. Use this for self-review before opening a PR.

---

## Pre-Submission Checklist

### Content Quality

- [ ] **Atomic unit:** Frame covers ONE idea, not multiple ideas
- [ ] **Appropriate length:** 500-1500 words (not <300, not >2000)
- [ ] **Clear and concrete:** Explains concept with examples, not just theory
- [ ] **Well-organized:** Logical flow, clear sections
- [ ] **Scannable:** Headers, bullet points, code blocks where appropriate
- [ ] **No jargon without definition:** Technical terms are explained or linked
- [ ] **Accurate:** Information is correct (verify facts)
- [ ] **Complete:** Answers the question posed by the title
- [ ] **Updated:** Uses current information (not outdated)

### Metadata (YAML)

- [ ] **kf-id:** Unique, lowercase-with-dashes, descriptive
- [ ] **kf-slug:** Human-readable, URL-safe version of ID
- [ ] **kf-title:** Searchable, clear, matches content
- [ ] **kf-author:** Your name (will be immutable)
- [ ] **kf-created:** Today's date in YYYY-MM-DD format
- [ ] **kf-status:** "draft" (correct for first submission)
- [ ] **kf-template:** Valid template name (Concept, Technique, etc.)
- [ ] **kf-tags:** 4-6 tags, specific and searchable (not vague)
- [ ] **kf-prerequisites:** Frames people should know first (verified to exist)
- [ ] **kf-version:** 1.0 for first version
- [ ] **kf-visibility:** public (unless proprietary)
- [ ] **kf-license:** CC-BY-4.0 or CC0 recommended
- [ ] **kf-source:** Attribution to original sources

### Linking

- [ ] **Has prerequisites:** At least one frame listed in kf-prerequisites
- [ ] **Prerequisites exist:** All listed kf-prerequisites are valid frame IDs
- [ ] **Related frames:** Linked related frames using [[slug]] notation
- [ ] **Related frames exist:** All linked frames are valid
- [ ] **No red links:** Test in Obsidian, all links should be recognized
- [ ] **No circular deps:** Frame doesn't depend on something that depends on it
- [ ] **Not isolated:** Frame has connections to other frames
- [ ] **Graph tested:** Tested in Obsidian graph view, connections visible

### Examples & Evidence

- [ ] **Has at least one example:** Real-world example, code sample, or diagram
- [ ] **Examples are accurate:** Examples actually work/are correct
- [ ] **Examples are relevant:** Examples support the concept
- [ ] **Code is commented:** If code included, comments explain what it does
- [ ] **Diagram is clear:** If visual, diagram is readable and labeled

### Attribution & Licensing

- [ ] **Source cited:** kf-source field includes attribution
- [ ] **License respected:** Content license matches usage (no GPL violations)
- [ ] **Original creator credited:** Author/source names are prominent
- [ ] **Modifications noted:** If adapted, modifications are documented
- [ ] **Permission obtained:** For proprietary content, written permission
- [ ] **Not plagiarized:** Content transformed, not copied verbatim
- [ ] **Quotes properly marked:** Long quotes have quotation marks + attribution
- [ ] **Fair use reasonable:** Not reproducing entire source work

### Formatting & Style

- [ ] **Markdown valid:** No syntax errors
- [ ] **Headings hierarchical:** H2 for main sections, H3 for subsections (not H1)
- [ ] **Code blocks formatted:** Code is in proper code blocks with language specified
- [ ] **No excessive formatting:** Not overusing bold, italics, ALL CAPS
- [ ] **Links formatted:** External links are `[text](url)`, internal are `[[slug]]`
- [ ] **Tables clear:** If included, tables are readable and labeled
- [ ] **Lists consistent:** Bullet points or numbered lists used appropriately
- [ ] **No typos:** Spell-checked and proofread

### Template-Specific

#### If Concept Frame:
- [ ] Explains WHAT the concept is
- [ ] Explains WHY it matters
- [ ] Includes real-world example
- [ ] Connects to related concepts

#### If Technique Frame:
- [ ] Clear step-by-step process
- [ ] Realistic effort/time estimate
- [ ] Common pitfalls documented
- [ ] Prerequisites are foundational concepts
- [ ] Example walkthrough included

#### If Implementation Frame:
- [ ] Working, tested code
- [ ] Code is commented and explained
- [ ] Input/output examples provided
- [ ] Error handling discussed
- [ ] Links to technique frames showing how to use

#### If Comparison Frame:
- [ ] Compares 2-3 clear options
- [ ] Pros/cons for each option
- [ ] Use cases when each is better
- [ ] Neutral, balanced tone (not promoting one choice)
- [ ] Cites sources for comparisons

#### If Learning Path Frame:
- [ ] Logical sequence (can follow in order)
- [ ] Estimated time for completion
- [ ] Clear learning outcomes
- [ ] All referenced frames exist
- [ ] Difficulty progression (easy→hard)

#### If Decision Frame:
- [ ] Context is clear (why this decision matters)
- [ ] Options considered are listed
- [ ] Reasoning for chosen option is documented
- [ ] Success criteria defined
- [ ] Responsible party identified
- [ ] Timeline mentioned

#### If Process Frame:
- [ ] Steps are clear and sequential
- [ ] Roles/responsibilities defined
- [ ] Timeline/frequency documented
- [ ] Quality criteria specified
- [ ] Links to supporting technique frames

---

## Self-Review Questions

**Clarity:**
- [ ] Could someone unfamiliar with this topic understand it after reading?
- [ ] Would I understand this if I read it in 6 months?

**Completeness:**
- [ ] Does this frame answer the question posed by its title?
- [ ] Are there obvious gaps that should be filled?

**Accuracy:**
- [ ] Is the information correct?
- [ ] Are statistics/data points sourced?
- [ ] Would a domain expert approve this?

**Usefulness:**
- [ ] Is this frame useful to others?
- [ ] Would this frame help someone solve a real problem?
- [ ] Is it better than what already exists on this topic (if anything)?

**Connections:**
- [ ] Does this frame fit naturally into KOS?
- [ ] Are the links making sense?
- [ ] Would readers naturally discover this?

---

## Common Issues & Fixes

### Issue: Frame is too long (>2500 words)

**Fix:**
- [ ] Break into multiple frames (Concept + Technique + Implementation)
- [ ] Move detailed examples to separate Implementation frame
- [ ] Create Learning Path frame that sequences the topic
- [ ] Move references/further-reading to separate Glossary frame

### Issue: No clear prerequisites

**Fix:**
- [ ] Think: "What must someone know first?"
- [ ] Link to foundational concepts
- [ ] If no existing prerequisites, create them
- [ ] Add at least one kf-prerequisite

### Issue: Multiple ideas in one frame

**Fix:**
- [ ] Identify each distinct idea
- [ ] Create separate frame for each
- [ ] Link them with related-frames
- [ ] Possibly create Learning Path to sequence them

### Issue: Links don't work in Obsidian

**Fix:**
- [ ] Verify frame IDs are correct (match filename)
- [ ] Check spelling of frame slugs
- [ ] Ensure linked frames actually exist
- [ ] Use lowercase-with-dashes naming consistently
- [ ] Test each link individually

### Issue: Missing examples

**Fix:**
- [ ] Add at least one concrete example
- [ ] For code frames, include working code
- [ ] For business frames, include real metrics/numbers
- [ ] For techniques, show step-by-step walkthrough

### Issue: Source not cited

**Fix:**
- [ ] Identify all sources used
- [ ] Add URLs/DOIs
- [ ] Include author names
- [ ] Specify license type
- [ ] Note any modifications made

### Issue: Tags are too vague

**Bad:** `[analytics, stuff, data, important]`
**Good:** `[cohort-analysis, retention, user-behavior, product-metrics]`

**Fix:**
- [ ] Use specific keywords, not generic categories
- [ ] Tags should be searchable
- [ ] 4-6 tags maximum
- [ ] Lowercase with hyphens

---

## Obsidian Testing Procedure

1. **Copy frame file** to your KOS vault
2. **Open Obsidian** and refresh vault
3. **Test each link:**
   - Click each `[[link]]` to verify it opens the frame
   - Verify no red/broken links appear
4. **Open Graph View** (Cmd/Ctrl + G):
   - New frame should be visible
   - Prerequisites should form a tree/DAG structure
   - No circular dependencies (visual check)
5. **Verify metadata:**
   - YAML should render cleanly (no error messages)
   - Title, author, tags should be visible
6. **Check formatting:**
   - Headers render properly
   - Code blocks display correctly
   - Lists format correctly
   - Tables align properly
7. **Search test:**
   - Use Obsidian search to find frame by title
   - Use search by tag (should appear in results)

---

## Community Feedback Checklist

When you open a PR, reviewers will check:

- [ ] Content is accurate and well-explained
- [ ] Metadata is complete and correct
- [ ] Links are meaningful and functional
- [ ] Attribution/sources are proper
- [ ] Examples are relevant and helpful
- [ ] Writing is clear and organized
- [ ] Frame fits into KOS architecture
- [ ] No duplication of existing frames (or clear enhancement)

**What reviewers might ask:**
- "Can you expand example X?"
- "This prerequisite seems missing..."
- "Could this link to [related frame]?"
- "Is the source properly cited?"
- "Can you add more context on [concept]?"
- "Did you check [related frame] for duplication?"

---

## Publication Standards

To move from "draft" to "published":

1. **Self-review complete:** All checklist items passing
2. **PR feedback incorporated:** Community suggestions addressed
3. **Final testing done:** Obsidian tested one more time
4. **Maintainer approval:** At least one reviewer approves
5. **Merged to main:** Frame is now official

---

## Maintenance After Publication

After your frame is merged:

- [ ] **Monitor for issues:** Check comments/discussions
- [ ] **Update when needed:** If information becomes outdated
- [ ] **Fix broken links:** If linked frames are updated
- [ ] **Add related frames:** As new related content is added
- [ ] **Maintain versioning:** Document significant updates in kf-version

---

## Performance Metrics (Optional)

After publication, you can track:

- **Link count:** How many other frames link to this?
- **Discovery:** How often is it found by search/tags?
- **Graph degree:** How central is it in the knowledge graph?
- **Learning path inclusion:** Is it part of any learning paths?
- **Community feedback:** Comments, questions, improvements suggested

---

## Final Sanity Check

Before you submit the PR, ask yourself:

**1. Would I refer someone to this frame?**
   - Yes = Good
   - Maybe = Might need improvements
   - No = Not ready yet

**2. Is this better than a generic Google search result?**
   - Yes = Great
   - Similar = Needs unique value add
   - No = Rethink the frame

**3. Does this connect to the KOS ecosystem?**
   - Yes = Will be discoverable
   - Somewhat = Add more links
   - No = May be too isolated

**4. Could someone with basic knowledge understand this?**
   - Yes = Well-explained
   - Maybe = Add more prerequisites
   - No = Too advanced without foundation

**5. Does this frame exist for good reason?**
   - Yes = Fill a real gap
   - Somewhat = Clarify the value
   - No = Consider merging with existing frame

---

## Quick Checklist (2-minute version)

Before submitting:
- [ ] Title and content match
- [ ] All YAML fields filled (7 required, more optional)
- [ ] At least one prerequisite set
- [ ] Examples included
- [ ] Source cited (if applicable)
- [ ] No red links in Obsidian
- [ ] ~1000 words (+/- 30%)
- [ ] Clear and concise
- [ ] Spell-checked

✅ Ready to submit!
