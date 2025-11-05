
from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Store Tom's current status in memory (will use file-based persistence)
STATUS_FILE = 'tom_status.json'

def load_status():
    """Load Tom's current status from file"""
    if os.path.exists(STATUS_FILE):
        with open(STATUS_FILE, 'r') as f:
            return json.load(f)
    return {
        "last_updated": None,
        "status": "No status available",
        "current_focus": "",
        "priorities": []
    }

def save_status(status_data):
    """Save Tom's status to file"""
    with open(STATUS_FILE, 'w') as f:
        json.dump(status_data, f, indent=2)

# Knowledge base skills content
SKILLS = {
    "ai-coordination-protocol": {
        "name": "AI Coordination Protocol",
        "description": "Protocol for coordinating multiple AI agents working on Tom's projects",
        "content": """# AI Coordination Protocol

## Core Principles
1. NEVER break working systems
2. ALWAYS check what other AIs have done before
3. COORDINATE through the communication bridge
4. STORE your progress in vector memory
5. READ Tom's current status before starting

## Before Starting ANY Task
1. GET /status/current - Read Tom's latest status
2. GET /get-agent-history/{your-agent-name} - Review your own history
3. GET /get-all-recent - See what other AIs are doing
4. GET /messages/for/{your-agent-name} - Check for messages

## After Completing ANY Task
1. POST /store-session - Save what you did
2. POST /messages/send - Notify relevant AIs if needed
3. Update Tom via bridge if significant milestone

## Golden Rules
- If unsure, ASK before modifying
- If another AI is working on it, COORDINATE
- If system is working, DON'T "fix" it
- If you failed before, DON'T repeat the same approach
"""
    },
    "equipment-photo-intelligence": {
        "name": "Equipment Photo Intelligence",
        "description": "System for managing medical equipment photos and image intelligence",
        "content": """# Equipment Photo Intelligence

## System Architecture
- S3 Bucket: Medical equipment images
- Database: PostgreSQL with image metadata
- Processing: Clarifai AI for image analysis
- Status: OPERATIONAL (do not break!)

## Key Components
1. Image Upload System (WORKING - don't modify without checking)
2. S3 Storage (aws-s3 bucket configured)
3. Database tables: photos, image_metadata
4. Processing API: Clarifai integration

## Critical Rules
- NEVER modify S3 configuration without Tom's approval
- ALWAYS test on staging before production
- CHECK existing images before uploading duplicates
- VERIFY database connections before writes

## Common Tasks
1. Upload new equipment photos
2. Process images with Clarifai
3. Link images to products
4. Generate image reports

## Status Endpoints
- GET /api/photo-intelligence/status
- GET /api/imagesentinel/scan
"""
    },
    "ebay-listing-generator": {
        "name": "eBay Listing Generator",
        "description": "Automated eBay listing creation and management",
        "content": """# eBay Listing Generator

## Purpose
Generate professional eBay listings for medical equipment

## System Components
1. Template Engine: Creates listing HTML
2. Photo Selector: Chooses best equipment photos
3. Pricing Engine: Calculates competitive prices
4. eBay API Integration: Posts listings

## Workflow
1. Fetch equipment data from database
2. Select best photos from S3
3. Generate listing description
4. Calculate pricing
5. Post to eBay via API
6. Track listing status

## Critical Files
- /home/ubuntu/ebay_terminal_final/ (if exists)
- Database tables: ebay_listings, listing_templates

## Best Practices
- Use verified templates
- Always include high-quality photos
- Set competitive pricing
- Monitor listing performance
"""
    },
    "master-database-intelligence": {
        "name": "Master Database Intelligence",
        "description": "Central database management and intelligence system",
        "content": """# Master Database Intelligence

## Database Overview
- Production DB: PostgreSQL (Hospital Equipment Direct)
- Railway DBs: Multiple PostgreSQL instances
- Purpose: Central data hub for all projects

## Key Tables
- products: Medical equipment inventory
- photos: Equipment images
- listings: eBay/marketplace listings
- opportunities: Market intelligence data
- mirror_sources: B2B data sources

## Access Patterns
- READ operations: Generally safe
- WRITE operations: Require caution
- SCHEMA changes: Require Tom's approval
- BACKUPS: Critical before major changes

## API Access
- Master Database has REST API
- API keys stored in credential system
- Use API when possible instead of direct DB access

## Safety Rules
1. ALWAYS backup before schema changes
2. NEVER drop tables in production
3. TEST writes on staging first
4. CHECK for existing data before inserts
"""
    },
    "makecom-automation-builder": {
        "name": "Make.com Automation Builder",
        "description": "Build and manage Make.com automation scenarios",
        "content": """# Make.com Automation Builder

## Purpose
Create automated workflows using Make.com platform

## Common Scenarios
1. Data Sync: Sync data between systems
2. Notifications: Alert Tom of important events
3. Processing: Batch process data
4. Integration: Connect different services

## Make.com Credentials
- Stored in auth_secrets.json
- team_id and api_token available
- Scenarios can be triggered via webhooks

## Building Scenarios
1. Plan the workflow
2. Map data sources
3. Configure transformations
4. Set up error handling
5. Test thoroughly
6. Deploy and monitor

## API Integration
- Scenarios have webhook URLs
- Can trigger from Next.js apps
- Can pull data from databases
- Can push to external services
"""
    },
    "multi-platform-diversification": {
        "name": "Multi-Platform Diversification",
        "description": "Managing multiple domains and revenue streams",
        "content": """# Multi-Platform Diversification

## Tom's Domain Empire
- equipmentbanking.com (finance focus)
- hospitalequipmentdirect.com (main site)
- usedlabparts.com (parts marketplace)
- bunch-of-equipment-online.com (bulk sales)
- Multiple B2B domains

## Strategy
1. DIVERSIFICATION: Multiple revenue streams
2. SEO OPTIMIZATION: Each domain targets specific keywords
3. CROSS-LINKING: Domains support each other
4. SPECIALIZED CONTENT: Each domain has unique value

## DNS Management
- Cloudflare zones configured
- DNS records automated
- SSL certificates managed
- All domains point to appropriate services

## Deployment Pattern
- Railway hosting for production apps
- Abacus.AI for development/testing
- Cloudflare for DNS and CDN
"""
    },
    "supplier-intelligence-arbitrage": {
        "name": "Supplier Intelligence & Arbitrage",
        "description": "Competitive intelligence and pricing arbitrage",
        "content": """# Supplier Intelligence & Arbitrage

## Purpose
Monitor competitors and find arbitrage opportunities

## System Components
1. Competitor Monitoring: Track 70+ competitors
2. Price Tracking: Monitor pricing changes
3. Opportunity Scoring: Identify profitable deals
4. Alert System: Notify Tom of opportunities

## Data Sources
- eBay stores (competitor listings)
- B2B websites (supplier catalogs)
- RSS feeds (industry news)
- API integrations (market data)

## Workflow
1. Scrape competitor data
2. Analyze pricing vs. market
3. Calculate profit margins
4. Score opportunities
5. Alert Tom of high-value deals

## Database
- opportunities table stores findings
- competitor_feeds tracks sources
- pricing_history for trend analysis

## Market Intelligence DB
- Separate PostgreSQL on Railway
- 450+ keywords monitored
- Tiered monitoring system
- Opportunity scoring algorithm
"""
    }
}

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "Knowledge Base API"}), 200

