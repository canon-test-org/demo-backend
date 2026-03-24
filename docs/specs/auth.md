---
title: "Authentication System"
status: in_progress
owner: test-user
team: test-org
ticket_project: "canon-test-org/demo-backend"
created: 2026-03-24
updated: 2026-03-24
tags: [auth, security]
---

# Authentication System

This spec covers the authentication and authorization system for the demo backend service.

## 1. Background

The backend needs secure authentication supporting multiple providers (email/password, OAuth) with session management and role-based access control.

## 2. Session Management

<!-- canon:system:2 status:in_progress -->

### Acceptance Criteria

- [ ] Users can log in with email and password
- [ ] Login returns a JWT access token with 15-minute expiry
- [ ] Refresh tokens are stored server-side with 7-day expiry
- [ ] Invalid credentials return 401 with a generic error message

## 3. OAuth Integration

<!-- canon:system:3 status:todo -->

### Acceptance Criteria

- [ ] Users can authenticate via GitHub OAuth
- [ ] Users can authenticate via Google OAuth
- [ ] First-time OAuth users get an account auto-created
- [ ] OAuth tokens are encrypted at rest

## 4. Role-Based Access Control

<!-- canon:system:4 status:draft -->

### Acceptance Criteria

- [ ] Three roles exist: viewer, editor, admin
- [ ] Viewers can read all resources
- [ ] Editors can create and modify resources they own
- [ ] Admins can manage users and all resources
