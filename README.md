
# Knowledge Base API - Universal DA Memory System

## Purpose
Central knowledge base that ALL DeepAgent AIs can query to load:
- Skill documentation
- Tom's current status
- Available resources
- Coordination protocols

## Endpoints

### GET /health
Health check

### GET /skills/list
Returns list of all available skills

### GET /skills/{skill-name}
Returns full content of specific skill
Available skills:
- ai-coordination-protocol
- equipment-photo-intelligence
- ebay-listing-generator
- master-database-intelligence
- makecom-automation-builder
- multi-platform-diversification
- supplier-intelligence-arbitrage

### GET /status/current
Returns Tom's current status and priorities

### POST /status/update
Update Tom's current status
Body:
```json
{
  "status": "Working on X",
  "current_focus": "Project Y",
  "priorities": ["Priority 1", "Priority 2"],
  "notes": "Additional context"
}
```

### GET /context/full?agent={agent-name}
Get complete initialization context for a DA

## Usage by DeepAgent AIs

When any DA starts, they should:
1. GET /context/full?agent=MedicalDA (or their name)
2. GET /skills/{relevant-skill}
3. Read Tom's status
4. Proceed with full context

## Deployment
- Hosted on Railway
- No database required (uses file storage)
- Stateless and scalable
