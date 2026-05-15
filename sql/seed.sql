USE campus_secondhand;

INSERT INTO users (username, password_hash, phone, email, role) VALUES
('admin', 'pbkdf2:sha256:1000000$campusdemo$9c31ed332f7d6a5f0bd706faae2a19951ae54f2e60dbc76bb1090f1bde82cbe8', '13800000000', 'admin@example.com', 'admin'),
('alice', 'pbkdf2:sha256:1000000$campusdemo$9c31ed332f7d6a5f0bd706faae2a19951ae54f2e60dbc76bb1090f1bde82cbe8', '13800000001', 'alice@example.com', 'user'),
('bob', 'pbkdf2:sha256:1000000$campusdemo$9c31ed332f7d6a5f0bd706faae2a19951ae54f2e60dbc76bb1090f1bde82cbe8', '13800000002', 'bob@example.com', 'user');

INSERT INTO categories (name, description) VALUES
('教材资料', '课程教材、复习笔记、考试资料和学习用书'),
('数码电子', '鼠标、键盘、耳机、扩展坞和电脑配件'),
('宿舍生活', '台灯、收纳、床边置物、窗帘和宿舍小家电'),
('运动户外', '球类、健身用品、骑行装备和运动器材'),
('服饰鞋包', '背包、衣物、鞋子和日常出行用品');

INSERT INTO products (seller_id, category_id, title, description, price, image_path, status) VALUES
(2, 1, '数据库系统教材', '九成新，配有课堂重点标注，适合期末复习使用。', 32.00, 'uploads/database-textbook.jpg', 'on_sale'),
(3, 1, '线性代数手写笔记', '字迹清楚，整理了常考题型和公式推导。', 18.00, 'uploads/linear-notes.jpg', 'on_sale'),
(2, 1, 'Python 程序设计教材', '入门教材，附练习题和代码示例，适合课程学习。', 28.00, 'uploads/python-book.jpg', 'on_sale'),
(3, 1, '英语六级复习资料', '包含词汇书和模拟卷，使用痕迹较少。', 22.00, 'uploads/cet6-books.jpg', 'on_sale'),
(2, 1, '操作系统复习讲义', '打印版课件和知识点总结，适合考前快速过一遍。', 15.00, 'uploads/os-notes.jpg', 'on_sale'),
(3, 1, '计算机网络教材', '无缺页，少量划线，课程配套教材。', 35.00, 'uploads/network-textbook.jpg', 'on_sale'),
(2, 2, '无线静音鼠标', '点击声音小，连接稳定，适合宿舍和图书馆使用。', 29.00, 'uploads/wireless-mouse.jpg', 'on_sale'),
(3, 2, 'USB-C 多功能扩展坞', '四接口扩展，适合笔记本外接鼠标、U 盘和显示器。', 42.00, 'uploads/usb-c-hub.jpg', 'on_sale'),
(2, 2, '蓝牙耳机', '连接稳定，收纳盒干净，日常通勤和自习可用。', 55.00, 'uploads/bluetooth-earphones.jpg', 'on_sale'),
(3, 2, '笔记本电脑支架', '可折叠铝合金支架，改善桌面高度和坐姿。', 36.00, 'uploads/laptop-stand.jpg', 'on_sale'),
(2, 2, '迷你桌面音箱', '体积小，声音清晰，适合宿舍桌面使用。', 66.00, 'uploads/mini-speaker.jpg', 'on_sale'),
(2, 2, '87 键机械键盘', '青轴手感，使用半年，按键灵敏。', 118.00, 'uploads/mechanical-keyboard.jpg', 'on_sale'),
(3, 3, 'LED 护眼台灯', '三档亮度调节，晚上自习比较方便。', 30.00, 'uploads/led-lamp.jpg', 'on_sale'),
(2, 3, '宿舍收纳盒套装', '三个可叠放收纳盒，适合整理桌面和衣柜。', 24.00, 'uploads/storage-boxes.jpg', 'on_sale'),
(3, 3, '床边置物架', '可夹在床边，能放手机、水杯和小物件。', 19.00, 'uploads/bedside-shelf.jpg', 'on_sale'),
(2, 3, '宿舍床帘', '安装简单，遮光效果不错，已清洗。', 48.00, 'uploads/dorm-curtain.jpg', 'on_sale'),
(3, 3, '小型电热水壶', '容量适中，使用正常，适合宿舍日常使用。', 40.00, 'uploads/electric-kettle.jpg', 'on_sale'),
(3, 3, '宿舍折叠小桌', '床上桌，可折叠，适合写作业和放电脑。', 25.00, 'uploads/folding-desk.jpg', 'on_sale'),
(2, 4, '校园篮球', '手感不错，适合室内外球场使用。', 38.00, 'uploads/basketball.jpg', 'on_sale'),
(3, 4, '加厚瑜伽垫', '厚度舒适，可卷起收纳，适合日常锻炼。', 26.00, 'uploads/yoga-mat.jpg', 'on_sale'),
(2, 4, '乒乓球拍套装', '两只球拍和三个球，适合课余活动。', 20.00, 'uploads/table-tennis.jpg', 'on_sale'),
(3, 4, '可调节跳绳', '长度可调，适合晨练和体测训练。', 12.00, 'uploads/jump-rope.jpg', 'on_sale'),
(2, 4, '骑行头盔', '轻便透气，适合校园骑行。', 49.00, 'uploads/bike-helmet.jpg', 'on_sale'),
(3, 4, '羽毛球拍一对', '轻微使用痕迹，送两个球。', 45.00, 'uploads/badminton-rackets.jpg', 'on_sale'),
(3, 5, '帆布手提袋', '容量适中，可装书本和日常小物。', 16.00, 'uploads/canvas-tote.jpg', 'on_sale'),
(2, 5, '黑色连帽卫衣', 'M 码，干净保暖，适合秋冬穿。', 45.00, 'uploads/black-hoodie.jpg', 'on_sale'),
(3, 5, '运动跑鞋', '42 码，穿过几次，鞋底状态良好。', 88.00, 'uploads/running-shoes.jpg', 'on_sale'),
(2, 5, '笔记本电脑内胆包', '适合 14 寸电脑，内衬柔软，保护性不错。', 25.00, 'uploads/laptop-sleeve.jpg', 'on_sale'),
(2, 5, '大容量双肩书包', '容量大，适合上课和短途出行。', 39.90, 'uploads/large-backpack.jpg', 'on_sale'),
(3, 5, '旅行双肩包', '空间充足，适合周末短途旅行。', 75.00, 'uploads/travel-backpack.jpg', 'on_sale');

INSERT INTO comments (product_id, user_id, content) VALUES
(1, 3, '请问教材是最新版吗？'),
(2, 2, '笔记里有课后题整理吗？'),
(12, 3, '键盘还能小刀吗？'),
(18, 2, '这个桌子有多宽？'),
(24, 2, '球拍线需要重新拉吗？');
