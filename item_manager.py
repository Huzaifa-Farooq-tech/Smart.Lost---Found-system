from database import get_db
from linked_list import LinkedList

class ItemManager:
    """Partner 1 module: item reporting and CRUD operations."""

    def get_all_items(self):
        db = get_db()
        rows = db.execute("""SELECT items.*, users.name AS owner_name
                             FROM items JOIN users ON users.id=items.user_id
                             ORDER BY items.id DESC""").fetchall()
        db.close()
        result = LinkedList()
        for row in rows:
            result.append(dict(row))
        return result.to_list()

    def get_user_items(self, user_id):
        db = get_db()
        rows = db.execute("SELECT * FROM items WHERE user_id=? ORDER BY id DESC",
                          (user_id,)).fetchall()
        db.close()
        linked = LinkedList()
        for row in rows:
            linked.append(dict(row))
        return linked.to_list()

    def get_item(self, item_id):
        db = get_db()
        row = db.execute("SELECT * FROM items WHERE id=?", (item_id,)).fetchone()
        db.close()
        return dict(row) if row else None

    def create_item(self, data, user_id):
        db = get_db()
        db.execute("""INSERT INTO items
            (user_id,title,category,location,description,item_type,contact)
            VALUES(?,?,?,?,?,?,?)""",
            (user_id, data["title"], data["category"], data["location"],
             data["description"], data["item_type"], data.get("contact", "")))
        db.commit()
        db.close()

    def update_item(self, item_id, data):
        db = get_db()
        db.execute("""UPDATE items SET title=?,category=?,location=?,description=?,
                      item_type=?,contact=? WHERE id=?""",
                   (data["title"], data["category"], data["location"],
                    data["description"], data["item_type"], data.get("contact", ""), item_id))
        db.commit()
        db.close()

    def delete_item(self, item_id):
        db = get_db()
        db.execute("DELETE FROM claims WHERE item_id=?", (item_id,))
        db.execute("DELETE FROM items WHERE id=?", (item_id,))
        db.commit()
        db.close()
