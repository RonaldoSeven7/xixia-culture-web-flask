# Western Xia (Xixia) Culture Web App (Flask + MySQL)

西夏文化主题 Web 全栈课程大作业与平时 HTML 练习归集。

## 目录结构

- `app/`：Flask 后端入口（`app.py`）与多页面前端模板（历史、艺术、文物、文字、资讯等）
- `labs/`：Web 前端课程平时 HTML/CSS 练习页面

## 运行与配置说明

- 本仓库**不包含**本地图片与讲解视频资源。
- 数据库密码已改为从环境变量读取：启动前请设置 `MYSQL_PASSWORD`（默认占位符 `'your_mysql_password'`）。

## 后续展望

- 补充 `requirements.txt` 与 MySQL 建表 SQL 脚本。
- 整理静态资源目录规范并将 Flask 模板迁入标准 `templates/` 目录。
- 增加 `.env.example` 与基础注册/登录接口测试。

## 最小数据库表结构示例

基于 `app/app.py` 字段推导的最小建表参考（请在本地 MySQL 中执行）：

```sql
CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(64) NOT NULL UNIQUE,
  email VARCHAR(128) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  created_at DATETIME NOT NULL
);
```

- **展示材料待补充**：本地启动后的主要页面截图。
