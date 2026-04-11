---
kf-id: KF-TSbk06-1003270006
kf-hash: null
kf-version: 1.0.0
kf-parent-id: null
kf-chain: []
kf-template: task
kf-template-version: 1.0.0
kf-title: 'Task: Set Up Automated Git-Based Vault Backup'
kf-created: '2026-03-27T00:00:00Z'
kf-published: null
kf-author: sudhanshu
kf-status: in-progress
kf-visibility: public
kf-domain: operations
kf-category: devops
kf-tags:
- '#infrastructure'
- '#backup'
- '#automation'
- '#operational'
kf-links: []
kf-references:
- '[[S01-ResearchNote-BlockchainKnowledge]]'
- '[[S03-DecisionLog-ObsidianFrontend]]'
- '[[S04-MeetingMinutes-ArchitectureReview]]'
kf-rating: null
kf-summary: Implementation of automated daily git-based backup system for KOS vaults with cryptographic verification, recovery procedures, and backup integrity validation. Ensures provenance chain preservation
  across all deployments.
---

> [!info] Task Overview
> **Owner**: Marcus Webb
> **Priority**: 🔴 Critical
> **Status**: In Progress (Est. completion: 2026-04-07)
> **Related Architecture**: [[S04-MeetingMinutes-ArchitectureReview]] (hash mechanism design, git pre-commit hooks)
> **Deployment**: Used in [[S02-ProjectBrief-HealthcareKnowledgeBase]] (healthcare backup requirements)

---

## Task Summary

Implement automated, encrypted backup system for KOS vaults using git as the canonical backup store. This task ensures that:

1. **Immutability**: Every frame committed to git preserves its content hash; tampering is detected
2. **Point-in-Time Recovery**: Any version of any frame recoverable from git history
3. **Decentralization**: Multiple backup copies (local, remote, air-gapped) reduce single-point-of-failure risk
4. **Compliance**: Audit trail of all changes (who, what, when) satisfies healthcare/legal documentation requirements

---

## Sub-Tasks Breakdown

### Sub-Task 1: Configure Git Repository & Pre-Commit Hooks ⏳ IN PROGRESS
**Owner**: Marcus Webb | **Effort**: 4 hours | **Due**: 2026-03-31 | **Status**: Started

**Deliverables**:
- Initialize git repository for vault (if not already done)
- Create `.git/hooks/pre-commit` script that:
  - Computes SHA-256 hash of each modified markdown file
  - Updates `content-hash:` field in YAML frontmatter
  - Verifies schema compliance (all 15 mandatory fields present)
  - Aborts commit if validation fails
  - Generates human-readable commit message: "Update: [5 frame titles]"

**Pre-Commit Hook Script** (bash):
```bash
#!/bin/bash
# .git/hooks/pre-commit
# Validates frames and computes content hashes before commit

set -e
VAULT_DIR=$(git rev-parse --show-toplevel)
FAILED=0

for file in $(git diff --cached --name-only | grep "\.md$"); do
  FILEPATH="$VAULT_DIR/$file"

  # 1. Compute content hash (excluding YAML frontmatter)
  CONTENT=$(sed '1,/^---$/d' "$FILEPATH")
  HASH=$(echo "$CONTENT" | sha256sum | awk '{print $1}')

  # 2. Update YAML with hash
  TEMP=$(mktemp)
  sed "s/^content-hash: .*/content-hash: $HASH/" "$FILEPATH" > "$TEMP"
  mv "$TEMP" "$FILEPATH"
  git add "$FILEPATH"

  # 3. Validate required YAML fields
  for field in "title" "type" "kf-id" "author" "created" "status"; do
    if ! grep -q "^$field:" "$FILEPATH"; then
      echo "❌ VALIDATION FAILED: $file missing required field '$field'"
      FAILED=1
    fi
  done
done

if [ $FAILED -eq 1 ]; then
  echo "❌ Commit aborted due to validation errors"
  exit 1
fi

echo "✅ Pre-commit validation passed"
exit 0
```

**Test Plan**:
- Create test frame without required field; verify pre-commit rejects it
- Modify frame content; verify hash updates automatically
- Commit 3 test frames; verify git log shows clean history with hashes

---

### Sub-Task 2: Implement Automated Daily Backup Cron Job ⏳ IN PROGRESS
**Owner**: Marcus Webb | **Effort**: 4 hours | **Due**: 2026-04-01 | **Status**: Not Started

