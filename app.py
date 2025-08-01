from flask import Flask, render_template, abort, request, redirect, url_for, flash
import sqlite3
from werkzeug.utils import secure_filename
import os

UPLOAD_FOLDER = 'static/images'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app = Flask(__name__)
app.secret_key = 'your_secret_key'  # 用于 flash 消息
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def query_db(query, args=(), one=False):
    conn = sqlite3.connect('assets.db')
    cursor = conn.cursor()
    cursor.execute(query, args)
    rv = cursor.fetchall()
    conn.commit()
    conn.close()
    return (rv[0] if rv else None) if one else rv

def generate_asset_id():
    conn = sqlite3.connect('assets.db')
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM assets")
    count = cursor.fetchone()[0] + 1
    conn.close()
    return f"ASSET{count:03d}"

@app.route('/asset/<asset_id>')
def asset_detail(asset_id):
    asset = query_db("SELECT asset_id, name, description, location, image FROM assets WHERE asset_id=?", (asset_id,), one=True)
    if asset:
        return render_template('asset.html', asset={
            'asset_id': asset[0],
            'name': asset[1],
            'description': asset[2],
            'location': asset[3],
            'image': asset[4]
        })
    else:
        abort(404)

@app.route('/admin/assets')
def admin_assets():
    assets = query_db('SELECT asset_id, name, description, location, image FROM assets')
    return render_template('admin_assets.html', assets=assets)

@app.route('/admin/assets/add', methods=['GET', 'POST'])
def admin_assets_add():
    if request.method == 'POST':
        asset_id = generate_asset_id()
        name = request.form['name'].strip()
        description = request.form.get('description', '').strip()
        location = request.form.get('location', '').strip()

        file = request.files.get('image')
        image_url = ''

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            image_url = f"/static/images/{filename}"

        if not name:
            flash('资产名称是必填项', 'danger')
            return redirect(url_for('admin_assets_add'))

        # 插入数据库
        query_db('''
            INSERT OR REPLACE INTO assets (asset_id, name, description, location, image)
            VALUES (?, ?, ?, ?, ?)
        ''', (asset_id, name, description, location, image_url))

        flash(f'资产 {asset_id} 已保存！', 'success')
        return redirect(url_for('admin_assets'))

    return render_template('admin_assets_add.html')

@app.route('/admin/assets/edit/<asset_id>', methods=['GET', 'POST'])
def admin_assets_edit(asset_id):
    if request.method == 'POST':
        name = request.form['name'].strip()
        description = request.form.get('description', '').strip()
        location = request.form.get('location', '').strip()
        file = request.files.get('image')
        image_url = request.form.get('existing_image', '')

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            image_url = f"/static/images/{filename}"

        query_db('''
            UPDATE assets
            SET name = ?, description = ?, location = ?, image = ?
            WHERE asset_id = ?
        ''', (name, description, location, image_url, asset_id))

        flash(f'资产 {asset_id} 已更新！', 'success')
        return redirect(url_for('admin_assets'))

    asset = query_db("SELECT asset_id, name, description, location, image FROM assets WHERE asset_id=?", (asset_id,), one=True)
    if not asset:
        abort(404)
    return render_template('admin_assets_edit.html', asset=asset)

@app.route('/admin/assets/delete/<asset_id>', methods=['POST'])
def admin_assets_delete(asset_id):
    query_db("DELETE FROM assets WHERE asset_id=?", (asset_id,))
    flash(f'资产 {asset_id} 已删除！', 'warning')
    return redirect(url_for('admin_assets'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
