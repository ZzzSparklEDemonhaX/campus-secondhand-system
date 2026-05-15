# 测试结果记录

## 1. 自动化冒烟测试

执行日期：2026-05-13

执行命令：

```powershell
$env:DB_PORT='3307'
$env:DB_PASSWORD='Hsm20031022@'
python -B -m unittest discover -s tests -p 'test_*.py' -v
```

结果：

```text
test_admin_pages_render_after_login ... ok
test_dashboard_contains_trend_chart_canvases ... ok
test_public_pages_render ... ok

Ran 3 tests in 0.879s
OK
```

覆盖范围：

- 首页、登录页、注册页渲染
- 管理员登录后的后台首页、商品页、订单页、分类页渲染
- 最近 7 天订单数量与成交金额趋势图的页面挂载点存在性

## 2. 首页并发压测

执行日期：2026-05-13

执行命令：

```powershell
python -B scripts\load_test.py --url http://127.0.0.1:5000/ --requests 120 --concurrency 12
```

结果：

```text
url=http://127.0.0.1:5000/
requests=120
concurrency=12
success=120
failed=0
duration_seconds=0.592
throughput_rps=202.83
latency_avg_ms=57.20
latency_p95_ms=73.04
latency_max_ms=93.09
```

说明：

该结果来自本地开发环境下的首页轻量压测，用于课堂展示前的稳定性观察，不等同于正式生产环境基准测试。若后续面向真实校园用户部署，还应继续对搜索页、后台统计页和图片上传流程做专项压测。
