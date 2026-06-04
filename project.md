# AI Todo List

基于 FastAPI 的智能待办清单应用，支持接入 OpenAI 兼容的国产大模型，含日历、倒计时、提醒功能。

## 技术栈

| 类别 | 选型 |
|---|---|
| 语言 | Python 3.14+ |
| Web 框架 | FastAPI |
| ASGI 服务器 | Uvicorn |
| 数据库 | SQLite + SQLAlchemy (async) |
| 迁移 | Alembic |
| 认证 | API Key (JWT-based, python-jose) |
| AI 接入 | OpenAI SDK（设置 `base_url` 切换国产模型） |
| 数据校验 | Pydantic v2 |
| 配置 | python-dotenv / pydantic-settings |
| 测试 | pytest + httpx |
| 其他 | python-dotenv |

### 支持的 AI 模型

通过 `.env` 配置 `AI_BASE_URL` 一键切换：

| 模型 | base_url |
|---|---|
| DeepSeek | `https://api.deepseek.com` |
| 阿里通义千问 Qwen | `https://dashscope.aliyuncs.com/compatible-mode/v1` |
| 智谱 GLM | `https://open.bigmodel.cn/api/paas/v4` |
| 月之暗面 Moonshot | `https://api.moonshot.cn/v1` |
| 字节豆包 | `https://ark.cn-beijing.volces.com/api/v3` |
| 阶跃星辰 StepFun | `https://api.stepfun.com/v1` |
| OpenAI | `https://api.openai.com/v1` |

## 功能需求

### Todo 核心 CRUD
- 创建、查看、更新、删除待办事项
- 字段：id, title, description, completed, due_date, category, created_at, updated_at
- 分页列表、按完成状态 / 分类筛选

### API Key 认证
- 用户注册后生成专属 API Key
- 请求头 `Authorization: Bearer <api_key>` 鉴权
- API Key 可轮换（rotate）

### 日历事件管理（独立于 Todo）
- 创建、查看、更新、删除日历事件
- 字段：id, title, description, start_time, end_time(optional), color, all_day, created_at, updated_at
- 支持按日期范围筛选

### 倒计时
- 独立倒计时：设定目标时间，查看剩余时间
- Todo 截止倒计时：基于 due_date 计算
- 事件倒计时：基于 start_time 计算

### 提醒（数据层）
- 关联 Todo 或日历事件，设定提醒时间
- 暂不实现推送通知，仅提供数据模型和 API

### AI 辅助功能（需用户提供自有 AI API Key）
- 智能分类：将待办事项自动归类（工作/个人/学习…）
- 智能建议：根据标题推荐子任务或截止时间

## 项目结构

```
todo_list/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI 入口
│   ├── config.py               # 配置管理
│   ├── database.py             # 数据库引擎 & session
│   ├── dependencies.py         # 依赖注入（鉴权等）
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── todo.py
│   │   ├── calendar_event.py
│   │   ├── countdown.py
│   │   └── reminder.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── todo.py
│   │   ├── calendar_event.py
│   │   ├── countdown.py
│   │   └── reminder.py
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── todos.py
│   │   ├── events.py
│   │   ├── countdowns.py
│   │   ├── reminders.py
│   │   └── ai.py
│   └── services/
│       ├── __init__.py
│       ├── auth.py
│       ├── todo.py
│       ├── calendar.py
│       ├── countdown.py
│       ├── reminder.py
│       └── ai.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_todos.py
│   ├── test_events.py
│   ├── test_countdowns.py
│   ├── test_reminders.py
│   └── test_ai.py
├── alembic/
├── .env.example
├── requirements.txt
├── project.md
└── README.md
```

## 数据模型

### User
| 字段 | 类型 | 说明 |
|---|---|---|
| id | UUID (PK) | 主键 |
| username | str (unique) | 用户名 |
| api_key_hash | str | 已哈希的 API Key |
| created_at | datetime | 创建时间 |

### Todo
| 字段 | 类型 | 说明 |
|---|---|---|
| id | UUID (PK) | 主键 |
| user_id | UUID (FK → User) | 所属用户 |
| title | str | 标题 |
| description | str (optional) | 描述 |
| completed | bool (default False) | 是否完成 |
| category | str (optional) | AI 自动分类 |
| due_date | datetime (optional) | 截止时间 |
| created_at | datetime | 创建时间 |
| updated_at | datetime | 更新时间 |

