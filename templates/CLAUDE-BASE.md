# CLAUDE.md

Instructions for AI coding agents working in this repository.

---

## 1. Code Philosophy & Universal Rules

### 1.1 Naming & Structure

| Element       | Convention         | Example                    |
|---------------|--------------------|----------------------------|
| Files/modules | snake_case         | data_pipeline.py           |
| Functions     | snake_case, verb   | fetch_user_data()          |
| Classes       | PascalCase, noun   | DataProcessor              |
| Constants     | UPPER_SNAKE        | MAX_RETRY_COUNT            |
| Variables     | snake_case, noun   | user_count                 |
| Booleans      | is_/has_/should_   | is_valid, has_access       |
| Type aliases  | PascalCase         | UserId = str               |

Structure rules:
- Max function length: ~20 lines (soft), 30 lines (hard).
- Max 3 parameters. Beyond that, use a dataclass or TypedDict.
- Imports: stdlib -> third-party -> local, separated by blank lines.
- No wildcard imports. No relative imports unless within a package's internal modules.

### 1.2 Typing

- Every function signature must have full type annotations (params + return).
- `Any` is banned. Use `object`, `Union`, or `Protocol` for truly dynamic types.
- Use `TypedDict` for structured dicts, never `dict[str, Any]`.
- Use `mypy --strict` during development.

### 1.3 Error Handling — Three-Zone Model

1. **System boundaries** (user input, external APIs, file I/O): Validate aggressively. Reject bad data immediately.
2. **Core logic**: Trust validated data. No defensive checks for "impossible" states.
3. **Output boundaries**: Transform exceptions into user-appropriate messages.

Rules:
- Never `except Exception` or bare `except`. Always catch specific exceptions.
- Never empty `except` blocks. Minimum action: log with context.
- Context in every error: `{operation, entity, id, error}`.
- Use custom exception classes for domain errors.

### 1.4 Dependencies

Prefer stdlib. Add third-party dependencies when justified:
1. Does stdlib cover the need?
2. Does an existing project dependency already provide it?
3. Pin versions explicitly.

Never roll your own crypto, security, or complex protocol implementations.

### 1.5 General Principles

1. Simplicity first. Don't abstract prematurely.
2. Readable code > clever code.
3. Fail fast and explicitly.
4. Less code is better.
5. Make it work, make it right, make it fast — in that order.

---

## 2. Anti-Patterns Registry

### 2.1 Code Anti-Patterns

- DON'T create abstractions for code used only once. DO write inline, extract on third use.
- DON'T use classes when functions suffice. DO default to functions.
- DON'T write clever one-liners. DO write readable multi-line code.
- DON'T add "just in case" params or config. DO build for current requirements.
- DON'T silence errors with broad try/except. DO let unexpected errors surface.
- DON'T use string concatenation for structured data. DO use parameterized queries/templates.
- DON'T use boolean flags to switch behavior. DO write separate functions.

### 2.2 Architecture Anti-Patterns

- DON'T create layered architectures for small projects. DO start flat.
- DON'T pass data through 3+ calls unchanged. DO remove unnecessary layers.
- DON'T split related logic across files "for organization". DO co-locate related code.
- DON'T build generic frameworks for 1-2 implementations. DO hardcode the specific case.
- DON'T add caching/queues before measuring. DO measure first.

### 2.3 Testing Anti-Patterns

- DON'T test implementation details. DO test observable behavior.
- DON'T mock everything. DO mock only external boundaries.
- DON'T write tests that pass regardless. DO assert specific expected values.
- DON'T chase coverage percentages. DO focus on business logic and edge cases.

### 2.4 AI-Agent Anti-Patterns

- DON'T add explanatory comments for self-evident code. DO comment only WHY.
- DON'T generate boilerplate docstrings. DO write docstrings only when name + types aren't enough.
- DON'T add unused imports or dead code. DO delete anything unused.
- DON'T hallucinate APIs. DO check docs first, flag uncertainty.
- DON'T refactor code you weren't asked to change. DO mention improvements, don't do them.

---

## 3. Testing & Quality Gates

### 3.1 Testing Philosophy

**MUST test:** Business logic, edge cases, error paths, bug fixes, data transformations.
**CAN skip:** Pure glue code, config/wiring, third-party library behavior.
**NEVER test:** Implementation details, tautological assertions.

### 3.2 Test Structure

- File naming: `test_<module_name>.py`
- Test naming: `test_<function>_<scenario>_<expected>`
- Each test: 3-10 lines, one assertion concept (Arrange-Act-Assert)

### 3.3 Quality Gates Before Merge

- [ ] Linter passes with zero warnings (`ruff check .`)
- [ ] Type checker passes (`mypy --strict`)
- [ ] All tests pass (`pytest`)
- [ ] No secrets, .env files, or personal data in diff
- [ ] Changes match task scope

---

## 4. Agent Coordination & Git Strategy

### 4.1 Worktree-Based Isolation

Each agent task gets its own git worktree. Agents NEVER work directly on main.

### 4.2 Commits

- Clear, descriptive commit messages.
- Each commit should compile and pass tests.
- One logical change per commit.
- Never commit: secrets, .env, personal data, generated files, build artifacts.

### 4.3 PR Protocol

ALL code reaches main through a pull request. PR must include: title, summary (what + why), test plan.

---

## 5. Project-Specific Configuration

### [PROJECT-SPECIFIC: STACK]
Value: [To be filled by /kickoff]

### [PROJECT-SPECIFIC: DATABASE]
Value: [To be filled by /kickoff]

### [PROJECT-SPECIFIC: INFRASTRUCTURE]
Value: [To be filled by /kickoff]

### [PROJECT-SPECIFIC: INTERFACES]
Value: [To be filled by /kickoff]

### [PROJECT-SPECIFIC: EXTERNAL APIS]
Value: [To be filled by /kickoff]

### [PROJECT-SPECIFIC: DOMAIN CONTEXT]
Value: [To be filled by /kickoff]
