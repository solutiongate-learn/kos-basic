# KOS v2.0: Implementation & Quick Start Guide

**Target Audience**: Developers building KOS v2.0  
**Last Updated**: April 11, 2026

---

## Part 1: Obsidian Vault Setup

### Step 1: Create Base Vault Structure

```bash
mkdir -p kos-vault
cd kos-vault

# Create directory structure
mkdir -p 00-System/{config,schemas,templates}
mkdir -p 01-Sources/{papers,videos,interviews,documents}
mkdir -p 02-Processing/{extracted-concepts,transcripts,summaries,cross-references}
mkdir -p 03-Knowledge-Graph/{entities,relationships,topics,.kos-integrity}
mkdir -p 04-Views/{dashboards,filtered-views,export-templates}

# Initialize git for version control
git init
echo ".obsidian/" >> .gitignore
echo ".kos-temp/" >> .gitignore
```

### Step 2: Create System Configuration Files

**00-System/kos-config.yaml**:
```yaml
vault:
  name: "KOS Knowledge Base"
  version: "2.0"
  created: "2026-04-11T00:00:00Z"
  owner: "Your Name"
  domain: "academia"  # academia, personal, enterprise

integrity:
  algorithm: "sha256"
  merkle_tree_enabled: true
  verification_interval: "daily"
  auto_hash_on_save: true

ai_processing:
  enabled: true
  default_model: "claude-opus-4-6"
  vector_embedding_model: "text-embedding-3-small"
  auto_extract_concepts: true
  
storage:
  local_only: true  # Set to false for cloud sync
  backup_enabled: true
  backup_location: "./backups"

agents:
  enabled: true
  auto_relationship_detection: true
  knowledge_graph_maintenance: "daily"
```

**00-System/schema.md**:
```markdown
# KOS v2.0 Knowledge Node Schema

## Entity Node Template
```yaml
---
type: "entity"
entity_type: "concept|person|organization|document|dataset"
created: "YYYY-MM-DDTHH:MM:SSZ"
last_modified: "YYYY-MM-DDTHH:MM:SSZ"
content_hash: "sha256_hex_string"
parent_hash: "parent_node_hash"
merkle_proof: ["hash1", "hash2", ...]
tags: ["tag1", "tag2"]
aliases: ["alternate_name"]
version: 1
change_log:
  - timestamp: "YYYY-MM-DDTHH:MM:SSZ"
    change_type: "creation|edit|merge"
    description: "What changed"
    agent: "agent_name|user_name"
    hash: "content_hash_after_change"
relationships:
  - type: "connection_type"
    target: "target_node_path"
    strength: 0.8  # 0-1 confidence score
---
```

## Relationship Node Template
```yaml
---
type: "relationship"
source: "path/to/source_node"
target: "path/to/target_node"
relationship_type: "cites|references|similar_to|contradicts|builds_on"
strength: 0.85
discovered_by: "ai_agent|manual"
evidence: "Brief explanation of why this relationship exists"
created: "YYYY-MM-DDTHH:MM:SSZ"
---
```

## Document Node Template
```yaml
---
type: "document"
document_type: "paper|article|book|video|interview"
title: "Full Title"
authors: ["Author1", "Author2"]
year: 2026
source_url: "https://example.com"
content_hash: "sha256_hash"
summary_hash: "sha256_of_summary"
concepts_extracted: ["concept1", "concept2"]
created: "YYYY-MM-DDTHH:MM:SSZ"
---
```
```

---

## Part 2: Python Data Ingestion Pipeline

### Create Main Processing Module

