# English Training Lab - Universal Mobile Starter Pack

This version is designed for:

- mobile-first usage
- low-friction daily practice
- dynamic user-defined domains
- easy sharing with family and friends

This package does not require fixed domain files or daily file re-uploads.

## Core idea

The system runs mainly through:

- Project instructions
- a few dedicated system chats
- one domain chat per user-defined domain
- one session chat per practice session

`Sources` are optional.

If a user wants to keep domain material in `Sources`, the system should treat that as additional reference, not as a requirement.

## Recommended setup order

1. Create a new ChatGPT Project.
2. Choose `Project-only memory`.
3. Paste [01_PROJECT_INSTRUCTIONS.txt](</D:/_ACTIVO ORIGINAL/2026-04-23 Adaptive English Coach/PROJECT STARTER PACK - UNIVERSAL MOBILE/01_PROJECT_INSTRUCTIONS.txt>) into the Project instructions.
4. Create the three system chats listed in [02_SYSTEM_CHATS_SETUP.md](</D:/_ACTIVO ORIGINAL/2026-04-23 Adaptive English Coach/PROJECT STARTER PACK - UNIVERSAL MOBILE/02_SYSTEM_CHATS_SETUP.md>).
5. Paste into those chats the matching blocks from the `CHATS_TO_CREATE` folder.
6. Start the project with [03_FIRST_PROJECT_BOOT_PROMPT.txt](</D:/_ACTIVO ORIGINAL/2026-04-23 Adaptive English Coach/PROJECT STARTER PACK - UNIVERSAL MOBILE/03_FIRST_PROJECT_BOOT_PROMPT.txt>).
7. When needed, create domains using [04_CREATE_NEW_DOMAIN_PROMPT.txt](</D:/_ACTIVO ORIGINAL/2026-04-23 Adaptive English Coach/PROJECT STARTER PACK - UNIVERSAL MOBILE/04_CREATE_NEW_DOMAIN_PROMPT.txt>).
8. Run sessions using [05_SESSION_QUICK_COMMANDS.md](</D:/_ACTIVO ORIGINAL/2026-04-23 Adaptive English Coach/PROJECT STARTER PACK - UNIVERSAL MOBILE/05_SESSION_QUICK_COMMANDS.md>).

## Minimum architecture

Required:

- `SYSTEM - CORE MEMORY`
- `SYSTEM - USER MANUAL`
- `SYSTEM - DOMAIN REGISTRY`

Optional:

- `DOMAIN - <name>`
- `Source` files with domain material

## Daily maintenance goal

After a normal session, the user should usually update:

- `SYSTEM - CORE MEMORY`

And only sometimes:

- the active `DOMAIN - <name>` chat

That is the main simplification of this version.
