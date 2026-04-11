const pptxgen = require("pptxgenjs");

let pres = new pptxgen();
pres.layout = 'LAYOUT_16x9';
pres.author = 'Sudhanshu Singh';
pres.title = 'Knowledge Operating System - Pitch Deck';

// Color palette: indigo, cyan, teal, amber
const colors = {
  indigo: "4F46E5",
  cyan: "06B6D4",
  teal: "10B981",
  amber: "F59E0B",
  dark: "1a1a2e",
  white: "FFFFFF",
  light: "f8fafc",
  muted: "64748b"
};

const accent = (color) => ({
  x: 0, y: 0, w: 0.08, h: 5.625,
  fill: { color: color },
  line: { type: "none" }
});

const makeShadow = () => ({
  type: "outer",
  color: "000000",
  blur: 8,
  offset: 3,
  angle: 135,
  opacity: 0.15
});

// ===== SLIDE 1: Title Slide =====
let slide1 = pres.addSlide();
slide1.background = { color: colors.dark };
slide1.addShape(pres.shapes.RECTANGLE, accent(colors.cyan));

slide1.addText("Knowledge Operating System", {
  x: 0.5, y: 1.5, w: 9, h: 0.8,
  fontSize: 54, bold: true, color: colors.white,
  fontFace: "Calibri", align: "left", margin: 0
});

slide1.addText("A blockchain-inspired, portable, AI-ready knowledge economy", {
  x: 0.5, y: 2.4, w: 9, h: 0.6,
  fontSize: 24, color: colors.cyan,
  fontFace: "Calibri", align: "left", margin: 0
});

slide1.addText([
  { text: "Free to use  •  Open source  •  Phase 1 Live", options: { breakLine: false } }
], {
  x: 0.5, y: 3.2, w: 9, h: 0.4,
  fontSize: 14, color: colors.muted,
  fontFace: "Calibri", align: "left", margin: 0
});

// ===== SLIDE 2: The Problem =====
let slide2 = pres.addSlide();
slide2.background = { color: colors.white };
slide2.addShape(pres.shapes.RECTANGLE, accent(colors.indigo));

