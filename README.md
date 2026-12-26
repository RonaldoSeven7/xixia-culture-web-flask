# Cultural Heritage Web Prototype（Flask + MySQL）

基于 Python Flask 与 MySQL 构建的文化遗产主题 Web 应用原型，包含多页面静态前端模板与基础用户认证接口（`bcrypt` 哈希）。

> **English Overview**: A lightweight Flask + MySQL web application prototype (`app/app.py`, 125 SLOC) paired with multi-page cultural heritage HTML templates and standalone frontend layout prototypes (`labs/`).

## 目录结构

- `app/`：Flask 后端入口（`app.py`）与 7 个主题页面模板（`index`、`history`、`art`、`artifacts`、`explore`、`news`、`writing`）
- `labs/`：独立 HTML/CSS 前端布局与组件练习模板

## 安装与运行

```bash
pip install -r requirements.txt
# 通过环境变量配置本地 MySQL 密码（Windows PowerShell 示例）
$env:MYSQL_PASSWORD = "your_mysql_password"
python app/app.py
```

## 最小数据库表结构参考

```sql
CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(64) NOT NULL UNIQUE,
  email VARCHAR(128) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  created_at DATETIME NOT NULL
);
```

## 已知局限与后续展望

- 本仓库**不包含**本地图片与视频资源；默认仅提供基础注册/登录路由与静态模板展示。
- 后续展望：将 HTML 模板迁入 Flask 标准 `templates/` 目录、补全 `.env.example` 与基础接口测试。
