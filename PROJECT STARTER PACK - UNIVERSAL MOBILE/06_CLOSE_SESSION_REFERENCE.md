# End Session Reference

When the user writes:

```text
end session
```

the preferred output structure is:

## 1. SUGGESTED SESSION TITLE

```md
## SUGGESTED SESSION TITLE

Session NN - Topic
```

## 2. SESSION REPORT

```md
# SESSION REPORT

- Date:
- Mode:
- Active domain:
- Estimated CEFR:
- Confidence:
- Strengths shown:
- Main frictions:
- Key corrections:
- Target expressions:
- Next focus:
```

## 3. UPDATE BLOCK FOR SYSTEM - CORE MEMORY

```md
## UPDATE BLOCK: SYSTEM - CORE MEMORY

Replace or append:

...
```

## 4. UPDATE BLOCK FOR ACTIVE DOMAIN

Only include this if the domain memory needs updating.

```md
## UPDATE BLOCK: DOMAIN - <domain name>

Add or replace:

...
```

## 5. UPDATE BLOCK FOR SYSTEM - DOMAIN REGISTRY

Only include this if the domain registry changed.

```md
## UPDATE BLOCK: SYSTEM - DOMAIN REGISTRY

Add or replace:

...
```

## Quality rules

- Keep the closure compact
- Minimize user maintenance
- Update only what truly changed
- Tell the user exactly which chat to update
- Suggest a clean session title even if the platform may not apply it automatically
