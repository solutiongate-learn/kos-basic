#!/bin/bash
# KOS GitHub Push - Ready to Deploy

echo "KOS v2.1 - Ready for GitHub Launch"
echo "=================================="
echo ""

# Check structure
echo "✓ Checking folder structure..."
ls -d guides docs examples science templates 2>/dev/null && echo "  All folders present" || echo "  ERROR: Missing folder"

# Count files
echo ""
echo "✓ File inventory:"
echo "  Guides: $(ls guides/*.md 2>/dev/null | wc -l)"
echo "  Docs: $(ls docs/*.md 2>/dev/null | wc -l)"
echo "  Templates (core): $(ls templates/v2.0-core/*.md 2>/dev/null | wc -l)"
echo "  Templates (federation): $(ls templates/v2.1-federation/*.md 2>/dev/null | wc -l)"
echo "  Examples: $(find examples -name "*.md" 2>/dev/null | wc -l)"

# Check root files
echo ""
echo "✓ Root files:"
[ -f README.md ] && echo "  ✓ README.md" || echo "  ✗ README.md MISSING"
[ -f LICENSE.md ] && echo "  ✓ LICENSE.md" || echo "  ✗ LICENSE.md MISSING"
[ -f CONTRIBUTING.md ] && echo "  ✓ CONTRIBUTING.md" || echo "  ✗ CONTRIBUTING.md MISSING"
[ -f 00-START-HERE.md ] && echo "  ✓ 00-START-HERE.md" || echo "  ✗ 00-START-HERE.md MISSING"

echo ""
echo "=================================="
echo "Ready for GitHub!"
echo ""
echo "Next steps:"
echo "  git init"
echo "  git add ."
echo "  git commit -m 'Initial commit: KOS v2.1.0 production ready'"
echo "  git remote add origin https://github.com/[user]/kos.git"
echo "  git branch -M main"
echo "  git push -u origin main"
