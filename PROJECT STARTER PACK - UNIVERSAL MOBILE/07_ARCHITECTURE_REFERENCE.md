# Architecture Reference

This version uses a modular architecture.

## Base layer

- Project instructions

This layer contains the permanent logic of the system.

## Memory layer

- `SYSTEM - CORE MEMORY`
- `SYSTEM - USER MANUAL`
- `SYSTEM - DOMAIN REGISTRY`

This layer contains the current operating state.

## Domain layer

- `DOMAIN - <name>` chats
- optional Sources for domain reference

This layer contains domain-specific knowledge.

## Session layer

- one chat per session or per practice block

This layer contains active practice.

## Priority rule

1. Project instructions
2. System chats
3. Active domain chat
4. Domain Sources
5. Current session chat

## Why this is efficient

- fewer manual updates
- easier sharing
- domain flexibility
- better mobile usability
