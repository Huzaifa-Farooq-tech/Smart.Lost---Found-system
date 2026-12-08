# Commit 2: Search and Claim Management

## Purpose
This commit adds Partner 2's application-level search and claim workflow. It uses the custom data structures introduced in Commit 1.

## Files
- `search_claim_manager.py` — Implements item searching by category and text, claim submission, retrieval of pending claims, retrieval of a user's claims, and admin approval/rejection decisions.
- `INTEGRATION_NOTE.txt` — Notes that these files belong to the shared Smart Lost and Found System repository and that the complete application requires the other members' files to be merged.

## Dependencies and integration
1. Apply Commit 1 first so `hash_table.py`, `queue_ds.py`, and `stack_ds.py` are present.
2. Keep `search_claim_manager.py` in the same directory as those three modules.
3. The manager imports `get_db` from `database.py`; that module must be supplied by the shared project. The database tables and columns referenced by the queries (`items`, `users`, and `claims`) must also exist.
4. The complete application may need additional files from the other project members before it can run.

## Main methods
- `search_items(query, category)` — Finds open items, optionally filtering by category and text in title, description, or location.
- `submit_claim(item_id, user_id, message)` — Adds a claim to the database.
- `get_pending_claims()` — Returns pending claims in queue order.
- `get_user_claims(user_id)` — Returns claims submitted by a particular user.
- `decide_claim(claim_id, decision, admin_id)` — Updates a claim's status and records the decision in the manager's stack history.

## Suggested commit message
`Add item search and claim management workflow`