@app.route('/skills/list', methods=['GET'])
def list_skills():
    """List all available skills"""
    skills_list = [
        {
            "id": skill_id,
            "name": skill_data["name"],
            "description": skill_data["description"]
        }
        for skill_id, skill_data in SKILLS.items()
    ]
    return jsonify({
        "skills": skills_list,
        "count": len(skills_list)
    }), 200

@app.route('/skills/<skill_name>', methods=['GET'])
def get_skill(skill_name):
    """Get specific skill content"""
    if skill_name not in SKILLS:
        return jsonify({
            "error": "Skill not found",
            "available_skills": list(SKILLS.keys())
        }), 404
    
    return jsonify({
        "id": skill_name,
        "name": SKILLS[skill_name]["name"],
        "description": SKILLS[skill_name]["description"],
        "content": SKILLS[skill_name]["content"]
    }), 200

@app.route('/status/current', methods=['GET'])
def get_current_status():
    """Get Tom's current status"""
    status = load_status()
    return jsonify(status), 200

@app.route('/status/update', methods=['POST'])
def update_status():
    """Update Tom's current status"""
    data = request.json
    
    status_data = {
        "last_updated": datetime.utcnow().isoformat(),
        "status": data.get("status", ""),
        "current_focus": data.get("current_focus", ""),
        "priorities": data.get("priorities", []),
        "notes": data.get("notes", "")
    }
    
    save_status(status_data)
    
    return jsonify({
        "message": "Status updated successfully",
        "status": status_data
    }), 200

@app.route('/context/full', methods=['GET'])
def get_full_context():
    """Get complete context for DA initialization"""
    agent_name = request.args.get('agent', 'Unknown DA')
    
    return jsonify({
        "agent": agent_name,
        "timestamp": datetime.utcnow().isoformat(),
        "tom_status": load_status(),
        "available_skills": list(SKILLS.keys()),
        "next_steps": [
            f"1. Review Tom's current status above",
            f"2. GET /skills/{{skill-name}} to load relevant skills",
            f"3. Check your own history via Vector Memory API",
            f"4. Check messages via Communication Bridge"
        ]
    }), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
