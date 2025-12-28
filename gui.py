import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from datetime import datetime, timedelta
import pandas as pd

# Files import

def generate_test_data():
    '''
    测试样例数据: 正方形, 顶点出发, 边长100, 1m/s, 800s.
    '''
    t = np.arange(0, 800, 1)
    n_points = len(t)
    
    start_lat = 39.9042
    start_lon = 116.4074
    start_alt = 50.0
    
    data = {
        'relative_time': t,
        'velocity': np.ones(n_points) * 1.0,
        'distance': np.zeros(n_points),
        'x': np.zeros(n_points),
        'y': np.zeros(n_points),
        'z': np.zeros(n_points) + 0.1,
        'latitude': np.zeros(n_points),
        'longitude': np.zeros(n_points),
        'altitude': np.zeros(n_points),
        'absolute_time': []
    }
    
    start_time = datetime(2023, 1, 1, 0, 0, 0)
    side_length = 100.0
    perimeter = side_length * 4
    
    lat_per_meter = 1 / 111000
    lon_per_meter = 1 / (111000 * np.cos(np.radians(start_lat)))
    
    for i in range(n_points):
        total_distance = t[i] * 1.0
        lap_distance = total_distance % perimeter
        
        if lap_distance < side_length:
            data['x'][i] = lap_distance
            data['y'][i] = 0
        elif lap_distance < 2 * side_length:
            data['x'][i] = side_length
            data['y'][i] = lap_distance - side_length
        elif lap_distance < 3 * side_length:
            data['x'][i] = 3 * side_length - lap_distance
            data['y'][i] = side_length
        else:
            data['x'][i] = 0
            data['y'][i] = 4 * side_length - lap_distance
        
        data['distance'][i] = total_distance
        
        data['latitude'][i] = start_lat + data['y'][i] * lat_per_meter
        data['longitude'][i] = start_lon + data['x'][i] * lon_per_meter
        data['altitude'][i] = start_alt
        
        seconds_from_start = float(t[i])
        data['absolute_time'].append(start_time + timedelta(seconds=seconds_from_start))
    
    df = pd.DataFrame(data)
    df.set_index('relative_time', inplace=True)
    
    return df

def generate_test_data2():
    '''
    测试样例数据: 边长200米的正方形, 顶点出发, 速率1m/s, 运行1200秒
    '''
    t = np.arange(0, 1200, 1)
    n_points = len(t)
    
    start_lat = 39.9042
    start_lon = 116.4074
    start_alt = 50.0
    
    data = {
        'relative_time': t,
        'velocity': np.ones(n_points) * 1.0,
        'distance': np.zeros(n_points),
        'x': np.zeros(n_points),
        'y': np.zeros(n_points),
        'z': np.zeros(n_points) + 0.1,
        'latitude': np.zeros(n_points),
        'longitude': np.zeros(n_points),
        'altitude': np.zeros(n_points),
        'absolute_time': []
    }
    
    start_time = datetime(2023, 1, 1, 0, 0, 0)
    side_length = 200.0
    perimeter = side_length * 4
    
    lat_per_meter = 1 / 111000
    lon_per_meter = 1 / (111000 * np.cos(np.radians(start_lat)))
    
    for i in range(n_points):
        total_distance = t[i] * 1.0
        lap_distance = total_distance % perimeter
        
        if lap_distance < side_length:
            data['x'][i] = lap_distance
            data['y'][i] = 0
        elif lap_distance < 2 * side_length:
            data['x'][i] = side_length
            data['y'][i] = lap_distance - side_length
        elif lap_distance < 3 * side_length:
            data['x'][i] = 3 * side_length - lap_distance
            data['y'][i] = side_length
        else:
            data['x'][i] = 0
            data['y'][i] = 4 * side_length - lap_distance
        
        data['distance'][i] = total_distance
        
        data['latitude'][i] = start_lat + data['y'][i] * lat_per_meter
        data['longitude'][i] = start_lon + data['x'][i] * lon_per_meter
        data['altitude'][i] = start_alt
        
        seconds_from_start = float(t[i])
        data['absolute_time'].append(start_time + timedelta(seconds=seconds_from_start))
    
    df = pd.DataFrame(data)
    df.set_index('relative_time', inplace=True)
    
    return df