**kos_processor.py**:
```python
import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
import anthropic
from dataclasses import dataclass

@dataclass
class KOSNode:
    """Represents a knowledge node in the KOS vault"""
    node_id: str
    node_type: str  # entity, relationship, document
    content: Dict
    content_hash: str
    parent_hash: Optional[str] = None
    created_at: str = None
    metadata: Dict = None
    
    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.utcnow().isoformat() + "Z"
        if not self.metadata:
            self.metadata = {}

class KOSIntegrityManager:
    """Manages blockchain-inspired integrity verification"""
    
    @staticmethod
    def calculate_hash(content: str, encoding: str = 'utf-8') -> str:
        """Calculate SHA-256 hash of content"""
        return hashlib.sha256(content.encode(encoding)).hexdigest()
    
    @staticmethod
    def calculate_node_hash(node: KOSNode) -> str:
        """Calculate hash for entire node"""
        node_string = json.dumps(node.content, sort_keys=True)
        return KOSIntegrityManager.calculate_hash(node_string)
    
    @staticmethod
    def build_merkle_tree(nodes: List[KOSNode]) -> Dict:
        """Build merkle tree from list of nodes"""
        if not nodes:
            return {}
        
        # Leaf level: hash each node
        leaves = [
            KOSIntegrityManager.calculate_node_hash(node) 
            for node in nodes
        ]
        
        # Build tree bottom-up
        while len(leaves) > 1:
            new_level = []
            for i in range(0, len(leaves), 2):
                left = leaves[i]
                right = leaves[i + 1] if i + 1 < len(leaves) else left
                parent = KOSIntegrityManager.calculate_hash(left + right)
                new_level.append(parent)
            leaves = new_level
        
        return {
            "root_hash": leaves[0] if leaves else None,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "node_count": len(nodes)
        }

class KOSProcessor:
    """Main pipeline for processing documents into KOS nodes"""
    
    def __init__(self, vault_path: str, api_key: str = None):
        self.vault_path = Path(vault_path)
        self.client = anthropic.Anthropic(api_key=api_key)
        self.integrity = KOSIntegrityManager()
        self.nodes: List[KOSNode] = []
    
    def process_paper(self, paper_path: str, domain: str = "academia") -> List[KOSNode]:
        """
        Process a research paper into KOS nodes
        
        Args:
            paper_path: Path to PDF or text file
            domain: academia, personal, or enterprise
            
        Returns:
            List of created KOSNode objects
        """
        # Read paper content
        with open(paper_path, 'r') as f:
            content = f.read()
        
        # Use Claude to extract key information
        extraction_prompt = f"""
        Analyze this {domain} document and extract:
        1. Main thesis/central argument
        2. Key concepts (5-10 main ideas)
        3. Methodologies or approaches used
        4. Key findings or conclusions
        5. Important entities (people, organizations, locations)
        6. Citations or referenced works
        
        Format response as JSON with these exact keys:
        - title
        - authors
        - year
        - thesis
        - key_concepts (array)
        - methodology
        - findings
        - entities (array with type and name)
        - citations (array)
        
        Document content:
        {content[:4000]}  # Limit to first 4000 chars for demo
        """
        
        response = self.client.messages.create(
            model="claude-opus-4-6",
            max_tokens=2000,
            messages=[{
                "role": "user",
                "content": extraction_prompt
            }]
        )
        
        extracted_data = json.loads(response.content[0].text)
        
        # Create document node
        doc_node = KOSNode(
            node_id=extracted_data['title'].lower().replace(' ', '_'),
            node_type='document',
            content={
                'title': extracted_data['title'],
                'authors': extracted_data.get('authors', []),
                'year': extracted_data.get('year'),
                'thesis': extracted_data['thesis'],
                'source_path': paper_path
            }
        )
        doc_node.content_hash = self.integrity.calculate_node_hash(doc_node)
        self.nodes.append(doc_node)
        
        # Create concept nodes for each key concept
        concept_nodes = []
        for concept in extracted_data.get('key_concepts', []):
            concept_node = KOSNode(
                node_id=f"concept_{concept.lower().replace(' ', '_')}",
                node_type='entity',
                content={
                    'type': 'concept',
                    'name': concept,
                    'source_document': doc_node.node_id
                },
                parent_hash=doc_node.content_hash
            )
            concept_node.content_hash = self.integrity.calculate_node_hash(concept_node)
            self.nodes.append(concept_node)
            concept_nodes.append(concept_node)
            
            # Create relationship from document to concept
            rel_node = KOSNode(
                node_id=f"rel_{doc_node.node_id}_contains_{concept_node.node_id}",
                node_type='relationship',
                content={
                    'type': 'relationship',
                    'source': doc_node.node_id,
                    'target': concept_node.node_id,
                    'relationship_type': 'contains',
                    'strength': 0.95
                }
            )
            rel_node.content_hash = self.integrity.calculate_node_hash(rel_node)
            self.nodes.append(rel_node)
        
        return [doc_node] + concept_nodes
    
    def save_to_vault(self, nodes: List[KOSNode]) -> None:
        """Save nodes to Obsidian vault as markdown files"""
        
        for node in nodes:
            if node.node_type == 'entity':
                save_dir = self.vault_path / "03-Knowledge-Graph" / "entities"
            elif node.node_type == 'relationship':
                save_dir = self.vault_path / "03-Knowledge-Graph" / "relationships"
            elif node.node_type == 'document':
                save_dir = self.vault_path / "03-Knowledge-Graph" / "documents"
            else:
                save_dir = self.vault_path / "03-Knowledge-Graph" / "other"
            
            save_dir.mkdir(parents=True, exist_ok=True)
            
            # Create frontmatter
            frontmatter = f"""---
type: "{node.node_type}"
created: "{node.created_at}"
content_hash: "{node.content_hash}"
parent_hash: "{node.parent_hash if node.parent_hash else 'null'}"
version: 1
---

"""
            # Create content
            if node.node_type == 'document':
                content = f"""# {node.content['title']}

**Authors**: {', '.join(node.content.get('authors', []))}  
**Year**: {node.content.get('year', 'N/A')}  

## Thesis

{node.content['thesis']}

## Source
{node.content.get('source_path', 'N/A')}
"""
            else:
                content = f"# {node.node_id}\n\n{json.dumps(node.content, indent=2)}"
            
            # Write file
            file_path = save_dir / f"{node.node_id}.md"
            with open(file_path, 'w') as f:
                f.write(frontmatter + content)
    
    def generate_integrity_report(self) -> Dict:
        """Generate integrity verification report"""
        
        merkle_tree = self.integrity.build_merkle_tree(self.nodes)
        
        report = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "total_nodes": len(self.nodes),
            "merkle_root": merkle_tree['root_hash'],
            "node_breakdown": {
                "documents": len([n for n in self.nodes if n.node_type == 'document']),
                "entities": len([n for n in self.nodes if n.node_type == 'entity']),
                "relationships": len([n for n in self.nodes if n.node_type == 'relationship'])
            }
        }
        
        return report

# Example usage
if __name__ == "__main__":
    processor = KOSProcessor(
        vault_path="./kos-vault",
        api_key="your-anthropic-api-key"
    )
    
    # Process a paper
    nodes = processor.process_paper(
        paper_path="./research_paper.txt",
        domain="academia"
    )
    
    # Save to vault
    processor.save_to_vault(nodes)
    
    # Generate report
    report = processor.generate_integrity_report()
    print(json.dumps(report, indent=2))
```

