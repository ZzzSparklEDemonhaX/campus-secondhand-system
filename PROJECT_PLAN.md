# 校园二手交易管理系统项目规划

## 1. 项目定位

本项目面向数据库管理课程期末展示，主题为“校园二手交易管理系统”。系统使用 MySQL 存储核心业务数据，Python Flask 实现后端服务，HTML/CSS/JavaScript 实现前端交互。

系统目标是完成一个可演示、可交互、数据关系清晰的数据库管理系统，重点展示数据库建模、增删改查、关联查询、权限区分、状态流转和统计分析。

## 2. 技术栈

- 后端：Python 3 + Flask
- 数据库：MySQL 8.x
- 数据库连接：PyMySQL
- 前端：HTML + CSS + JavaScript + Bootstrap 5
- 模板引擎：Jinja2
- 密码处理：Werkzeug password hash
- 项目运行：本地 Flask 开发服务器

## 3. 用户角色

### 普通用户

- 注册和登录
- 浏览商品
- 按关键词和分类搜索商品
- 发布二手商品
- 编辑、下架自己的商品
- 查看商品详情
- 收藏商品
- 对商品留言
- 下单购买商品
- 查看自己的订单

### 管理员

- 登录后台
- 管理用户
- 管理商品分类
- 审核或下架违规商品
- 查看订单记录
- 查看系统统计数据

## 4. 核心功能范围

### 必做功能

1. 用户注册、登录、退出
2. 商品分类管理
3. 商品发布、修改、删除或下架
4. 商品列表、详情、搜索、分类筛选
5. 商品收藏
6. 商品留言
7. 订单创建和订单状态查看
8. 管理员后台
9. 首页统计数据展示

### 加分功能

1. 商品图片上传
2. 管理员审核商品
3. 热门商品排行
4. 用户发布数量和成交数量统计
5. 数据库视图、触发器或存储过程演示

## 5. 数据库设计

### users 用户表

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | INT PK AUTO_INCREMENT | 用户 ID |
| username | VARCHAR(50) UNIQUE | 用户名 |
| password_hash | VARCHAR(255) | 加密密码 |
| phone | VARCHAR(20) | 联系电话 |
| email | VARCHAR(100) | 邮箱 |
| role | ENUM('user','admin') | 用户角色 |
| status | ENUM('active','disabled') | 账号状态 |
| created_at | DATETIME | 注册时间 |

### categories 商品分类表

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | INT PK AUTO_INCREMENT | 分类 ID |
| name | VARCHAR(50) UNIQUE | 分类名称 |
| description | VARCHAR(255) | 分类描述 |

### products 商品表

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | INT PK AUTO_INCREMENT | 商品 ID |
| seller_id | INT FK users(id) | 卖家 ID |
| category_id | INT FK categories(id) | 分类 ID |
| title | VARCHAR(100) | 商品标题 |
| description | TEXT | 商品描述 |
| price | DECIMAL(10,2) | 商品价格 |
| image_path | VARCHAR(255) | 商品图片 |
| status | ENUM('pending','on_sale','sold','offline') | 商品状态 |
| created_at | DATETIME | 发布时间 |
| updated_at | DATETIME | 更新时间 |

### orders 订单表

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | INT PK AUTO_INCREMENT | 订单 ID |
| product_id | INT FK products(id) | 商品 ID |
| buyer_id | INT FK users(id) | 买家 ID |
| seller_id | INT FK users(id) | 卖家 ID |
| total_price | DECIMAL(10,2) | 订单金额 |
| status | ENUM('created','paid','completed','cancelled') | 订单状态 |
| created_at | DATETIME | 创建时间 |

### favorites 收藏表

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | INT PK AUTO_INCREMENT | 收藏 ID |
| user_id | INT FK users(id) | 用户 ID |
| product_id | INT FK products(id) | 商品 ID |
| created_at | DATETIME | 收藏时间 |

### comments 留言表

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| id | INT PK AUTO_INCREMENT | 留言 ID |
| product_id | INT FK products(id) | 商品 ID |
| user_id | INT FK users(id) | 留言用户 |
| content | TEXT | 留言内容 |
| created_at | DATETIME | 留言时间 |

## 6. 页面规划

### 前台页面

1. 登录页：用户名、密码登录
2. 注册页：创建普通用户账号
3. 首页：商品搜索、分类筛选、商品卡片列表、统计数据
4. 商品详情页：商品信息、卖家信息、留言区、收藏、下单按钮
5. 发布商品页：填写商品信息、选择分类、上传图片
6. 我的商品页：查看已发布商品，支持编辑和下架
7. 我的订单页：查看购买记录和订单状态
8. 我的收藏页：查看收藏商品

### 后台页面

1. 管理后台首页：用户数、商品数、订单数、成交额统计
2. 用户管理：查看用户、禁用用户
3. 分类管理：新增、修改、删除分类
4. 商品管理：审核、下架商品
5. 订单管理：查看所有订单

