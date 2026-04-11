# KOS Best Practices

## Creating Frames

✅ **One idea per frame** - Atomic, shareable units  
✅ **Clear titles** - Use `# Title` as first line  
✅ **Complete metadata** - At least: id, template, status  
✅ **Examples included** - Show concrete applications  
✅ **Link related frames** - Use `[[wikilinks]]`

❌ Don't: Create 20-page mega-documents  
❌ Don't: Leave metadata incomplete  
❌ Don't: Create isolated frames (link them!)

## Linking

✅ **Link genuine relationships** - Only if truly related  
✅ **Use wikilinks** - `[[frame-name]]` in Obsidian  
✅ **Create index frames** - Overview of related frames  

❌ Don't: Link everything to everything  
❌ Don't: Orphan frames (connect them)

## Naming

✅ **Clear filenames** - `deep-work-focus-neuroscience.md`  
✅ **Consistent naming** - Follow your pattern  
✅ **Lowercase with hyphens** - Easier to find  

❌ Don't: `document1.md`, `notes.md`, `stuff.md`

## Status Management

```yaml
kf-status: draft      # Still working on it
kf-status: active     # Complete and using
kf-status: archived   # Old, keep for history
```

Archive, don't delete. Others may reference old frames.

## Metadata

✅ Always include: `kf-id`, `kf-template`, `kf-status`  
✅ Add source info if learning from something  
✅ Add review dates for decisions  
✅ Use meaningful tags  

## Sharing

✅ **Review before sharing** - Make sure it's complete  
✅ **Credit sources** - Always cite where you learned  
✅ **Update linked frames** - If you improve one  

## Collaboration

✅ **Discuss changes** - In team meetings/Slack  
✅ **Use clear commit messages** - "Add decision about X"  
✅ **Review pull requests** - If team uses GitHub collaboration  

---

## Anti-Patterns to Avoid

| ❌ Anti-Pattern | ✅ Better Way |
|--------|-----------|
| One massive "Knowledge.md" | Multiple frames, linked |
| Frames with no metadata | Complete metadata always |
| Isolated, orphan frames | Connect related frames |
| Never archive old frames | Archive when obsolete |
| Share everything publicly | Share only when ready |
| Vague titles | Clear, specific titles |
| No source attribution | Always cite sources |

---

## Daily Routine

1. **Learn** something (read, listen, observe)
2. **Capture** in KOS (create 1-2 frames)
3. **Link** to related ideas
4. **Push** to GitHub
5. **Done!** Your knowledge is captured, versioned, shareable

---

See [QUICK-START-5MIN.md](../guides/QUICK-START-5MIN.md) to start.