---

## Part 3: CLI Tools for Verification

**kos_cli.py**:
```python
#!/usr/bin/env python3
"""
KOS v2.0 Command Line Interface
Verify, audit, and manage knowledge graphs
"""

import click
import json
from pathlib import Path
from datetime import datetime
from kos_processor import KOSIntegrityManager

@click.group()
def cli():
    """KOS v2.0 - Knowledge Operating System CLI"""
    pass

@cli.command()
@click.option('--vault-path', default='./kos-vault', help='Path to KOS vault')
@click.option('--full', is_flag=True, help='Full verification of all files')
def verify(vault_path, full):
    """Verify integrity of knowledge graph"""
    
    vault = Path(vault_path)
    integrity = KOSIntegrityManager()
    
    results = {
        "verified_at": datetime.utcnow().isoformat() + "Z",
        "vault_path": str(vault),
        "files_checked": 0,
        "all_valid": True,
        "issues": []
    }
    
    # Check all markdown files
    for md_file in vault.glob('03-Knowledge-Graph/**/*.md'):
        results['files_checked'] += 1
        
        with open(md_file, 'r') as f:
            content = f.read()
        
        # Extract hash from frontmatter (simplified)
        if 'content_hash:' in content:
            declared_hash = content.split('content_hash: "')[1].split('"')[0]
            actual_hash = integrity.calculate_hash(content)
            
            if declared_hash != actual_hash:
                results['all_valid'] = False
                results['issues'].append({
                    'file': str(md_file),
                    'issue': 'Hash mismatch',
                    'expected': declared_hash,
                    'actual': actual_hash
                })
    
    click.echo(json.dumps(results, indent=2))
    return 0 if results['all_valid'] else 1

@cli.command()
@click.option('--file', required=True, help='File path to audit')
@click.option('--vault-path', default='./kos-vault', help='Path to KOS vault')
def audit(file, vault_path):
    """Show change audit trail for a file"""
    
    file_path = Path(vault_path) / file
    
    if not file_path.exists():
        click.echo(f"Error: File not found: {file}", err=True)
        return 1
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Extract change_log from frontmatter
    if 'change_log:' in content:
        click.echo(f"Change history for: {file}\n")
        # Simplified - would need YAML parsing in production
        click.echo(content)
    else:
        click.echo(f"No change log found for: {file}")
    
    return 0

@cli.command()
@click.option('--vault-path', default='./kos-vault', help='Path to KOS vault')
def report(vault_path):
    """Generate integrity report for entire vault"""
    
    vault = Path(vault_path)
    
    report_data = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "vault": str(vault),
        "file_counts": {
            "entities": len(list(vault.glob('03-Knowledge-Graph/entities/*.md'))),
            "relationships": len(list(vault.glob('03-Knowledge-Graph/relationships/*.md'))),
            "documents": len(list(vault.glob('03-Knowledge-Graph/documents/*.md')))
        }
    }
    
    click.echo(json.dumps(report_data, indent=2))
    return 0

if __name__ == '__main__':
    cli()
```

