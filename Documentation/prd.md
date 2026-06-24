# ATLAS OS - Product Requirements Document (PRD)

Version: 1.0

Project Name: Atlas OS

Owner: Kartik

Status: Planning Phase

---

# 1. Vision

Atlas OS is a multimodal AI companion designed to function as a persistent personal assistant, knowledge manager, productivity partner, coding assistant, and system automation platform.

Unlike traditional chatbots, Atlas maintains long-term memory, understands user context, proactively provides assistance, and integrates deeply with the user's digital ecosystem.

Atlas should feel like a real AI operating system rather than a simple chatbot.

---

# 2. Goals

Primary Goals:

* Persistent memory across all AI models
* Natural voice conversations
* Personal knowledge management
* Project and task tracking
* Coding assistance
* Research assistance
* Screen understanding
* System automation
* Proactive suggestions
* Unified dashboard

Success Criteria:

* Remembers previous interactions
* Understands ongoing projects
* Tracks goals and tasks
* Provides useful proactive recommendations
* Controls computer safely with permission
* Operates through voice and text

---

# 3. Core Principles

## User Ownership

All memories belong to the user.

Data remains accessible through Obsidian.

User can edit, export, and delete memories.

---

## Transparency

Atlas explains:

* Why it made decisions
* Where information came from
* Which memory was used

---

## Safety

Atlas never:

* Stores passwords
* Stores API keys
* Stores OTPs
* Executes critical actions without approval

---

## Modularity

Every capability is implemented as an agent.

Agents can be upgraded independently.

---

# 4. System Architecture

Atlas consists of:

* AI Core
* Memory System
* Voice System
* Vision System
* Dashboard
* Agent Framework
* Integrations Layer
* Security Layer

---

# 5. AI Models

## CEO Assistant

Model:

DeepSeek V4 Pro

Responsibilities:

* Main conversations
* Planning
* Coordination
* Decision making

---

## Fast Assistant

Model:

DeepSeek V4 Flash

Responsibilities:

* Quick responses
* Intent classification
* Task routing

---

## Memory Agent

Model:

Qwen 3.5 122B

Responsibilities:

* Memory consolidation
* Summaries
* Knowledge extraction

---

## Research Agent

Model:

Kimi K2.6

Responsibilities:

* Research
* Documentation analysis
* Competitive analysis

---

## Heavy Reasoning Agent

Model:

Nemotron 3 Ultra 550B

Responsibilities:

* Architecture review
* Large-scale reasoning
* Strategic planning

---

## Vision Agent

Model:

PaliGemma

Responsibilities:

* Screenshot understanding
* OCR
* UI analysis
* Screen context

---

## Image Generation

Model:

DiffusionGemma 26B

Responsibilities:

* Image generation
* Mockups
* Posters
* Visual concepts

---

# 6. Memory System

Components:

* Obsidian Vault
* Obsidian Mind
* Obsidian Second Brain
* Obsidian Skills
* ChromaDB
* PostgreSQL

Memory Types:

## Short-Term Memory

Recent conversations

Retention:

7-30 days

---

## Long-Term Memory

Projects
Preferences
Goals
Skills
Career

---

## Archived Memory

Compressed historical records

---

# 7. Obsidian Structure

Vault Folders:

* Daily Notes
* Projects
* Goals
* Tasks
* Research
* Career
* Portfolio
* Knowledge
* Conversations
* Memories

---

# 8. Voice System

Input:

* Faster Whisper

Output:

* ElevenLabs

Features:

* Wake word detection
* Continuous listening
* Voice conversations
* Natural responses

Wake Word:

Atlas

---

# 9. Dashboard

Display:

* Time
* Date
* Weather
* Recent emails
* Current projects
* Active tasks
* AI status
* Memory status
* API status

Visual Style:

Modern futuristic HUD

Central animated orb

Dark theme

---

# 10. Vision System

Capabilities:

* Screen analysis
* Screenshot understanding
* UI explanation
* Error detection
* Context awareness

Atlas can understand:

* Code editors
* Browsers
* Documents
* Design tools

---

# 11. Integrations

Phase 1:

* Gmail
* Google Calendar
* GitHub

Phase 2:

* LinkedIn
* Instagram
* WhatsApp

Phase 3:

* Drive
* Notion
* Slack
* Discord

---

# 12. Permission System

Level 1

Automatic

Examples:

* Read memory
* Search notes
* Read calendar

---

Level 2

Ask once

Examples:

* Open app
* Open website

---

Level 3

Always confirm

Examples:

* Send emails
* Create posts
* Upload files

---

Level 4

Critical

Examples:

* Delete files
* Delete repositories
* Modify credentials

Always require approval.

---

# 13. Security

Secrets stored only in:

Secrets/.env

Never stored in:

* Obsidian
* ChromaDB
* Logs
* GitHub

Features:

* Credential health monitoring
* API health monitoring
* Permission manager
* Emergency stop

---

# 14. Credential Health Agent

Monitors:

* NVIDIA NIM
* ElevenLabs
* GitHub
* Google OAuth

Checks:

* Availability
* Authentication failures
* Usage issues

Provides alerts.

---

# 15. Proactive Intelligence

Atlas may:

* Suggest project improvements
* Recommend tasks
* Detect deadlines
* Surface forgotten notes
* Suggest learning resources

Atlas should be helpful but not intrusive.

---

# 16. Development Roadmap

Phase 1

Memory Layer

* Obsidian
* ChromaDB
* PostgreSQL

---

Phase 2

AI Core

* Model router
* Agent system

---

Phase 3

Voice

* Whisper
* ElevenLabs

---

Phase 4

Dashboard

* HUD UI
* Orb interface

---

Phase 5

Vision

* Screenshot analysis
* Screen awareness

---

Phase 6

Integrations

* Gmail
* GitHub
* Calendar

---

Phase 7

Automation

* File management
* Terminal control
* Application control

---

# 17. Success Definition

Atlas successfully:

* Maintains persistent memory
* Understands user projects
* Assists with coding
* Assists with research
* Provides proactive support
* Operates through voice and text
* Maintains user privacy
* Feels like a real AI companion

End of Document