def generate_data(
        velocity: np.ndarray, 
        distance: np.ndarray,
        point_in_m: np.ndarray,
        point: np.ndarray,
        init_time: datetime
    ):
    n_points = velocity.shape[0]
    t = np.arange(n_points)
    # point_in_m = point_in_m.T

    data = {
        'relative_time': t,
        'velocity': velocity,
        'distance': distance,
        'x': point_in_m[:, 0],
        'y': point_in_m[:, 1],
        'z': point_in_m[:, 2],
        'latitude': point[:, 0],
        'longitude': point[:, 1],
        'altitude': point[:, 2],
        'absolute_time': []
    }

    for i in range(n_points):
        data['absolute_time'].append(init_time + timedelta(seconds=i))

    df = pd.DataFrame(data)
    df.set_index('relative_time', inplace=True)
    
    return df


def create_gui(data):
    plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial']
    plt.rcParams['axes.unicode_minus'] = False
    
    # Title
    fig = plt.figure(figsize=(16, 12))
    fig.suptitle('GPX数据分析图形化窗口', fontsize=16, fontweight='bold')
    
    gs = fig.add_gridspec(12, 12, hspace=0.5, wspace=0.5)
    
    # 1. Top-left: Trace Graph
    ax_trajectory = fig.add_subplot(gs[0:5, 0:8])
    
    scatter_traj = ax_trajectory.scatter(
        data['x'], data['y'], 
        c=data['velocity'], 
        cmap='RdYlGn', 
        s=20, 
        alpha=0.7,
        edgecolors='k',
        linewidth=0.5
    )
    
    cbar = plt.colorbar(scatter_traj, ax=ax_trajectory, fraction=0.046, pad=0.02)
    cbar.set_label('速度 (m/s)')
    
    # Draw graph
    ax_trajectory.plot(data['x'], data['y'], 'k-', alpha=0.3, linewidth=0.8)
    
    ax_trajectory.scatter(data['x'].iloc[0], data['y'].iloc[0], 
                         s=100, c='green', marker='o', edgecolors='k', 
                         linewidth=1.5, label='起点')
    ax_trajectory.scatter(data['x'].iloc[-1], data['y'].iloc[-1], 
                         s=100, c='red', marker='s', edgecolors='k', 
                         linewidth=1.5, label='终点')
    
    ax_trajectory.set_xlim([
        data['x'].min() - 0.1 * (data['x'].max() - data['x'].min()), 
        data['x'].max() + 0.1 * (data['x'].max() - data['x'].min())
    ])
    ax_trajectory.set_ylim([
        data['y'].min() - 0.1 * (data['y'].max() - data['y'].min()), 
        data['y'].max() + 0.1 * (data['y'].max() - data['y'].min())
    ])

    ax_trajectory.tick_params(
        axis='both',
        which='both',
        bottom=False,
        top=False,
        left=False,
        right=False,
        labelbottom=False,
        labelleft=False
    )
    ax_trajectory.set_xlabel('')
    ax_trajectory.set_ylabel('')

    ax_trajectory.set_title('运动轨迹', fontsize=12, pad=15)
    ax_trajectory.legend(loc='upper right')
    ax_trajectory.grid(True, alpha=0.3)
    ax_trajectory.set_aspect('equal', adjustable='datalim')
    
    # 2. Top-right: Info Table
    ax_info = fig.add_subplot(gs[0:5, 9:12])
    ax_info.axis('off')
    
    total_distance = data['distance'].iloc[-1]
    total_time = data.index[-1]
    avg_velocity = total_distance / total_time if total_time > 0 else 0
    max_velocity = data['velocity'].max()
    min_velocity = data['velocity'].min()
    
    info_text = (
        f"数据信息\n"
        f"{'='*20}\n"
        f"总路程: {total_distance:.1f} m\n"
        f"总时间: {total_time:.0f} s\n"
        f"平均速度: {avg_velocity:.2f} m/s\n"
        f"最大速度: {max_velocity:.2f} m/s\n"
        f"最小速度: {min_velocity:.2f} m/s\n"
        f"数据点数: {len(data)}\n"
        f"\n文件信息\n"
        f"{'='*20}\n"
        f"文件名: test_run.gpx\n"
        f"时间范围:\n"
        f"{data['absolute_time'].iloc[0].strftime('%H:%M:%S')}\n"
        f"    到\n"
        f"{data['absolute_time'].iloc[-1].strftime('%H:%M:%S')}"
    )
    
    ax_info.text(0.05, 0.95, info_text, transform=ax_info.transAxes,
                fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8, pad=0.5),
                linespacing=1.5)
    
    # 3. Top-left: v-t Graph
    ax_velocity = fig.add_subplot(gs[6:9, 0:6])
    line_velocity, = ax_velocity.plot(data.index, data['velocity'], 
                                      'b-', linewidth=1.5, label='瞬时速度')
    ax_velocity.axhline(y=avg_velocity, color='r', linestyle='--', 
                       alpha=0.7, label=f'平均速度: {avg_velocity:.2f} m/s')
    
    ax_velocity.tick_params(
        axis='both',
        which='both',
        bottom=False,
        top=False,
        left=False,
        right=False,
        labelbottom=False,
        labelleft=False
    )
    ax_velocity.set_xlabel('')
    ax_velocity.set_ylabel('')

    ax_velocity.set_title('瞬时速度-时间曲线', fontsize=12, pad=10)
    ax_velocity.legend(loc='upper right', fontsize=9)
    ax_velocity.grid(True, alpha=0.3)
    ax_velocity.set_xlim([0, data.index[-1]])
    
    # 4. Top-right: s-t Graph
    ax_distance = fig.add_subplot(gs[6:9, 6:12])
    line_distance, = ax_distance.plot(data.index, data['distance'], 
                                      'g-', linewidth=1.5, label='已跑路程')
    
    ax_distance.tick_params(
        axis='both',
        which='both',
        bottom=False,
        top=False,
        left=False,
        right=False,
        labelbottom=False,
        labelleft=False
    )
    ax_distance.set_xlabel('')
    ax_distance.set_ylabel('')

    ax_distance.set_title('已跑路程-时间曲线', fontsize=12, pad=10)
    ax_distance.legend(loc='upper left', fontsize=9)
    ax_distance.grid(True, alpha=0.3)
    ax_distance.set_xlim([0, data.index[-1]])
    
    # 5. Bottom: Interactive Information Display
    ax_interactive = fig.add_subplot(gs[9:12, :])
    ax_interactive.axis('off')
    
    # create Interactive Box
    interactive_box = FancyBboxPatch(
        (0.02, 0.1), 0.96, 0.8,
        boxstyle="round,pad=0.05",
        transform=ax_interactive.transAxes,
        facecolor='lightyellow',
        alpha=0.8,
        edgecolor='orange',
        linewidth=1.5
    )
    ax_interactive.add_patch(interactive_box)
    
    interactive_text = ax_interactive.text(
        0.05, 0.5, 
        '鼠标悬停在速度图或距离图上查看详细信息',
        transform=ax_interactive.transAxes,
        fontsize=12,
        verticalalignment='center',
        fontweight='bold',
        color='darkblue'
    )
    
    # Initialize Highting Point
    highlight_velocity, = ax_velocity.plot([], [], 'ro', markersize=8, zorder=5)
    highlight_distance, = ax_distance.plot([], [], 'ro', markersize=8, zorder=5)
    highlight_trajectory, = ax_trajectory.plot([], [], 'ro', markersize=10, zorder=5)
    
    # Mouse Using
    def update_highlight(time_point):
        time_point = int(round(time_point))
        
        if time_point < 0:
            time_point = 0
        elif time_point >= len(data):
            time_point = len(data) - 1
        
        # grab data of this time
        point_data = data.iloc[time_point]
        
        # update highlight loc
        highlight_velocity.set_data([time_point], [point_data['velocity']])
        highlight_distance.set_data([time_point], [point_data['distance']])
        highlight_trajectory.set_data([point_data['x']], [point_data['y']])
        
        # update info
        info = (
            f"时间点: {time_point} s\n"
            f"绝对时间: {point_data['absolute_time'].strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"经度: {point_data['longitude']:.5f}°  "
            f"纬度: {point_data['latitude']:.5f}°  "
            f"海拔: {point_data['altitude']:.1f} m\n"
            f"瞬时速度: {point_data['velocity']:.2f} m/s\n"
            f"已跑路程: {point_data['distance']:.1f} m"
        )
        
        interactive_text.set_text(info)
        
        # redraw graph
        fig.canvas.draw_idle()
    
    def on_mouse_move(event):
        # exam if mouse in exact graph
        if event.inaxes == ax_velocity or event.inaxes == ax_distance:
            # grab time
            time_point = event.xdata
            
            if time_point is not None:
                update_highlight(time_point)
    
    fig.canvas.mpl_connect('motion_notify_event', on_mouse_move)
    
    plt.tight_layout()
    plt.show()
    
    return fig

if __name__ == "__main__":
    research_data = generate_test_data2()
    
    fig = create_gui(research_data)