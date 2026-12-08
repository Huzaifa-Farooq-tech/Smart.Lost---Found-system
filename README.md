# Smart Lost and Found System

A small web-based Data Structures project built with Python, Flask, SQLite, HTML and CSS.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Run `python -m venv venv`
4. Activate it:
   - Windows: `venv\\Scripts\\activate`
   - macOS/Linux: `source venv/bin/activate`
5. Run `pip install -r requirements.txt`
6. Run `python app.py`
7. Open `http://127.0.0.1:5000`

## Demo admin
- Email: `admin@lostfound.local`
- Password: `Admin123!`

Change the demo password and Flask secret key before deployment. This is a classroom prototype, not a production-ready security system.

## Data structures used
- Singly Linked List: item record collection in Partner 1 module.
- Hash Table (separate chaining): category index in Partner 2 search module.
- Queue (FIFO): pending claims review order.
- Stack (LIFO): latest admin decision history.
- Linear Search: matches keywords in title, description and location.

## Team split
- Team Lead: `app.py`, `database.py`, templates, project integration.
- Partner 1: `item_manager.py`, `linked_list.py`.
- Partner 2: `search_claim_manager.py`, `hash_table.py`, `queue_ds.py`, `stack_ds.py`.

All members must use the same file names and function interfaces. Merge all branches before running the complete project.
