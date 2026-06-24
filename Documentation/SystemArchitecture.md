# Atlas OS Architecture

## High Level Architecture

User
 ↓
Voice / Text
 ↓
Atlas Core
 ↓
Agent Router
 ↓
Specialized Agents
 ↓
Memory Layer
 ↓
Response Layer

---

## Agent Architecture

CEO Agent
Memory Agent
Research Agent
Coding Agent
Vision Agent
Credential Agent
Permission Agent
Security Agent

---

## Memory Architecture

Obsidian
 ↕
 ChromaDB
 ↕
 PostgreSQL

---

## Voice Architecture

Wake Word
 ↓
Whisper
 ↓
Agent Router
 ↓
ElevenLabs

---

## Vision Architecture

Screenshot
 ↓
PaliGemma
 ↓
Memory Context
 ↓
Response

---

## Dashboard Architecture

HUD Interface
 ↓
Agent Status
 ↓
Memory Status
 ↓
Tasks
 ↓
Emails

---

## Security Architecture

Permission Levels
Credential Management
Emergency Stop

---

## Model Routing

DeepSeek V4 Pro → Main Assistant

DeepSeek V4 Flash → Fast Tasks

Kimi K2.6 → Research

Qwen 3.5 → Memory

Nemotron 550B → Heavy Reasoning

PaliGemma → Vision

DiffusionGemma → Images