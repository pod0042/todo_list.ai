# 前端开发计划

## 技术栈
- Vue 3 + Vite
- Element Plus（自定义主题）
- Vue Router（路由）
- Pinia（状态管理）
- Axios（HTTP）
- dayjs（日期处理）

## 设计调参（taste-skill）
| 旋钮 | 值 | 说明 |
|---|---|---|
| DESIGN_VARIANCE | 6 | 工具型应用，清晰为主，适度变化 |
| MOTION_INTENSITY | 5 | 页面切换、倒计时动感但不花哨 |
| VISUAL_DENSITY | 5 | 信息密度适中 |

## 项目结构
```
frontend/
├── index.html
├── vite.config.js
├── package.json
├── src/
│   ├── main.js
│   ├── App.vue
│   ├── styles/
│   │   ├── variables.css    # 主题色、圆角、间距 tokens
│   │   └── global.css       # 排版、动画、全局样式
│   ├── router/
│   │   └── index.js
│   ├── stores/
│   │   └── auth.js          # API Key 存储 + Axios 拦截器
│   ├── api/
│   │   ├── request.js       # Axios 实例
│   │   ├── auth.js
│   │   ├── todos.js
│   │   ├── events.js
│   │   ├── countdowns.js
│   │   ├── reminders.js
│   │   └── ai.js
│   ├── composables/
│   │   └── useCountdown.ts  # 实时倒计时逻辑
│   ├── components/
│   │   ├── AppLayout.vue    # 侧边栏 + 顶栏布局
│   │   ├── TodoDialog.vue
│   │   ├── EventDialog.vue
│   │   └── CountdownCard.vue
│   └── views/
│       ├── AuthView.vue     # 登录/注册
│       ├── DashboardView.vue # 控制台（时钟+概览）
│       ├── TodosView.vue    # 待办清单
│       ├── CalendarView.vue # 日历
│       ├── CountdownsView.vue # 倒计时
│       └── RemindersView.vue # 提醒
```

## 页面详情

### 1. AuthView — 登录/注册
- 注册表单（用户名）
- 注册成功后显示 API Key（仅显示一次）
- 已注册用户直接输入 API Key 进入
- 本地存储 API Key

### 2. DashboardView — 控制台
- 实时时钟显示（时分秒）
- 今日日期 + 星期
- 待办统计（总数 / 已完成 / 未完成）
- 最近的 5 个倒计时
- 今日到期的提醒

### 3. TodosView — 待办清单
- 表格 / 卡片列表
- 创建/编辑弹窗
- 一键标记完成
- 按分类筛选
- AI 分类按钮
- AI 建议按钮

### 4. CalendarView — 日历
- 月视图显示事件
- 点击日期创建事件
- 点击事件编辑/删除
- 颜色标记不同类型

### 5. CountdownsView — 倒计时
- 卡片列表
- 实时剩余时间（秒/分/时/天）
- 已过期显示特殊状态
- 创建/删除

### 6. RemindersView — 提醒
- 列表展示
- 标记已完成
- 按完成状态筛选
- 创建/编辑

## 开发顺序
```
第 1 步：项目初始化（Vite + 安装依赖 + 配置）
第 2 步：Axios 封装 + API Key 存储
第 3 步：AppLayout 布局（侧边栏 + 路由）
第 4 步：登录/注册页面
第 5 步：控制台页面（时钟 + 概览）
第 6 步：待办页面（CRUD + AI）
第 7 步：日历页面
第 8 步：倒计时页面
第 9 步：提醒页面
```

## 后端 API 对照
前端每个接口都对应后端已完成的 API，用 API Key 做 Bearer Token 认证。
