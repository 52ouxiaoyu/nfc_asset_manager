
import sqlite3

conn = sqlite3.connect('assets.db')
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS assets (
    asset_id TEXT PRIMARY KEY,
    name TEXT,
    description TEXT,
    location TEXT,
    image TEXT
)
""")

cursor.execute("""
INSERT OR REPLACE INTO assets (asset_id, name, description, location, image)
VALUES (?, ?, ?, ?, ?)
""", ('ASSET001', '测试设备', '这是一台测试设备', '办公室A1区', '/static/images/ASSET001.jpg'))

conn.commit()
conn.close()
