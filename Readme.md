# NFC Asset Management System

A simple, self-hosted NFC-based asset management system built with Python (Flask) and SQLite.

## 🌟 Features

- Scan NFC tag to open asset detail page
- Backend admin panel for:
  - Listing all assets
  - Adding new assets (with image upload)
  - Editing and deleting assets
- Auto-generated asset ID (ASSET001, ASSET002, ...)
- SQLite database for lightweight deployment

---

## 📚 Project Structure

```
nfc_asset_manager/
├── app.py                     # Main Flask app
├── assets.db                  # SQLite database file
├── init_db.py                 # Script to initialize the database
├── requirements.txt           # Python dependencies
├── static/
│   └── images/                # Uploaded asset images
├── templates/
│   ├── asset.html             # Public-facing asset detail page
│   ├── admin_assets.html      # Admin: asset list page
│   ├── admin_assets_add.html  # Admin: add new asset page
│   └── admin_assets_edit.html # Admin: edit asset page
```

---

## 🚀 Getting Started

### 1. Clone this project

```bash
git clone https://github.com/yourusername/nfc_asset_manager.git
cd nfc_asset_manager
```

### 2. Set up a virtual environment (optional but recommended)

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the database

```bash
python init_db.py
```

### 5. Run the app

```bash
python app.py
```

Visit: [http://127.0.0.1:5000/admin/assets](http://127.0.0.1:5000/admin/assets) to manage your assets.

---

## 💸 Using with NFC Tags

1. Generate NFC tag with a URL like:

   ```
http://yourdomain.com/asset/ASSET001
   ```

2. Stick the tag onto your physical asset
3. Scanning the tag opens the asset detail page

---

## ⚙️ Configuration Tips

- All images are stored in `static/images/`
- You can modify the `generate_asset_id()` logic in `app.py` to customize ID formats
- By default, Flask runs in debug mode (not for production)

---

## 🌐 Deployment Suggestions

- For local/internal use: run with Flask + local SQLite
- For production:
  - Use gunicorn + nginx
  - Use PostgreSQL or MySQL if needed
  - Add authentication and access control for admin panel

---

## ✅ TODO / Improvements

- [ ] Add search/filtering in admin panel
- [ ] Add user authentication (admin login)
- [ ] Export asset list (CSV/Excel)
- [ ] Bulk import assets
- [ ] Mobile UI optimization

---

## 🙏 License

MIT License. Use freely for personal or commercial projects.