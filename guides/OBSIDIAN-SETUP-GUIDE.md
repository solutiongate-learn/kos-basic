# KOS v2.0: Obsidian Setup Guide

**Purpose**: Get KOS running in Obsidian in 5 minutes  
**Level**: Beginner-friendly  
**Time**: 5-10 minutes

---

## Step 1: Clone or Download KOS

### Option A: Using Git (Recommended)

```bash
git clone https://github.com/[YourUsername]/kos-basic.git
cd kos-basic
```

### Option B: Download as ZIP

1. Go to GitHub: `https://github.com/[YourUsername]/kos-basic`
2. Click "Code" → "Download ZIP"
3. Extract to a folder you like

### Option C: Create Fresh

If you want to start from scratch:

```bash
mkdir my-kos
cd my-kos
# Copy templates and structure from this guide
```

---

## Step 2: Open in Obsidian

### If You Don't Have Obsidian Yet:

1. Download: https://obsidian.md
2. Install (it's free for personal use)
3. Open the app

### Open Your KOS Vault:

1. **Open Obsidian**
2. Click **"Open folder as vault"**
3. Navigate to your `kos-basic` folder
4. Click **"Open"**
5. **Trust** the vault when prompted

✅ **You now have KOS open in Obsidian!**

---

## Step 3: Explore the Structure

You should see this folder structure on the left:

```
KOS-Basic/
├── HOME.md                    ← Start here!
├── 20_Frames/                 ← Your knowledge (empty, add here)
├── 99_Attachments/            ← Media files
├── templates/
│   └── core/                  ← 26 templates (16 v1.0 + 10 v2.0)
├── samples/                   ← Example frames
├── .kos/                      ← System folder
├── ARCHITECTURE.md
├── ECOSYSTEM.md
├── README.md
└── [Other docs]
```

---

## Step 4: View the Knowledge Graph

1. Click the **graph icon** (looks like connected nodes)
2. You'll see the structure of KOS
3. **Zoom in/out** with your mouse wheel
4. **Click nodes** to jump to frames

This visualization shows how knowledge connects!

---

## Step 5: Create Your First Frame

### Method 1: Using a Template

1. Go to folder: `templates/core/`
2. Right-click on `KF-ResearchNote.md` (or any template)
3. Select **"Duplicate"**
4. Move it to `20_Frames/`
5. Rename to something meaningful
6. Open and edit
7. Replace [Brackets] with your content

### Method 2: Manually

1. Right-click in `20_Frames/` folder
2. Select **"Create note"**
3. Type a name: `My-First-Frame.md`
4. Add content (see template examples)

### Method 3: Quick Add (Fastest)

Use Obsidian's quick add:
- Press **Ctrl+P** (Windows/Linux) or **Cmd+P** (Mac)
- Type "Create note"
- Select template from prompt
- Edit and save

---

## Step 6: Add Your First Content

### Minimal Example:

```markdown
---
kf-id: "KF-TEST01-202604110000"
kf-title: "My First Knowledge Frame"
kf-created: "2026-04-11"
kf-status: "draft"
kf-tags: ["#learning#kos#getting-started"]
---

# My First Knowledge Frame

This is my first frame in KOS v2.0!

## Key Idea

I'm learning how to use KOS to organize knowledge.

## What's Next

- [ ] Try more templates
- [ ] Learn about compounding effect
- [ ] Integrate with Claude

---
```

3. Save the file (Ctrl+S or Cmd+S)

✅ **You've created your first knowledge frame!**

---

## Step 7: Enable Useful Plugins

Obsidian plugins make KOS even better. **Free plugins** to enable:

### 1. Graph View (Already Installed)
- Shows how all your knowledge connects
- **Use**: Click graph icon to visualize relationships

### 2. Backlinks (Already Installed)
- Shows which notes reference the current note
- **Use**: Click "Backlinks" tab to see connections

### 3. Outline (Already Installed)
- Shows structure of current note
- **Use**: Click "Outline" to navigate within long notes

### 4. Daily Notes (Optional)
- For daily journal frames
- **Enable**: Settings → Core Plugins → Daily Notes

### 5. Templates (Optional)
- Makes duplicating templates easier
- **Enable**: Settings → Core Plugins → Templates

---

## Step 8: Customize Obsidian (Optional)

### Change Theme:
1. **Settings** → **Appearance**
2. Select a theme (try "Obsidian" or "Things")
3. Toggle **Dark Mode** if you prefer

### Add Custom CSS:
1. **Settings** → **Appearance**
2. Scroll to **CSS Snippets**
3. Click **Open snippets folder**
4. Create `kos-theme.css` with custom styles

### Organize Sidebar:
1. Right-click files in left sidebar
2. Reorder, collapse, and arrange
3. Keep most-used items visible

---

## Step 9: Link Notes Together

One of KOS's superpowers is linking:

### Create a Link:

Type: `[[Other Frame Name]]`

Example in your note:
```markdown
This relates to [[My-Other-Frame]]

Also see [[templates/core/KF-ResearchNote]]
```

When you **hover** over a link, you see a preview!

### See All Connections:

In the **Graph View**, you see:
- Your frame (center)
- All frames it links to
- All frames that link to it
- The network of knowledge

---

## Step 10: Keyboard Shortcuts (Useful)

| Action | Windows/Linux | Mac |
|--------|---------------|-----|
| Quick open/create | Ctrl+P | Cmd+P |
| Search all notes | Ctrl+Shift+F | Cmd+Shift+F |
| Open graph view | Ctrl+G | Cmd+G |
| Toggle preview | Ctrl+Shift+V | Cmd+Shift+V |
| Save note | Ctrl+S | Cmd+S |
| Create new note | Ctrl+Alt+N | Cmd+Option+N |

---

## Troubleshooting

### "I can't find the folder"
- Make sure you're looking in the right place
- Use File Explorer/Finder to locate it
- Copy the full path if needed

### "Obsidian won't open the vault"
- Make sure it's a valid folder with `.md` files
- Try opening a different folder first
- Restart Obsidian

### "Links aren't working"
- Make sure the filename is spelled exactly right (case-sensitive on Mac/Linux)
- Use full path if in subfolder: `[[templates/core/KF-ResearchNote]]`

### "Where are my changes saved?"
- **Automatically!** Obsidian saves as you type
- Files are in your vault folder (on your computer)
- Never cloud storage unless you set it up

---

## Next Steps

✅ **Now you can**:
- Create and edit knowledge frames
- Visualize connections in graph view
- Link ideas together
- Use templates
- Organize knowledge locally

🚀 **Next: Learn how to use with Claude**

Go to: `CLAUDE-INTEGRATION-GUIDE.md`

---

## Tips & Best Practices

### 1. Regular Backup
```bash
# Backup your vault periodically
cp -r my-kos my-kos-backup-[DATE]
```

### 2. Use Consistent Tags
Once you pick tags, use them consistently:
- `#domain#category#specific`
- Example: `#technology#AI#compounding`

### 3. Link to Related Ideas
Don't leave frames isolated:
- Link to similar frames
- Reference in multiple places
- Build a network

### 4. Review Regularly
- Go back to old frames
- Update with new insights
- See how your thinking evolved

### 5. Don't Overthink It
- Start simple
- Add complexity later
- KOS grows with you

---

**Status**: You're ready to use KOS!  
**Next**: Integrate with Claude for AI processing