**Deliverables**:
- Create cron script: `/usr/local/bin/backup-kos-vault.sh`
- Schedule: Daily at 02:00 UTC (low-traffic window)
- Actions:
  - Pull latest changes (if vault synced across devices)
  - Run `git status` to check for uncommitted changes
  - If uncommitted changes exist, prompt user (don't auto-commit user changes)
  - Push to remote backup repository
  - Log completion with timestamp

**Backup Cron Script**:
```bash
#!/bin/bash
# /usr/local/bin/backup-kos-vault.sh
# Automated daily backup of KOS vault

VAULT_DIR="$HOME/Vaults/KOS-Vault"
BACKUP_LOG="/var/log/kos-backup.log"
REMOTE="backup-server:kos-vault.git"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

echo "[$TIMESTAMP] Starting KOS vault backup..." >> "$BACKUP_LOG"

cd "$VAULT_DIR" || exit 1

# Check for uncommitted changes
if ! git diff --quiet; then
  echo "[$TIMESTAMP] WARNING: Uncommitted changes detected. Skipping backup." >> "$BACKUP_LOG"
  exit 0
fi

# Push to backup remote
if git push origin main >> "$BACKUP_LOG" 2>&1; then
  echo "[$TIMESTAMP] ✅ Backup successful" >> "$BACKUP_LOG"
  exit 0
else
  echo "[$TIMESTAMP] ❌ Backup FAILED" >> "$BACKUP_LOG"
  # Optional: send alert to admin
  exit 1
fi
```

**Crontab Entry**:
```bash
0 2 * * * /usr/local/bin/backup-kos-vault.sh
```

**Verification**:
- Check `/var/log/kos-backup.log` shows successful push daily
- Manually pull from backup remote; verify frames are intact

---

### Sub-Task 3: Set Up Remote Backup Repository & Encryption ⏳ IN PROGRESS
**Owner**: Marcus Webb | **Effort**: 6 hours | **Due**: 2026-04-03 | **Status**: Not Started

**Deliverables**:
- Create bare git repository on backup server (e.g., GitHub private repo, self-hosted Gitea, or AWS S3+git)
- Configure git-crypt for encrypted transport (optional but recommended for healthcare/legal)
- Set up SSH keys for automated auth (no password prompts)
- Document repository access (who has read/write permissions)

**Git-Crypt Setup** (if using encryption):
```bash
cd /path/to/vault
git-crypt init
echo "*.md filter=crypt diff=crypt" > .gitattributes
git-crypt add-gpg-user USER_ID
git add .gitattributes
git commit -m "Enable git-crypt"
```

**SSH Key Setup**:
```bash
ssh-keygen -t ed25519 -f ~/.ssh/kos-backup -N ""
# Copy ~/.ssh/kos-backup.pub to backup server authorized_keys
git remote add backup ssh://backup-server/kos-vault.git
git push -u backup main
```

**Verification**:
- Manual push/pull from backup remote succeeds
- Encrypted transport confirmed (SSH fingerprint matches)
- Backup server has redundant storage (RAID-1, snapshots, or multi-copy)

---

### Sub-Task 4: Document Recovery Procedures & Test Recovery ⏳ IN PROGRESS
**Owner**: Marcus Webb | **Effort**: 5 hours | **Due**: 2026-04-05 | **Status**: Not Started

**Deliverables**:
- Create **Recovery Playbook** frame in vault: 04-System/RecoveryProcedures.md
- Document 3 recovery scenarios:
  1. **Recent local changes lost**: `git checkout HEAD -- .` recovers
  2. **Entire vault corrupted**: Clone fresh copy from backup remote
  3. **Specific frame accidentally deleted**: `git log --all -- S02-Project*.md` finds version; `git show <hash>:path/to/file > restored.md`
- Run full recovery test on test vault
- Time each recovery; document recovery time SLA

**Recovery Playbook Structure**:

```markdown
## Scenario 1: Restore Recent Changes (< 1 hour)
Problem: User accidentally deleted important frame
Solution:
1. cd ~/Vaults/KOS-Vault
2. git status (shows deleted files)
3. git checkout HEAD -- . (restores all deleted files)
4. Verify: ls -la S02-Project*.md
Expected time: < 5 minutes

## Scenario 2: Full Vault Recovery (vault corrupted)
Problem: Local vault corrupted; must restore from backup
Solution:
1. cd ~ && mv KOS-Vault KOS-Vault-corrupted
2. git clone backup-server:kos-vault.git KOS-Vault
3. cd KOS-Vault && git log --oneline (verify history intact)
4. Obsidian: reload vault (Cmd+P → Reload)
Expected time: < 15 minutes

## Scenario 3: Recover Deleted Frame
Problem: Frame S01-Research*.md was deleted 3 days ago; need to recover
Solution:
1. git log --all --full-history -- "*S01-Research*.md"
2. Find commit hash: abc123def
3. git show abc123def:path/to/S01-Research.md > S01-Research-recovered.md
4. Review content; restore to vault if correct
Expected time: < 10 minutes
```

**Recovery Test Checklist**:
- ✅ Scenario 1 test: delete 5 frames, recover all
- ✅ Scenario 2 test: clone fresh from backup, verify frame count matches
- ✅ Scenario 3 test: restore specific deleted frame, verify content integrity
- ✅ Performance: document actual recovery time for each scenario

---

### Sub-Task 5: Create Backup Verification Checklist & Monitoring ⏳ IN PROGRESS
**Owner**: Marcus Webb | **Effort**: 5 hours | **Due**: 2026-04-07 | **Status**: Not Started

**Deliverables**:
- Create **Backup Verification Checklist** (task frame for weekly verification)
- Create **Backup Monitoring Dashboard** (queries in Dataview for backup health)
- Set up alerts if backup hasn't run in 36+ hours

**Weekly Verification Checklist**:
```markdown
## Backup Verification Checklist (Weekly)
Perform every Monday morning:

- [ ] Check backup log: tail -20 /var/log/kos-backup.log
- [ ] Last backup timestamp < 24 hours old?
- [ ] No errors in log (grep ERROR)?
- [ ] Manual verification: git pull from backup remote
- [ ] Verify latest frame: git show HEAD:S06-Task-* | head -5
- [ ] Check disk space on backup server (>50% free?)
- [ ] Test SSH key works: ssh backup-server date

If ANY check fails, escalate to lead architect immediately.
```

**Backup Health Dataview Query**:
```dataview
TABLE status, last-modified, version
FROM "06-Tasks"
WHERE file.name = "HealthcareKnowledgeBase*"
AND last-modified < date(now) - dur(7d)
```

**Alert Configuration**:
```bash
# /etc/cron.d/kos-backup-alert
# Alert if backup hasn't run in 36 hours
0 14 * * * [ $(find /var/log/kos-backup.log -mtime -1.5) ] || mail -s "KOS backup overdue" admin@example.com
```

---

## Verification Checklist

**Before Deployment**:
- ✅ All 5 sub-tasks completed and tested
- ✅ Recovery procedures documented and validated
- ✅ Backup encryption verified (git-crypt or SSH)
- ✅ Pre-commit hooks working on all developer machines
- ✅ Cron jobs running and logging correctly

**Post-Deployment** (Week 1):
- ✅ Automated backups running daily (check logs)
- ✅ Manual recovery test completed (all scenarios pass)
- ✅ Backup server redundancy verified (replication/RAID working)
- ✅ Team trained on recovery procedures
- ✅ On-call escalation documented

---

## Success Criteria

| Criterion | Target | Verification |
|-----------|--------|--------------|
| **Backup Frequency** | Daily at 02:00 UTC | Check log for 7 consecutive successes |
| **Recovery Time Objective (RTO)** | < 15 minutes for full vault | Timed recovery test |
| **Recovery Point Objective (RPO)** | < 24 hours of data loss | Backup runs daily; max loss = 1 day |
| **Data Integrity** | 100% frame content hash matches | Verify hashes on remote match local |
| **Encryption** | All transport encrypted | SSH/TLS verified; no plaintext git://  |
| **Redundancy** | 3+ backup copies (local, remote, archive) | Document storage locations |

---

## Connected Frames

| Frame ID | Title | Relationship |
|----------|-------|--------------|
| [[S01-ResearchNote-BlockchainKnowledge]] | Blockchain & provenance | Backup preserves immutable hash chain |
| [[S04-MeetingMinutes-ArchitectureReview]] | Architecture decisions | Git hooks enable hash verification (Decision 3) |
| [[S03-DecisionLog-ObsidianFrontend]] | Obsidian selection | Vault structure assumption for backup |
| [[S02-ProjectBrief-HealthcareKnowledgeBase]] | Healthcare deployment | Backup critical for clinical compliance |

---

> [!tip] How to Extend This Task
> - **Add disaster recovery testing**: Monthly "backup restoration drill" (team member restores vault from backup)
> - **Implement cross-site backup**: Multiple geographic backup locations reduce catastrophic failure risk
> - **Build backup analytics**: Track backup size over time; alert if growth is anomalous (indicates runaway data)
> - **Automate backup compliance reporting**: Generate monthly audit report (backup success rate, recovery tests passed)
> - **Integrate with vault sync**: If using Obsidian Sync, coordinate with git backup to avoid conflicts
> - **Add incremental snapshots**: Full backup weekly + daily incremental snapshots for faster recovery