## 7. 后端路由规划

### 认证模块

- `GET /login` 登录页
- `POST /login` 登录提交
- `GET /register` 注册页
- `POST /register` 注册提交
- `GET /logout` 退出登录

### 商品模块

- `GET /` 首页商品列表
- `GET /products/<id>` 商品详情
- `GET /products/new` 发布商品页
- `POST /products/new` 发布商品提交
- `GET /products/<id>/edit` 编辑商品页
- `POST /products/<id>/edit` 编辑商品提交
- `POST /products/<id>/offline` 下架商品

### 互动模块

- `POST /products/<id>/favorite` 收藏或取消收藏
- `POST /products/<id>/comments` 添加留言
- `POST /products/<id>/orders` 创建订单

### 用户中心

- `GET /me/products` 我的商品
- `GET /me/orders` 我的订单
- `GET /me/favorites` 我的收藏

### 管理后台

- `GET /admin` 后台首页
- `GET /admin/users` 用户管理
- `POST /admin/users/<id>/toggle` 启用或禁用用户
- `GET /admin/categories` 分类管理
- `POST /admin/categories` 新增分类
- `POST /admin/categories/<id>/edit` 修改分类
- `POST /admin/categories/<id>/delete` 删除分类
- `GET /admin/products` 商品管理
- `POST /admin/products/<id>/approve` 审核商品
- `POST /admin/products/<id>/offline` 下架商品
- `GET /admin/orders` 订单管理

## 8. 项目目录规划

```text
campus-secondhand-system/
  app.py
  config.py
  requirements.txt
  README.md
  PROJECT_PLAN.md
  sql/
    schema.sql
    seed.sql
  static/
    css/
      style.css
    js/
      app.js
    uploads/
  templates/
    base.html
    index.html
    login.html
    register.html
    product_detail.html
    product_form.html
    my_products.html
    my_orders.html
    my_favorites.html
    admin/
      dashboard.html
      users.html
      categories.html
      products.html
      orders.html
  services/
    db.py
```

## 9. 开发步骤

### 第一阶段：项目初始化

1. 创建 Flask 项目结构
2. 编写 `requirements.txt`
3. 编写 MySQL 连接配置
4. 创建数据库初始化脚本 `schema.sql`
5. 创建测试数据脚本 `seed.sql`

### 第二阶段：基础后端

1. 实现数据库连接工具
2. 实现用户注册和登录
3. 实现登录态和权限控制
4. 实现管理员账号初始化

### 第三阶段：商品功能

1. 实现商品列表和搜索
2. 实现商品详情
3. 实现商品发布
4. 实现商品编辑和下架
5. 实现图片上传

### 第四阶段：交易和互动

1. 实现收藏功能
2. 实现留言功能
3. 实现订单创建
4. 实现我的订单、我的收藏、我的商品页面

### 第五阶段：管理后台

1. 实现后台统计页
2. 实现用户管理
3. 实现分类管理
4. 实现商品审核和下架
5. 实现订单管理

### 第六阶段：美化和演示

1. 统一页面导航和样式
2. 补充测试数据
3. 优化提示信息和跳转流程
4. 准备演示账号和演示步骤
5. 编写 README 运行说明

## 10. 一天开发排期

| 时间 | 任务 |
| --- | --- |
| 09:00-10:00 | 建库建表、项目初始化 |
| 10:00-12:00 | 登录注册、首页、商品列表 |
| 13:00-15:00 | 商品发布、详情、编辑、下架 |
| 15:00-17:00 | 收藏、留言、订单 |
| 17:00-19:00 | 管理后台 |
| 19:00-20:30 | 页面美化、测试数据 |
| 20:30-21:30 | README、演示流程、查漏补缺 |

## 11. 演示流程

1. 打开首页，展示商品列表、搜索和分类筛选
2. 注册普通用户并登录
3. 发布一个二手商品
4. 切换到另一个用户，浏览商品详情
5. 收藏商品并留言
6. 创建订单
7. 查看我的订单和我的收藏
8. 管理员登录后台
9. 查看系统统计数据
10. 管理商品、分类、用户和订单

## 12. 数据库课程展示重点

- 使用主键、外键保证实体关系
- 使用唯一约束保证用户名、分类名不重复
- 使用枚举状态字段表达商品和订单状态
- 使用关联查询展示商品、卖家、分类、留言、订单
- 使用统计查询展示用户数、商品数、订单数、成交额
- 可扩展视图或触发器用于展示数据库高级特性

## 13. 优先级控制

若时间紧张，优先完成：

1. 登录注册
2. 商品增删改查
3. 商品搜索和分类
4. 下单
5. 管理后台基础列表

若时间充足，再补充：

1. 图片上传
2. 收藏
3. 留言
4. 商品审核
5. 统计图表

