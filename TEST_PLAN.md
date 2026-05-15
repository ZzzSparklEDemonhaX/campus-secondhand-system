# 校园二手交易管理系统测试计划

## 测试目标

验证系统在数据库、服务器端和浏览器端的主要流程是否稳定，重点检查权限控制、数据完整性、订单状态流转和后台统计结果。

## 基础环境

- Python 3.11
- Flask 3.x
- MySQL 8.x
- 数据库：campus_secondhand
- 演示账号：admin / alice / bob，密码均为 123456

## 功能测试用例

| 编号 | 测试内容 | 操作步骤 | 预期结果 |
| --- | --- | --- | --- |
| T01 | 首页访问 | 打开 `/` | 返回 200，展示在售商品、分类和统计数据 |
| T02 | 关键词搜索 | 在首页输入商品关键词 | 仅展示标题或描述匹配的在售商品 |
| T03 | 分类筛选 | 点击某一商品分类 | 仅展示该分类下的在售商品 |
| T04 | 正常登录 | 使用 alice / 123456 登录 | 登录成功，显示个人功能入口 |
| T05 | 错误密码 | 使用错误密码登录 | 登录失败并显示提示 |
| T06 | 禁用账号 | 管理员禁用 bob 后登录 bob | bob 无法登录 |
| T07 | 发布商品 | alice 发布商品并上传图片 | products 表新增记录，状态为 on_sale |
| T08 | 编辑商品 | alice 编辑自己发布的商品 | 商品详情展示更新后的数据 |
| T09 | 非卖家编辑 | bob 直接访问 alice 商品编辑地址 | 返回 403 |
| T10 | 收藏商品 | bob 收藏 alice 的商品 | favorites 表新增记录；重复收藏不会产生重复数据 |
| T11 | 商品留言 | bob 在商品详情页留言 | comments 表新增记录并显示在详情页 |
| T12 | 禁止自购 | alice 购买自己发布的商品 | 系统拒绝下单 |
| T13 | 创建订单 | bob 购买 alice 的在售商品 | orders 表新增记录，触发器将商品状态改为 sold |
| T14 | 取消订单 | bob 取消未完成订单 | 订单变为 cancelled，商品恢复 on_sale |
| T15 | 确认完成 | alice 确认卖出订单完成 | 订单变为 completed，商品保持 sold |
| T16 | 管理员后台 | admin 访问 `/admin` | 展示统计图表、最近订单和分类统计 |
| T17 | 分类删除保护 | 删除仍有商品的分类 | 系统拒绝删除并给出提示 |
| T18 | 商品审核 | 管理员审核 pending 商品 | 商品状态变为 on_sale |
| T19 | 分页测试 | 首页或后台列表翻页 | 数据分页显示，筛选条件保持有效 |
| T20 | 备份恢复 | 执行 backup.ps1 与 restore.ps1 | 能生成备份文件并恢复数据库 |

## 数据库完整性测试

1. 插入重复 username，应受到 users.username 唯一约束限制。
2. 插入不存在 seller_id 的商品，应受到 products 外键约束限制。
3. 同一用户重复收藏同一商品，应受到 favorites 唯一约束限制。
4. 插入订单后，检查 `trg_order_after_insert` 是否自动更新商品状态。
5. 查询 `v_category_stats`，确认分类统计与 products 表数据一致。

## 简单负载观察

课程演示环境下，可直接运行项目内置压测脚本：

```powershell
python -B scripts\load_test.py --url http://127.0.0.1:5000/ --requests 120 --concurrency 12
```

自动化冒烟测试可运行：

```powershell
python -B -m unittest discover -s tests -p 'test_*.py' -v
```

真实部署时建议进一步使用 ApacheBench、wrk 或 JMeter 对首页、搜索接口、后台统计页和图片上传流程进行专项并发测试。实际执行结果见 `TEST_RESULTS.md`。
