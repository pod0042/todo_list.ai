# AI Todo List

基于 FastAPI 的多功能待办与日程管理后端。支持待办清单、日历事件、倒计时、提醒管理，可接入任意 OpenAI 兼容的大模型。

## 技术栈

| 层 | 选型 |
|---|---|
| 语言 | Python 3.14+ |
| Web 框架 | FastAPI (async) |
| ASGI 服务器 | Uvicorn |
| ORM | SQLAlchemy 2.0 (async) + aiosqlite |
| 迁移 | Alembic |
| 认证 | JWT (python-jose) |
| AI | OpenAI SDK（改 `base_url` 切国产模型） |
| 校验 | Pydantic v2 |
| 测试 | pytest + pytest-asyncio + httpx |
| 配置 | pydantic-settings + .env |

## 快速开始

```bash
.venv\Scripts\activate
copy .env.example .env
uvicorn app.main:app --reload
# http://localhost:8000/docs
```

## 项目结构

```
todo_list/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── dependencies.py
│   ├── models/          # User, Todo, CalendarEvent, Countdown, Reminder
│   ├── schemas/         # Pydantic + 统一响应 ApiResponse[T]
│   ├── services/        # 业务逻辑
│   └── routers/         # 路由
├── tests/               # 18 tests passed
├── alembic/
├── vibe-coding.md       # AI 接手的快速入门文档
├── .env.example
└── requirements.txt
```

## 开发工作流

```
建 model → 建 schema → 写 service → 写 router → 写 test → 生成 migration
```

```bash
.venv\Scripts\pytest tests\ -v
.venv\Scripts\alembic revision --autogenerate -m "xxx"
.venv\Scripts\alembic upgrade head
```

## 可以优化的地方

### 性能
- **连接池**：当前单连接，生产可配置 pool_size + max_overflow
- **游标分页**：数据量大时 OFFSET 分页效率低，可改用 keyset pagination
- **N+1 查询**：Reminder 关联查询未加 eager load，可加 `selectinload`
- **数据库**：SQLite 写串行，生产建议换 PostgreSQL

### 安全
- **限流**：注册接口防刷
- **密码算法**：SHA256 可升级 bcrypt/argon2
- **日志脱敏**：不记录 API Key
- **配置校验**：启动时检查 SECRET_KEY 是否默认值

### 代码质量
- **类型注解**：补充完整类型签名，引入 mypy/pyright
- **统一异常**：Service 层定义自定义异常，减少 router 层重复 try
- **中间件**：可加请求耗时、统一错误日志中间件

### 可观测性
- **结构化日志**：structlog 或 loguru
- **健康检查**：`/health` 端点
- **Metrics**：Prometheus + OpenTelemetry

## 可以增加的功能

### 核心增强
- **邮箱密码登录**：替代仅 API Key 认证
- **分享协作**：Todo/事件分享给其他用户
- **标签系统**：多对多标签，替代单 category
- **重复事件**：RRULE 规则
- **附件上传**：Todo 支持文件
- **全文搜索**：标题+描述

### 提醒通知（当前仅数据层）
- **WebSocket 推送**：实时推送到客户端
- **邮件通知**：SMTP 集成
- **钉钉/企微 Webhook**
- **定时任务**：后台扫描到期提醒

### AI 增强
- **自然语言创建**：一句话创建 Todo，AI 自动解析
- **智能排序**：按优先级+截止时间推荐顺序
- **周报生成**：自动汇总完成情况
- **情绪分析**：根据描述推荐合适分类

### 附加功能
- **看板模式**：待办/进行中/完成
- **番茄钟**：Pomodoro 计时器
- **习惯追踪**：周期性打卡
- **时间线**：统一视图
- **数据导出**：CSV / JSON / iCalendar
- **Docker 化**：Dockerfile + compose
- **CI/CD**：GitHub Actions
- **前端界面**：Vue / React 管理面板
