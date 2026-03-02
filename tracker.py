class Tracker:
    def __init__(self, db):
        self.db = db

    def add_entry(self, date, task, progress):
        query = "INSERT INTO progress (date, task, progress) VALUES (%s, %s, %s)"
        self.db.execute(query, (date, task, progress))
        print("✅ Entry added!")

    def view_entries(self):
        query = "SELECT * FROM progress"
        rows = self.db.execute(query, fetch=True)
        print("\n📋 Your Entries:")
        for row in rows:
            print(row)

    def update_entry(self, id, progress):
        query = "UPDATE progress SET progress=%s WHERE id=%s"
        self.db.execute(query, (progress, id))
        print("✅ Entry updated!")

    def delete_entry(self, id):
        query = "DELETE FROM progress WHERE id=%s"
        self.db.execute(query, (id,))
        print("❌ Entry deleted!")