# Vibe Coding — AI Todo List

给 AI 阅读的项目概要，方便快速理解上下文并接手开发。

## 这是什么

基于 FastAPI 的多功能待办与日程管理后端。支持待办清单、日历事件、倒计时、提醒，可接入任意 OpenAI 兼容的大模型（DeepSeek / 通义千问 / GLM）。

## 一句话描述

> 一个异步 Python 后端，用户注册后拿到 API Key，通过 Bearer Token 认证，对 Todo、日历事件、倒计时、提醒做 CRUD，还能让 AI 帮忙分类和建议。

## 技术选型

- **FastAPI** (async) + **Uvicorn**
- **SQLAlchemy 2.0** (async) + **aiosqlite**
- **Alembic** 管理数据库迁移
- **JWT** (python-jose) 做 API Key 认证
- **OpenAI SDK** 调 AI（改 `base_url` 即可换国产模型）
- **pydantic-settings** 管理配置
- **pytest** + **httpx** 做测试

## 项目结构速览

```
todo_list/
├── app/
│   ├── main.py              # 入口，生命周期里自动建表
│   ├── config.py            # 所有配置集中在这里
│   ├── database.py          # 异步引擎 + session 工厂 + Base
│   ├── dependencies.py      # get_current_user 鉴权
│   ├── models/              # 5 个 ORM 模型
│   ├── schemas/             # Pydantic 模型（含统一响应包装）
│   ├── services/            # 纯业务逻辑，不依赖 FastAPI
│   └── routers/             # 路由层，薄薄一层调用 service
├── tests/                   # 18 个测试，全部通过
├── alembic/                 # 迁移脚本
└── .env.example
```

## 关键设计决策

### 认证方式
- 注册时生成 JWT 作为 API Key，仅返回一次
- JWT payload：`sub` (user_id), `exp` (过期), `jti` (唯一ID)
- API Key 轮换时更新 hash，旧 key 立即失效
- 请求头 `Authorization: Bearer <api_key>`

### 数据流
```
models (ORM 表) → schemas (Pydantic 校验) → services (业务逻辑) → routers (路由)
```

### 响应格式
所有 API 统一返回：`{ "code": 0, "message": "ok", "data": ... }`

### 数据库
- SQLite 开箱即用，无需额外安装
- 生产建议换 PostgreSQL

### AI
- 客户端懒加载（`lru_cache`），不配 key 也不报错
- 调用 AI 接口时 key 为空才返回 400

## 数据模型关系

```
User ──┬── Todo ──── Reminder (optional)
       ├── CalendarEvent ── Reminder (optional)
       ├── Countdown
       └── Reminder
```

所有子表通过 `user_id` 外键关联 User，级联删除。

## API 路由（共 29 条）

### 认证（无需 Token）
| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/v1/auth/register` | 注册 → 返回 api_key |
| POST | `/api/v1/auth/rotate-key` | 轮换 API Key |

### Todo
| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/v1/todos` | 分页列表，支持 `?completed=&category=` |
| POST | `/api/v1/todos` | 创建 |
| GET | `/api/v1/todos/{id}` | 详情 |
| PUT | `/api/v1/todos/{id}` | 更新 |
| DELETE | `/api/v1/todos/{id}` | 删除 |

### 日历事件
| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/v1/events` | 列表，支持 `?start_from=&end_to=` |
| POST | `/api/v1/events` | 创建 |
| GET/PUT/DELETE | `/api/v1/events/{id}` | 详情/更新/删除 |

### 倒计时
| 方法 | 路径 | 说明 |
|---|---|---|
| GET/POST | `/api/v1/countdowns` | 列表/创建 |
| GET/DELETE | `/api/v1/countdowns/{id}` | 详情(含 remaining_seconds)/删除 |
| GET | `/api/v1/countdowns/todo/{todo_id}` | 计算 Todo 截止剩余时间 |
| GET | `/api/v1/countdowns/event/{event_id}` | 计算事件开始剩余时间 |

### 提醒
| 方法 | 路径 | 说明 |
|---|---|---|
| GET/POST | `/api/v1/reminders` | 列表/创建 |
| PUT/DELETE | `/api/v1/reminders/{id}` | 更新/删除 |

### AI
| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/v1/ai/classify` | 智能分类（Work/Personal/Study/Health/Finance/Other） |
| POST | `/api/v1/ai/suggest` | 智能建议（子任务+截止时间） |

## 测试

```bash
.venv\Scripts\pytest tests\ -v   # 18 passed
```

测试用内存 SQLite，每个测试独立 session，自动覆盖 `get_db` 依赖。

## 开发新功能的工作流

```
建 model → 建 schema → 写 service → 写 router → 写 test → 生成 migration
```

## 数据库迁移

```bash
.venv\Scripts\alembic revision --autogenerate -m "xxx"
.venv\Scripts\alembic upgrade head
.venv\Scripts\alembic downgrade -1
```