slide2.addText("The Problem", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

const problemY = 1.2;
const problemItemHeight = 0.85;
const problemItems = [
  { icon: "📦", title: "Knowledge is trapped", desc: "Obsidian, Notion, Roam are containers. No economy." },
  { icon: "👤", title: "Creators don't earn", desc: "Teachers, consultants, researchers build value but capture none." },
  { icon: "🔗", title: "Knowledge isn't portable", desc: "Lock-in to platforms. No easy way to port your graph." },
  { icon: "❌", title: "No structure for scale", desc: "As orgs grow, unstructured notes become chaos." }
];

problemItems.forEach((item, i) => {
  const y = problemY + (i * problemItemHeight);

  // Icon circle
  slide2.addShape(pres.shapes.OVAL, {
    x: 0.7, y: y + 0.05, w: 0.5, h: 0.5,
    fill: { color: colors.indigo }, line: { type: "none" }
  });
  slide2.addText(item.icon, {
    x: 0.7, y: y + 0.05, w: 0.5, h: 0.5,
    fontSize: 24, align: "center", valign: "middle"
  });

  // Text
  slide2.addText(item.title, {
    x: 1.4, y: y + 0.05, w: 8, h: 0.3,
    fontSize: 14, bold: true, color: colors.dark,
    fontFace: "Calibri", margin: 0
  });
  slide2.addText(item.desc, {
    x: 1.4, y: y + 0.35, w: 8, h: 0.4,
    fontSize: 11, color: colors.muted,
    fontFace: "Calibri", margin: 0
  });
});

// ===== SLIDE 3: What is KOS? =====
let slide3 = pres.addSlide();
slide3.background = { color: colors.light };
slide3.addShape(pres.shapes.RECTANGLE, accent(colors.cyan));

slide3.addText("What is KOS?", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

slide3.addText("Five-Layer Architecture", {
  x: 0.5, y: 1.1, w: 4.5, h: 0.4,
  fontSize: 18, bold: true, color: colors.indigo,
  fontFace: "Calibri", margin: 0
});

const layers = [
  { name: "Layer 5: Intelligence", desc: "AI agents, RAG, process mining", color: colors.indigo },
  { name: "Layer 4: Interface", desc: "Obsidian, web, app, private cloud", color: colors.cyan },
  { name: "Layer 3: Graph", desc: "Prerequisite DAG, knowledge network", color: colors.teal },
  { name: "Layer 2: Identity", desc: "kf-id, kf-hash, author credentials", color: colors.amber },
  { name: "Layer 1: Content", desc: "Knowledge Frames (YAML + markdown)", color: "10b981" }
];

let layerY = 1.6;
layers.forEach((layer, i) => {
  const h = 0.65;
  slide3.addShape(pres.shapes.RECTANGLE, {
    x: 0.5, y: layerY, w: 4.5, h: h,
    fill: { color: layer.color }, line: { type: "none" },
    shadow: makeShadow()
  });

  slide3.addText(layer.name, {
    x: 0.6, y: layerY + 0.05, w: 4.3, h: 0.25,
    fontSize: 11, bold: true, color: colors.white,
    fontFace: "Calibri", margin: 0
  });

  slide3.addText(layer.desc, {
    x: 0.6, y: layerY + 0.3, w: 4.3, h: 0.3,
    fontSize: 9, color: colors.white,
    fontFace: "Calibri", margin: 0
  });

  layerY += h + 0.08;
});

slide3.addText("Blockchain-inspired: hash-anchored, content-addressed, immutable on publish.", {
  x: 5.3, y: 1.75, w: 4.0, h: 3.5,
  fontSize: 12, color: colors.dark, bold: false,
  fontFace: "Calibri", margin: 0,
  valign: "top", wrap: true
});

// ===== SLIDE 4: For Learners =====
let slide4 = pres.addSlide();
slide4.background = { color: colors.white };
slide4.addShape(pres.shapes.RECTANGLE, accent(colors.teal));

slide4.addText("For Learners", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

const learnerBenefits = [
  { title: "Structured Learning Paths", desc: "Prerequisite-aware progression from foundations to expert level" },
  { title: "Hash-Anchored Credentials", desc: "Verifiable, portable certifications anchored to exact frame content" },
  { title: "AI Tutor (Phase 3)", desc: "Personalized learning powered by KOS graph structure" },
  { title: "Local-First, Offline", desc: "Download the vault, learn anywhere, sync later" }
];

let benefitY = 1.3;
learnerBenefits.forEach((b) => {
  slide4.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 0.7, y: benefitY, w: 8.6, h: 0.75,
    fill: { color: colors.light }, line: { color: colors.teal, width: 2 },
    rectRadius: 0.08
  });

  slide4.addText(b.title, {
    x: 0.95, y: benefitY + 0.08, w: 8.1, h: 0.25,
    fontSize: 13, bold: true, color: colors.dark,
    fontFace: "Calibri", margin: 0
  });

  slide4.addText(b.desc, {
    x: 0.95, y: benefitY + 0.35, w: 8.1, h: 0.3,
    fontSize: 10, color: colors.muted,
    fontFace: "Calibri", margin: 0
  });

  benefitY += 0.95;
});

// ===== SLIDE 5: For Creators =====
let slide5 = pres.addSlide();
slide5.background = { color: colors.light };
slide5.addShape(pres.shapes.RECTANGLE, accent(colors.amber));

slide5.addText("For Creators", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

slide5.addText("BUY · SELL · SHARE Economy", {
  x: 0.5, y: 1.1, w: 9, h: 0.4,
  fontSize: 18, bold: true, color: colors.amber,
  fontFace: "Calibri", margin: 0
});

const commerceModes = [
  { emoji: "🛒", title: "BUY", desc: "One-time purchases for frames, bundles, paths" },
  { emoji: "🏪", title: "SELL", desc: "Creator marketplace. 70% revenue share." },
  { emoji: "🔗", title: "SHARE", desc: "Free distribution to build audience & reputation" }
];

let commerceX = 0.65;
commerceModes.forEach((mode) => {
  slide5.addShape(pres.shapes.RECTANGLE, {
    x: commerceX, y: 1.7, w: 2.85, h: 3.3,
    fill: { color: colors.white }, line: { color: colors.light, width: 2 },
    shadow: makeShadow()
  });

  slide5.addText(mode.emoji, {
    x: commerceX + 0.2, y: 1.88, w: 2.45, h: 0.65,
    fontSize: 48, align: "center", valign: "middle"
  });

  slide5.addText(mode.title, {
    x: commerceX + 0.15, y: 2.65, w: 2.55, h: 0.35,
    fontSize: 16, bold: true, color: colors.dark,
    fontFace: "Calibri", align: "center", margin: 0
  });

  slide5.addText(mode.desc, {
    x: commerceX + 0.15, y: 3.08, w: 2.55, h: 1.8,
    fontSize: 10, color: colors.muted,
    fontFace: "Calibri", align: "center", valign: "top", margin: 0, wrap: true
  });

  commerceX += 3.15;
});

// ===== SLIDE 6: For Social Creators =====
let slide6 = pres.addSlide();
slide6.background = { color: colors.white };
slide6.addShape(pres.shapes.RECTANGLE, accent(colors.indigo));

slide6.addText("For Social Creators", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

slide6.addText("YouTube · Twitter · LinkedIn · Instagram · TikTok · Podcasts", {
  x: 0.5, y: 1.1, w: 9, h: 0.4,
  fontSize: 14, color: colors.indigo,
  fontFace: "Calibri", margin: 0
});

const socialFlows = [
  { step: "1", title: "Post Content", desc: "Share frames on your platform with links" },
  { step: "2", title: "Drive Traffic", desc: "Followers click → KOS vault, read structured notes" },
  { step: "3", title: "Convert", desc: "Free content builds audience, premium unlocks revenue" },
  { step: "4", title: "Earn", desc: "Creator subscription = recurring revenue from followers" }
];

let flowY = 1.7;
socialFlows.forEach((flow) => {
  // Step circle
  slide6.addShape(pres.shapes.OVAL, {
    x: 0.7, y: flowY - 0.05, w: 0.45, h: 0.45,
    fill: { color: colors.indigo }, line: { type: "none" }
  });

  slide6.addText(flow.step, {
    x: 0.7, y: flowY - 0.05, w: 0.45, h: 0.45,
    fontSize: 20, bold: true, color: colors.white,
    align: "center", valign: "middle"
  });

  // Content
  slide6.addText(flow.title, {
    x: 1.4, y: flowY - 0.02, w: 7.8, h: 0.25,
    fontSize: 13, bold: true, color: colors.dark,
    fontFace: "Calibri", margin: 0
  });

  slide6.addText(flow.desc, {
    x: 1.4, y: flowY + 0.25, w: 7.8, h: 0.35,
    fontSize: 10, color: colors.muted,
    fontFace: "Calibri", margin: 0
  });

  flowY += 0.9;
});

// ===== SLIDE 7: For Organizations =====
let slide7 = pres.addSlide();
slide7.background = { color: colors.light };
slide7.addShape(pres.shapes.RECTANGLE, accent(colors.cyan));

slide7.addText("For Organizations", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

const deploymentOptions = [
  { title: "Enterprise", features: ["Private vault", "SSO + custom domains", "Progress tracking", "Team analytics"] },
  { title: "GCC", features: ["Multi-geography sync", "Locale-specific content", "Talent benchmarking", "Cross-center knowledge"] },
  { title: "R&D Lab", features: ["Air-gapped deployment", "IP protection", "Patent timestamping", "Internal monetization"] }
];

let deployX = 0.7;
deploymentOptions.forEach((opt) => {
  slide7.addShape(pres.shapes.RECTANGLE, {
    x: deployX, y: 1.4, w: 2.9, h: 3.8,
    fill: { color: colors.white }, line: { color: "E2E8F0", width: 2 },
    shadow: makeShadow()
  });

  slide7.addText(opt.title, {
    x: deployX + 0.2, y: 1.6, w: 2.5, h: 0.4,
    fontSize: 14, bold: true, color: colors.dark,
    fontFace: "Calibri", align: "center", margin: 0
  });

  let featureY = 2.1;
  opt.features.forEach((feat) => {
    slide7.addText("✓ " + feat, {
      x: deployX + 0.2, y: featureY, w: 2.5, h: 0.35,
      fontSize: 9, color: colors.muted,
      fontFace: "Calibri", margin: 0
    });
    featureY += 0.4;
  });

  deployX += 3.15;
});

// ===== SLIDE 8: Network Effects =====
let slide8 = pres.addSlide();
slide8.background = { color: colors.white };
slide8.addShape(pres.shapes.RECTANGLE, accent(colors.teal));

slide8.addText("Network Effects: 5 Flywheels", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

const flywheels = [
  { icon: "📚", title: "Content Depth Loop", desc: "More frames → richer DAG → more engagement" },
  { icon: "✅", title: "Validation Trust Loop", desc: "More validators → epistemic quality → institutional confidence" },
  { icon: "🤖", title: "Agent Utility Loop", desc: "AI adoption → better answers → more adoption" },
  { icon: "🌉", title: "Cross-Domain Bridges", desc: "n domains → n(n-1)/2 bridge points = combinatorial value" },
  { icon: "🔗", title: "Portability Flywheel", desc: "Frictionless exit = network growth (no lock-in)" }
];

let flywheelY = 1.3;
flywheels.forEach((fw) => {
  slide8.addText(fw.icon, {
    x: 0.85, y: flywheelY - 0.05, w: 0.4, h: 0.4,
    fontSize: 18, align: "center", valign: "middle"
  });

  slide8.addText(fw.title, {
    x: 1.35, y: flywheelY - 0.02, w: 8.0, h: 0.28,
    fontSize: 12, bold: true, color: colors.dark,
    fontFace: "Calibri", margin: 0
  });

  slide8.addText(fw.desc, {
    x: 1.35, y: flywheelY + 0.3, w: 8.0, h: 0.35,
    fontSize: 10, color: colors.muted,
    fontFace: "Calibri", margin: 0
  });

  flywheelY += 0.78;
});

// ===== SLIDE 9: Phase Roadmap =====
let slide9 = pres.addSlide();
slide9.background = { color: colors.light };
slide9.addShape(pres.shapes.RECTANGLE, accent(colors.indigo));

slide9.addText("Phase Roadmap", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

const phases = [
  { name: "Phase 1", time: "Now", desc: "Obsidian + GitHub", color: colors.indigo },
  { name: "Phase 2", time: "6-18 mo", desc: "Author Economy + Web", color: colors.cyan },
  { name: "Phase 3", time: "18-36 mo", desc: "Enterprise + App", color: colors.teal },
  { name: "Phase 4", time: "36+ mo", desc: "Intelligence + Protocol", color: colors.amber },
  { name: "Phase 5", time: "Quantum", desc: "Post-Quantum Crypto + QML", color: "8b5cf6" }
];

let phaseX = 0.5;
phases.forEach((ph, idx) => {
  const w = 1.65;
  const spacing = 0.2;

  slide9.addShape(pres.shapes.RECTANGLE, {
    x: phaseX, y: 1.3, w: w, h: 0.5,
    fill: { color: ph.color }, line: { type: "none" }
  });

  slide9.addText([
    { text: ph.name + " ", options: { bold: true } },
    { text: ph.time, options: { italic: true, fontSize: 8 } }
  ], {
    x: phaseX + 0.08, y: 1.35, w: w - 0.16, h: 0.4,
    fontSize: 9, color: colors.white,
    fontFace: "Calibri", align: "center", valign: "middle", margin: 0
  });

  slide9.addText(ph.desc, {
    x: phaseX + 0.08, y: 1.95, w: w - 0.16, h: 2.3,
    fontSize: 8, color: colors.muted,
    fontFace: "Calibri", align: "center", valign: "top", margin: 0, wrap: true
  });

  // Arrow between phases
  if (idx < phases.length - 1) {
    slide9.addShape(pres.shapes.RECTANGLE, {
      x: phaseX + w + 0.04, y: 1.52, w: 0.2, h: 0.06,
      fill: { color: colors.muted }, line: { type: "none" }
    });
  }

  phaseX += w + spacing;
});

// ===== SLIDE 10: How to Get Started =====
let slide10 = pres.addSlide();
slide10.background = { color: colors.white };
slide10.addShape(pres.shapes.RECTANGLE, accent(colors.amber));

slide10.addText("How to Get Started", {
  x: 0.5, y: 0.4, w: 9, h: 0.6,
  fontSize: 44, bold: true, color: colors.dark,
  fontFace: "Calibri", align: "left", margin: 0
});

const steps = [
  { num: 1, action: "Download from GitHub", link: "github.com/[your-repo]" },
  { num: 2, action: "Unzip into Obsidian vault" },
  { num: 3, action: "Open KOS-Vault folder" },
  { num: 4, action: "Start with MOC-BusinessAnalytics.md" },
  { num: 5, action: "Create & contribute frames" }
];

let stepY = 1.3;
steps.forEach((step) => {
  const boxH = 0.65;

  slide10.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: 0.7, y: stepY, w: 8.6, h: boxH,
    fill: { color: colors.light }, line: { type: "none" },
    rectRadius: 0.08
  });

  // Number circle
  slide10.addShape(pres.shapes.OVAL, {
    x: 0.9, y: stepY + 0.07, w: 0.51, h: 0.51,
    fill: { color: colors.amber }, line: { type: "none" }
  });

  slide10.addText(String(step.num), {
    x: 0.9, y: stepY + 0.07, w: 0.51, h: 0.51,
    fontSize: 22, bold: true, color: colors.white,
    align: "center", valign: "middle", fontFace: "Calibri", margin: 0
  });

  slide10.addText(step.action, {
    x: 1.6, y: stepY + 0.1, w: 7.3, h: 0.3,
    fontSize: 13, bold: true, color: colors.dark,
    fontFace: "Calibri", margin: 0
  });

  if (step.link) {
    slide10.addText(step.link, {
      x: 1.6, y: stepY + 0.4, w: 7.3, h: 0.2,
      fontSize: 10, color: colors.indigo, italic: true,
      fontFace: "Calibri", margin: 0
    });
  }

  stepY += 0.85;
});

// ===== SLIDE 11: Call to Action =====
let slide11 = pres.addSlide();
slide11.background = { color: colors.dark };
slide11.addShape(pres.shapes.RECTANGLE, accent(colors.cyan));

slide11.addText("Join the Knowledge Economy", {
  x: 0.5, y: 1.2, w: 9, h: 0.8,
  fontSize: 52, bold: true, color: colors.white,
  fontFace: "Calibri", align: "left", margin: 0
});

slide11.addText([
  { text: "Contribute frames  •  Build domains  •  Earn revenue  •  Own your knowledge", options: { breakLine: false } }
], {
  x: 0.5, y: 2.2, w: 9, h: 0.5,
  fontSize: 18, color: colors.cyan,
  fontFace: "Calibri", align: "left", margin: 0
});

const ctaButtons = [
  { text: "📌 GitHub", url: "github.com/[your-repo]" },
  { text: "📧 Email", url: "contact@kos.org" },
  { text: "🌐 Website", url: "kos.org" }
];

let ctaX = 0.7;
ctaButtons.forEach((btn) => {
  slide11.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x: ctaX, y: 3.2, w: 2.8, h: 0.7,
    fill: { color: colors.white }, line: { type: "none" },
    rectRadius: 0.08
  });

  slide11.addText(btn.text, {
    x: ctaX + 0.2, y: 3.3, w: 2.4, h: 0.5,
    fontSize: 13, bold: true, color: colors.dark,
    fontFace: "Calibri", align: "center", valign: "middle", margin: 0
  });

  ctaX += 3.1;
});

slide11.addText("The Knowledge Frame outlives any platform. Build with us.", {
  x: 0.5, y: 4.7, w: 9, h: 0.6,
  fontSize: 12, color: colors.muted, italic: true,
  fontFace: "Calibri", align: "center", margin: 0
});

// Save
pres.writeFile({ fileName: "KOS-Pitch-Deck.pptx" });
console.log("✅ KOS Pitch Deck created: KOS-Pitch-Deck.pptx");
