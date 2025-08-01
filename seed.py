import sqlite3

# 可批量修改这部分
assets = [
    {
        'asset_id': 'ASSET001',
        'name': '资产一号',
        'description': '办公室电脑',
        'location': '2F-会议室',
        'image': 'laptop.jpg'
    },
    {
        'asset_id': 'ASSET002',
        'name': '资产二号',
        'description': 'NFC 扫码打印机',
        'location': '1F-前台',
        'image': 'printer.jpg'
    }
]

def seed():
    conn = sqlite3.connect('assets.db')
    cursor = conn.cursor()

    # 创建表（如未创建）
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS assets (
            asset_id TEXT PRIMARY KEY,
            name TEXT,
            description TEXT,
            location TEXT,
            image TEXT
        )
    ''')

    for asset in assets:
        cursor.execute('''
            INSERT OR REPLACE INTO assets (asset_id, name, description, location, image)
            VALUES (?, ?, ?, ?, ?)
        ''', (asset['asset_id'], asset['name'], asset['description'], asset['location'], asset['image']))

    conn.commit()
    conn.close()
    print("✅ 资产数据导入完成！")

if __name__ == "__main__":
    seed()