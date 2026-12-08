from database import get_db
from hash_table import HashTable
from queue_ds import Queue
from stack_ds import Stack

class SearchClaimManager:
    """Partner 2 module: hash-based category index, searching and claim workflow."""

    def search_items(self, query="", category=""):
        db = get_db()
        rows = db.execute("""SELECT items.*, users.name AS owner_name
                             FROM items JOIN users ON users.id=items.user_id
                             WHERE items.status='Open' ORDER BY items.id DESC""").fetchall()
        db.close()

        # Build a custom Hash Table index by normalized category.
        category_index = HashTable()
        all_items = [dict(row) for row in rows]
        for item in all_items:
            key = item["category"].strip().lower()
            bucket = category_index.get(key) or []
            bucket.append(item)
            category_index.put(key, bucket)

        if category:
            candidates = category_index.get(category.lower()) or []
        else:
            candidates = all_items

        # Linear search over title, description and location.
        needle = query.lower()
        if needle:
            candidates = [item for item in candidates
                          if needle in item["title"].lower()
                          or needle in item["description"].lower()
                          or needle in item["location"].lower()]
        return candidates

    def submit_claim(self, item_id, user_id, message):
        db = get_db()
        db.execute("INSERT INTO claims(item_id,user_id,message) VALUES(?,?,?)",
                   (item_id, user_id, message))
        db.commit()
        db.close()

    def get_pending_claims(self):
        db = get_db()
        rows = db.execute("""SELECT claims.*, items.title AS item_title,
                             users.name AS claimant
                             FROM claims JOIN items ON items.id=claims.item_id
                             JOIN users ON users.id=claims.user_id
                             WHERE claims.status='Pending' ORDER BY claims.id""").fetchall()
        db.close()
        pending_queue = Queue()
        for row in rows:
            pending_queue.enqueue(dict(row))
        result = []
        while not pending_queue.is_empty():
            result.append(pending_queue.dequeue())
        return result

    def get_user_claims(self, user_id):
        db = get_db()
        rows = db.execute("""SELECT claims.*, items.title AS item_title
                             FROM claims JOIN items ON items.id=claims.item_id
                             WHERE claims.user_id=? ORDER BY claims.id DESC""",
                          (user_id,)).fetchall()
        db.close()
        return [dict(row) for row in rows]

    def decide_claim(self, claim_id, decision, admin_id):
        db = get_db()
        status = "Approved" if decision == "approved" else "Rejected"
        db.execute("UPDATE claims SET status=?, reviewed_by=? WHERE id=?",
                   (status, admin_id, claim_id))
        db.commit()
        db.close()
        # Stack records the latest admin decision for demonstration/audit history.
        self.history = getattr(self, "history", Stack())
        self.history.push({"claim_id": claim_id, "decision": status})
