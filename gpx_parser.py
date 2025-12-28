import sys, gpxpy
import numpy as np
from numpy import pi as PI

from gui import generate_data, create_gui

def interpolate(points: np.ndarray) -> tuple[np.ndarray, int]:
    # 线性插值
    num = points[-1][3] + 1
    points_in_g = np.zeros((int(num), 3))       # 纬度，经度，海拔

    points_in_g[0] = points[0][0: 3]

    time = 0
    for i in range(1, points.shape[0]):
        d_t = int(points[i][3]) - time
        last_g = points_in_g[time]
        d_g = points[i][0: 3] - last_g

        for t in range(1, d_t + 1):
            time += 1
            points_in_g[time] = last_g + d_g * t / d_t
    
    return points_in_g, num

def graticule_to_meter(
        points_in_g: np.ndarray, 
        mean_lat: float, 
        mean_lon: float
    ) -> np.ndarray:

    LEN_EQUATOR = 40075.02 * 1000
    LEN_LON = 20037 * 1000
    LEN_LAT = LEN_EQUATOR * np.cos(mean_lat / 180 * PI)
    coeff_mat = np.array([LEN_LAT / 360, LEN_LON / 180, 1])
    bias_mat = np.array([mean_lat, mean_lon, 0])

    points_in_m = (points_in_g - bias_mat) * coeff_mat
    return points_in_m

def speed_calc(points: np.ndarray, num: int) -> np.ndarray:
    # 中心差商，端点单向差商
    speeds = np.zeros(points.shape[0])
    speeds[0] = np.sqrt(((points[1] - points[0]) ** 2).sum())
    speeds[1: -1] = np.sqrt(((points[2: ] - points[: -2]) ** 2).sum(axis=1)) / 2
    speeds[-1] = np.sqrt(((points[-1] - points[-2]) ** 2).sum())
    return speeds

def distance_calc(speeds: np.ndarray, num: int) -> np.ndarray:
    # 复化Simpson公式
    distances = np.zeros_like(speeds)
    distances[1] = np.mean(speeds[0: 2])
    for i in range(2, int(num)):
        distances[i] = distances[i - 2] + (speeds[i - 2] + 4 * speeds[i - 1] + speeds[i]) / 3
    return distances


if __name__ == "__main__":
    # 命令行读取gpx文件
    if not len(sys.argv) == 2:
        sys.exit("Wrong argument! Usage: python gpx_parser.py [GPXfile]")

    filename = sys.argv[1]
    with open(filename, 'r', encoding='utf-8') as f:
        gpx = gpxpy.parse(f)

    # 检验数据段数
    if not len(gpx.tracks) == 1:
        sys.exit("Wrong track number. Please make sure that you have exactly ONE track.")
    elif not len(gpx.tracks[0].segments) == 1:
        sys.exit("Wrong segment number. Please make sure that you have exactly ONE segment.")
    elif not len(gpx.tracks[0].segments[0].points) > 1:
        sys.exit("Wrong point number. Please make sure that you have MORE THAN TWO point.")

    # 把轨迹点转 DataFrame
    init_time = gpx.tracks[0].segments[0].points[0].time                # 起始时间
    num = len(gpx.tracks[0].segments[0].points)
    mean_lat, mean_lon = 0., 0.
    points = []
    for track in gpx.tracks:
        for seg in track.segments:
            for p in seg.points:
                points.append([
                    p.latitude,                                         # 纬度(°)       float
                    p.longitude,                                        # 经度(°)       float
                    p.elevation,                                        # 海拔(m)       float
                    int((p.time - init_time).total_seconds())           # 相对时间(s)   int
                ])

    points = np.array(points)
    mean_lat = points[:, 0].mean()
    mean_lon = points[:, 1].mean()

    points_in_g, num = interpolate(points)

    points_in_m = graticule_to_meter(points_in_g, mean_lat, mean_lon)
    speeds = speed_calc(points_in_m, num)
    distances = distance_calc(speeds, num)

    research_data = generate_data(speeds, distances, points_in_m, points_in_g, init_time)
    fig = create_gui(research_data)