### CalendarEvent
| 字段 | 类型 | 说明 |
|---|---|---|
| id | UUID (PK) | 主键 |
| user_id | UUID (FK → User) | 所属用户 |
| title | str | 标题 |
| description | str (optional) | 描述 |
| start_time | datetime | 开始时间 |
| end_time | datetime (optional) | 结束时间 |
| color | str (optional) | 颜色标记 |
| all_day | bool (default False) | 是否全天事件 |
| created_at | datetime | 创建时间 |
| updated_at | datetime | 更新时间 |

### Countdown
| 字段 | 类型 | 说明 |
|---|---|---|
| id | UUID (PK) | 主键 |
| user_id | UUID (FK → User) | 所属用户 |
| title | str | 标题 |
| target_time | datetime | 目标时间 |
| note | str (optional) | 备注 |
| created_at | datetime | 创建时间 |

### Reminder
| 字段 | 类型 | 说明 |
|---|---|---|
| id | UUID (PK) | 主键 |
| user_id | UUID (FK → User) | 所属用户 |
| title | str | 标题 |
| remind_at | datetime | 提醒时间 |
| todo_id | UUID (FK → Todo, optional) | 关联 Todo |
| event_id | UUID (FK → CalendarEvent, optional) | 关联事件 |
| completed | bool (default False) | 是否已提醒 |
| created_at | datetime | 创建时间 |

## API 接口设计

### 认证
| 方法 | 路径 | 说明 | 认证 |
|---|---|---|---|
| POST | `/api/v1/auth/register` | 注册用户 | 否 |
| POST | `/api/v1/auth/rotate-key` | 轮换 API Key | 是 |

### Todo
| 方法 | 路径 | 说明 | 认证 |
|---|---|---|---|
| GET | `/api/v1/todos` | 待办列表（分页+筛选） | 是 |
| POST | `/api/v1/todos` | 创建待办 | 是 |
| GET | `/api/v1/todos/{id}` | 查看详情 | 是 |
| PUT | `/api/v1/todos/{id}` | 更新待办 | 是 |
| DELETE | `/api/v1/todos/{id}` | 删除待办 | 是 |
| GET | `/api/v1/todos/{id}/countdown` | 截止倒计时 | 是 |

### 日历事件
| 方法 | 路径 | 说明 | 认证 |
|---|---|---|---|
| GET | `/api/v1/events` | 事件列表（按日期范围筛选） | 是 |
| POST | `/api/v1/events` | 创建事件 | 是 |
| GET | `/api/v1/events/{id}` | 查看详情 | 是 |
| PUT | `/api/v1/events/{id}` | 更新事件 | 是 |
| DELETE | `/api/v1/events/{id}` | 删除事件 | 是 |
| GET | `/api/v1/events/{id}/countdown` | 开始倒计时 | 是 |

### 倒计时
| 方法 | 路径 | 说明 | 认证 |
|---|---|---|---|
| GET | `/api/v1/countdowns` | 倒计时列表 | 是 |
| POST | `/api/v1/countdowns` | 创建倒计时 | 是 |
| GET | `/api/v1/countdowns/{id}` | 详情（含剩余时间） | 是 |
| DELETE | `/api/v1/countdowns/{id}` | 删除倒计时 | 是 |

### 提醒
| 方法 | 路径 | 说明 | 认证 |
|---|---|---|---|
| GET | `/api/v1/reminders` | 提醒列表 | 是 |
| POST | `/api/v1/reminders` | 创建提醒 | 是 |
| PUT | `/api/v1/reminders/{id}` | 更新提醒 | 是 |
| DELETE | `/api/v1/reminders/{id}` | 删除提醒 | 是 |

### AI
| 方法 | 路径 | 说明 | 认证 |
|---|---|---|---|
| POST | `/api/v1/ai/classify` | 智能分类 | 是 |
| POST | `/api/v1/ai/suggest` | 智能建议 | 是 |

## 非功能性需求
- 异步请求处理
- 用户 API Key 与 AI API Key 分离
- SQLite 无需额外安装数据库
- 启动即用，最少配置
- 所有 API 返回统一格式：`{ "code": 0, "message": "ok", "data": ... }`
