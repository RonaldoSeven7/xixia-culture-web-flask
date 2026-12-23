from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import bcrypt
import re
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 数据库配置
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': os.getenv('MYSQL_PASSWORD', 'your_mysql_password'),  # 通过环境变量 MYSQL_PASSWORD 配置
    'database': 'xixia_culture'
}

# 创建数据库连接
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

# 验证邮箱格式
def validate_email(email):
    pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
    return re.match(pattern, email) is not None

# 验证用户名格式
def validate_username(username):
    pattern = r'^[a-zA-Z0-9_]{3,20}$'
    return re.match(pattern, username) is not None

# 验证密码格式
def validate_password(password):
    if len(password) < 6 or len(password) > 20:
        return False
    return bool(re.search(r'[a-zA-Z]', password) and re.search(r'\d', password))

# 注册API
@app.route('/api/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username', '').strip()
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')

        # 验证输入
        if not username or not email or not password:
            return jsonify({'success': False, 'message': '所有字段都是必填的'}), 400

        if not validate_username(username):
            return jsonify({'success': False, 'message': '用户名长度3-20位，只能包含字母、数字和下划线'}), 400

        if not validate_email(email):
            return jsonify({'success': False, 'message': '请输入有效的邮箱地址'}), 400

        if not validate_password(password):
            return jsonify({'success': False, 'message': '密码必须6-20位，包含字母和数字'}), 400

        conn = get_db_connection()
        cursor = conn.cursor()

        # 检查用户名是否已存在
        cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
        if cursor.fetchone():
            return jsonify({'success': False, 'message': '用户名已被使用'}), 409

        # 检查邮箱是否已存在
        cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
        if cursor.fetchone():
            return jsonify({'success': False, 'message': '邮箱已被注册'}), 409

        # 加密密码
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

        # 插入新用户
        cursor.execute("""
            INSERT INTO users (username, email, password, created_at) 
            VALUES (%s, %s, %s, %s)
        """, (username, email, hashed_password, datetime.now()))

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({'success': True, 'message': '注册成功！'}), 201

    except Exception as e:
        print(f"Registration error: {e}")
        return jsonify({'success': False, 'message': '服务器错误，请稍后重试'}), 500

# 登录API
@app.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        identifier = data.get('identifier', '').strip()  # 用户名或邮箱
        password = data.get('password', '')

        if not identifier or not password:
            return jsonify({'success': False, 'message': '请输入用户名和密码'}), 400

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # 查找用户（通过用户名或邮箱）
        cursor.execute("""
            SELECT id, username, email, password, created_at 
            FROM users 
            WHERE username = %s OR email = %s
        """, (identifier, identifier))

        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if not user:
            return jsonify({'success': False, 'message': '用户名或密码错误'}), 401

        # 验证密码
        if not bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
            return jsonify({'success': False, 'message': '用户名或密码错误'}), 401

        # 返回用户信息（不包含密码）
        user_info = {
            'id': user['id'],
            'username': user['username'],
            'email': user['email'],
            'created_at': user['created_at'].isoformat()
        }

        return jsonify({
            'success': True,
            'message': '登录成功！',
            'user': user_info
        }), 200

    except Exception as e:
        print(f"Login error: {e}")
        return jsonify({'success': False, 'message': '服务器错误，请稍后重试'}), 500

# 找回密码API（简单实现）
@app.route('/api/forgot-password', methods=['POST'])
def forgot_password():
    try:
        data = request.get_json()
        email = data.get('email', '').strip().lower()

        if not email or not validate_email(email):
            return jsonify({'success': False, 'message': '请输入有效的邮箱地址'}), 400

        conn = get_db_connection()
        cursor = conn.cursor()

        # 检查邮箱是否存在
        cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if not user:
            return jsonify({'success': False, 'message': '该邮箱尚未注册'}), 404

        # 这里应该发送真实的重置邮件，现在只是模拟
        return jsonify({
            'success': True,
            'message': '密码重置链接已发送到您的邮箱，请查收！'
        }), 200

    except Exception as e:
        print(f"Forgot password error: {e}")
        return jsonify({'success': False, 'message': '服务器错误，请稍后重试'}), 500

# 检查服务器状态
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'OK', 'message': '服务器运行正常'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)