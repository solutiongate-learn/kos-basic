# KOS Copyright Policy

*Guidelines for contributors creating domain knowledge frames*

---

## Why This Matters

KOS is an open project. Every frame published to this vault may be downloaded, shared, and built upon by anyone. This means that every piece of content must be either:

1. **Original** — written by you from your own understanding, or
2. **Properly attributed** — referencing an open-licensed source in `kf-links`, without reproducing its text

Getting this right protects the KOS community from legal risk and ensures the vault has genuine, high-quality content rather than copied material.

---

## The Core Rule

**Write everything in your own words.**

When you sit down to write a Knowledge Frame, your source material (textbooks, papers, courses) is for your *understanding*, not for copying. Close the source before you write. Explain the concept as if teaching someone who cannot see your sources — because they cannot.

---

## What You May Do

### ✅ Original Writing
Write definitions, explanations, examples, and analyses entirely in your own words. Even if you learned a concept from a specific textbook, your explanation of it is your intellectual work.

### ✅ Short Quotations (with attribution)
You may include a brief direct quote (up to 15 words) if it adds something a paraphrase cannot — a precise technical definition from a standard, for example. Format it clearly and include the source in `kf-links`. Example:

```
kf-links:
  - url: "https://source.example.com"
    title: "Source Title"
    type: "source"
    description: "Quoted: 'exact phrase here' — used for definition precision"
```

### ✅ Citations and References
You may cite any source in `kf-links` and refer to its ideas without reproducing them. "According to [Author], the key principle is..." followed by your own explanation is always acceptable.

### ✅ Open-Licensed Datasets
For code examples, use datasets with clear open licenses. The following are safe to use:

| Source | License | URL |
|--------|---------|-----|
| UCI Machine Learning Repository | Open / CC | https://archive.ics.uci.edu/ |
| Kaggle (CC0 datasets only) | CC0 | https://kaggle.com/datasets |
| UK Government Open Data | Open Government Licence | https://data.gov.uk/ |
| US Government Open Data | Public Domain | https://data.gov/ |
| World Bank Open Data | CC BY 4.0 | https://data.worldbank.org/ |
| Our World in Data | CC BY | https://ourworldindata.org/ |

Always record the dataset name, source URL, and license in `kf-properties.dataset-license` and `kf-links`.

### ✅ Open-Source Library Documentation
Reading and referencing official library documentation (NumPy, pandas, scikit-learn, R base packages, etc.) is fine. Do not copy code examples from documentation verbatim — adapt them into your own implementation.

### ✅ Original Code
All code in KF-Implementation frames must be written by you. Writing code that performs a technique is not the same as reproducing someone else's code. The algorithm belongs to mathematics; your implementation of it belongs to you.

---

## What You May NOT Do

### ❌ Reproduce Text from Textbooks or Courses
Do not copy sentences or paragraphs from textbooks, academic papers, online courses, or paywalled content — even if you paraphrase closely. This applies to both free and paid sources.

### ❌ Copy Code from Proprietary Sources
Do not copy code from commercial courses (Coursera, Udemy, etc.), textbooks, or any source that does not explicitly provide an open-source license for its code.

### ❌ Use Proprietary Datasets
Do not use datasets that require login, subscription, or have restrictive terms of service. If you are unsure about a dataset's license, do not use it. Find an alternative from the approved list above.

### ❌ Reproduce Figures, Charts, or Diagrams
Do not reproduce visual content from other sources. Create original diagrams, or reference the source and describe it in text. Obsidian-rendered markdown supports Mermaid diagrams for original diagramming.

### ❌ Reproduce Worked Examples Verbatim
A worked example from a textbook (e.g., "the classic iris dataset used in Chapter 4 of...") should not be reproduced directly. Create a new scenario that demonstrates the same principle.

---

## A Practical Workflow

When creating a domain knowledge frame:

1. **Read and understand** your sources thoroughly — textbooks, papers, courses
2. **Close all sources** before you begin writing
3. **Write from memory** — if you cannot explain it without looking, you do not understand it well enough to write a frame
4. **Re-open sources** only to verify facts (names, numbers, dates) or to find a reference URL for `kf-links`
5. **Credit everything** you consulted in `kf-links`, even if you didn't quote it

---

## Licensing of KOS Content

All original content created for KOS is published under the **Creative Commons Attribution 4.0 International (CC BY 4.0)** licence unless the frame specifies otherwise.

This means:
- Anyone may share, adapt, and build upon the content
- They must give appropriate credit to KOS and the frame author
- No additional restrictions may be applied

Code in KF-Implementation frames is published under the **MIT Licence** unless otherwise noted.

---

## Reporting Concerns

If you encounter a frame that appears to contain reproduced content without proper attribution, note the KF-ID and the suspected source in the frame's `kf-status` field (set to "review") and raise it with the vault maintainer. Do not delete or modify frames without discussion.

---

*COPYRIGHT-POLICY.md — KOS v1.0.0 — March 2026*
*This policy applies to all domain knowledge frames contributed to KOS*
