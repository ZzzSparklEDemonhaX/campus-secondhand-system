# 校园二手交易管理系统

这是一个用于数据库管理课程期末项目的 Flask + MySQL Web 系统，支持校园二手商品发布、浏览搜索、收藏留言、下单交易和管理员后台管理。

## 功能

- 用户注册、登录、退出
- 商品发布、编辑、下架
- 商品列表、分类筛选、关键词搜索
- 商品详情、收藏、留言、下单
- 我的商品、我的订单、卖出订单、我的收藏
- 管理员后台：统计、用户管理、分类管理、商品管理、订单管理
- 后台统计图表、最近 7 天趋势图、列表分页、商品审核、分类删除保护
- MySQL 外键、枚举状态、索引、视图、触发器、存储过程和多表关联查询
- 最小权限数据库账号脚本、数据库备份与恢复脚本、测试计划
- 路由模块化拆分，认证、商品、订单、个人中心和后台逻辑分文件维护
- 30 条中文示例商品数据、30 张不重复示例商品图片和图片上传
- 买家取消订单、卖家确认完成订单、管理员处理订单

## 目录结构

```text
campus-secondhand-system/
  app.py
  config.py
  requirements.txt
  README.md
  TEST_PLAN.md
  TEST_RESULTS.md
  start.ps1
  sql/
    schema.sql
    seed.sql
    security.sql
  routes/
    auth.py
    products.py
    orders.py
    me.py
    admin.py
    common.py
  scripts/
    backup.ps1
    restore.ps1
    load_test.py
  services/
    db.py
  tests/
    test_routes.py
  templates/
  static/
```

## 初始化数据库

先确认 MySQL 服务已启动，然后执行：

```bash
mysql -u root -p < sql/schema.sql
mysql -u root -p < sql/seed.sql
```

默认数据库名为 `campus_secondhand`。

如需创建项目专用的最小权限数据库账号，可在初始化后执行：

```bash
mysql -u root -p < sql/security.sql
```

`sql/security.sql` 会创建 `campus_app` 用户，并授予本项目所需的 `SELECT`、`INSERT`、`UPDATE`、`DELETE`、`EXECUTE` 权限。真实部署前请修改脚本中的默认密码，并通过环境变量配置应用连接该账号。

## 配置数据库连接

默认配置在 `config.py`：

```python
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = "123456"
DB_NAME = "campus_secondhand"
```

也可以通过环境变量覆盖：

```bash
set DB_USER=campus_app
set DB_PASSWORD=你的密码
```

## 安装和运行

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Windows 下也可以直接运行：

```powershell
.\start.ps1
```

浏览器打开：

```text
http://127.0.0.1:5000
```

## 演示账号

测试数据中的账号密码均为 `123456`：

- 管理员：`admin`
- 普通用户：`alice`
- 普通用户：`bob`

## 推荐演示流程

1. 使用 `alice / 123456` 登录，发布一个二手商品。
2. 退出后使用 `bob / 123456` 登录，搜索商品、查看详情、收藏和留言。
3. 使用 `bob` 对商品下单。
4. 使用卖家账号查看“卖出订单”，确认订单完成。
5. 使用 `admin / 123456` 登录后台，查看统计图表、分类统计、用户、商品和订单。

## 数据库展示点

- `v_product_detail`：商品详情聚合视图，展示商品、分类、卖家、收藏数和留言数。
- `v_category_stats`：分类统计视图，后台首页直接展示。
- `trg_order_after_insert`：订单创建后自动把商品状态更新为 `sold`。
- `sp_category_product_stats()`：分类商品统计存储过程。
- `idx_products_title`、`idx_products_category_status`、`idx_products_status_created`：支持搜索、分类和状态筛选。

## 备份与恢复

备份数据库：

```powershell
.\scripts\backup.ps1
```

恢复数据库：

```powershell
.\scripts\restore.ps1 -InputFile .\backups\campus_secondhand-20260512_120000.sql
```

脚本默认读取 `DB_HOST`、`DB_PORT`、`DB_USER`、`DB_PASSWORD`、`DB_NAME` 环境变量，也可以通过参数传入。

## 测试计划

`TEST_PLAN.md` 中整理了功能测试、权限测试、数据库完整性测试和简单负载观察项，可用于课程验收和课堂演示前检查。最近一次自动化测试和首页并发压测结果记录在 `TEST_RESULTS.md`。

运行自动化测试：

```powershell
python -B -m unittest discover -s tests -p 'test_*.py' -v
```

运行首页轻量压测：

```powershell
python -B scripts\load_test.py --url http://127.0.0.1:5000/ --requests 120 --concurrency 12
```
