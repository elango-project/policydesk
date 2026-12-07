# ADR 8: Shared database with tenant isolation, not one database per customer
Status: accepted

## Context
PolicyDesk serves multiple organisations (`tenant_id`) with strict isolation rules (NFR-SEC-02), per-tenant token budgets, and laptop-friendly local setup.

## Options
One database file or cluster per customer; one shared database with mandatory `tenant_id` filtering (and Row Level Security in PostgreSQL).

## Decision
Use one shared database where every business query in `app/repo.py` filters by `tenant_id`, backed by a tested PostgreSQL Row Level Security script (`db/postgres/schema_rls.sql`) when moving off SQLite.

## Consequences
A single schema migration, backup, and connection pool serves all customers without per-tenant provisioning overhead. The strongest objection—that a missing `WHERE` clause could leak another organisation's rows—is mitigated by centralizing SQL in `app/repo.py`, enforcing `tenant_id` in automated tests and evaluation gates, and using database-enforced RLS at scale. Per-customer full-database restore is harder than with separate databases.

## Revisit when
A large enterprise customer contractually requires physical database isolation or customer-managed encryption keys, or a single tenant's data dominates index size and backup times.