### Usage Examples

```bash
# Verify entire vault
python kos_cli.py verify --full

# Check specific file integrity
python kos_cli.py verify --file "03-Knowledge-Graph/entities/concept_ai.md"

# View change audit trail
python kos_cli.py audit --file "03-Knowledge-Graph/documents/paper_1.md"

# Generate integrity report
python kos_cli.py report
```

---

## Part 4: Obsidian Plugins & Configuration

### Core Plugins to Enable

In `.obsidian/plugins`:

1. **Graph View**: Visualize knowledge relationships
2. **Backlinks**: See how notes reference each other
3. **Tag Pane**: Organize by tags
4. **Outline**: Navigate within documents
5. **Dataview**: Query and filter knowledge

### Custom CSS for KOS (snippets/kos-theme.css)

```css
/* KOS-specific styling */

.kos-entity {
    border-left: 4px solid #007AFF;
    padding-left: 10px;
}

.kos-relationship {
    border-left: 4px solid #34C759;
    padding-left: 10px;
}

.kos-document {
    border-left: 4px solid #FF9500;
    padding-left: 10px;
}

/* Integrity badge */
.kos-verified {
    background-color: #D1E7DD;
    color: #0A3622;
    padding: 2px 6px;
    border-radius: 3px;
    font-size: 0.85em;
}

/* Hash display */
.content-hash {
    font-family: monospace;
    font-size: 0.8em;
    color: #999;
}
```

---

## Part 5: Quick Start Checklist

- [ ] Clone/fork GitHub repository
- [ ] Create Obsidian vault from template
- [ ] Install Python dependencies
- [ ] Configure API keys (Anthropic, optional: OpenAI)
- [ ] Run first document through pipeline
- [ ] Verify integrity of generated nodes
- [ ] Explore knowledge graph in Obsidian
- [ ] Read domain-specific guide (academia/personal/enterprise)
- [ ] Customize for your use case
- [ ] Join community (GitHub Discussions)

---

## Next: Domain-Specific Implementation

See these files for detailed guides:
- `KOS-v2-Academia-Implementation.md`
- `KOS-v2-Personal-Implementation.md`
- `KOS-v2-Enterprise-Implementation.md`
