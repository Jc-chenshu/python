# Python 学习与实践

Python 课程练习，以及两个有意思的小项目。

## 目录结构

| 路径 | 说明 |
|---|---|
| `projects/keyboard-piano/piano.py` | 键盘电子琴 —— `pygame` + `pynput`：按 `a s d f g h j` 七个键演奏 C 大调音符（正弦波合成），`ESC` 退出 |
| `projects/fighter-draw/fighter.py` | 用 `pygame` 多边形分层绘制的「雷霆战机」画面（机身 / 机翼 / 驾驶舱 / 尾焰高光） |
| `projects/car-game/car_game.py` | 小车游戏 —— `pygame` 入门：方向键控制红色矩形小车左右移动 |
| `exercises/` | 小练习：`build_inverted_index.py` 倒排索引、`friend_recommend.py` 好友推荐、`diczidian.py` 字典统计、`fruit_num.py` 计数、`listnumber.py` 列表操作、`one.py` 数据类型与 BMI 计算 |
| `lessons/` | 按日期命名的课堂练习（字符串、布尔运算、随机数、成绩统计、排序、类与对象、`is` 与 `==` 等） |
| `webcrawler/` | 爬虫入门：`firstaboutbaidu.py` 用 `urllib` + `BeautifulSoup` 抓百度首页文本；`biancheng_catalog.py` 用 `requests` + `bs4` 抓编程帮 C++ 教程目录；`first/firstabout.py` 查看 bs4 版本 |
| `run.bat` | Windows 下快速运行某个 `.py` 的小脚本 |

## 运行

需要 Python 3，部分示例依赖第三方库：

```bash
pip install pygame pynput requests beautifulsoup4
python projects/keyboard-piano/piano.py
python projects/fighter-draw/fighter.py
```

- `lessons/` 里的练习大多只用标准库，直接 `python lessons/xxx.py` 即可
- `webcrawler/` 里的爬虫需要联网

## 备注

- `.gitignore` 已忽略 `__pycache__/`、虚拟环境等生成物。
