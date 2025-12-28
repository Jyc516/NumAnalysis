# GPX 数据分析工具

一个用于分析和可视化 GPX（GPS Exchange Format）轨迹文件的 Python 工具。该工具可以解析 GPX 文件，计算运动轨迹的速度、距离等统计信息，并通过图形化界面展示分析结果。

## 功能特性

- **GPX 文件解析**：支持解析标准 GPX 格式的 GPS 轨迹文件
- **数据插值处理**：对轨迹点进行线性插值，生成更平滑的数据
- **坐标转换**：将经纬度坐标转换为米制坐标系统
- **速度计算**：使用中心差商法计算瞬时速度
- **距离计算**：使用复化 Simpson 公式计算累计距离
- **可视化展示**：提供交互式图形界面，包括：
  - 运动轨迹图（带速度颜色映射）
  - 瞬时速度-时间曲线
  - 已跑路程-时间曲线
  - 数据统计信息面板
  - 鼠标悬停交互功能

## 安装要求

### 依赖包

确保已安装以下 Python 包：

```
gpxpy
numpy
matplotlib
pandas
```

### 安装依赖

使用 pip 安装所需依赖：

```bash
pip install -r requirements.txt
```

或者手动安装：

```bash
pip install gpxpy numpy matplotlib pandas
```

## 使用方法

### 命令行使用

基本语法：

```bash
python gpx_parser.py <GPX文件路径>
```

#### 使用示例

1. **分析单个 GPX 文件**：

```bash
python gpx_parser.py gpx/running-st-privas-de-c.gpx
```

2. **分析其他 GPX 文件**：

```bash
python gpx_parser.py gpx/15-km-vezenobres-saint-hilaire-de-brethmas-deaux.gpx
```

```bash
python gpx_parser.py gpx\19-km-vezenobres-deaux-saint-etienne-de-l-olm-martignargues.gpx
```

### 文件要求

- GPX 文件必须包含**恰好一个轨迹（track）**
- 轨迹必须包含**恰好一个段（segment）**
- 段中必须包含**至少两个轨迹点**

如果文件不符合要求，程序会显示相应的错误信息并退出。

## 输出说明

运行程序后，会打开一个图形化窗口，显示以下内容：

1. **运动轨迹图**：显示完整的运动路径，颜色表示速度（红色=慢，绿色=快）
2. **速度-时间曲线**：展示瞬时速度随时间的变化
3. **距离-时间曲线**：展示累计距离随时间的变化
4. **统计信息面板**：显示总路程、总时间、平均速度、最大/最小速度等
5. **交互功能**：鼠标悬停在速度图或距离图上，可以查看对应时间点的详细信息

## 技术细节

- **插值方法**：线性插值
- **速度计算**：中心差商法（端点使用单向差商）
- **距离计算**：复化 Simpson 公式
- **坐标转换**：基于平均纬度的经纬度到米制坐标转换

## 项目结构

```
NumAnalysis/
├── gpx_parser.py      # 主程序：GPX 文件解析和数据处理
├── gui.py             # GUI 界面：数据可视化和交互
├── requirements.txt   # 项目依赖
├── README.md         # 项目说明文档
└── gpx/              # GPX 示例文件目录
    ├── 15-km-vezenobres-saint-hilaire-de-brethmas-deaux.gpx
    ├── 19-km-vezenobres-deaux-saint-etienne-de-l-olm-martignargues.gpx
    ├── camp-cesar-1.gpx
    └── running-st-privas-de-c.gpx
```

## 注意事项

- 确保 GPX 文件格式正确且包含时间戳信息
- 程序需要至少两个轨迹点才能进行分析
- 图形界面需要支持 GUI 的 Python 环境（如安装了 tkinter 或 Qt）

