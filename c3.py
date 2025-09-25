import pandas as pd
import matplotlib.pyplot as plt

# 读取Excel文件
file_path = "./m2.xls"  # 请修改为您的实际文件路径
df = pd.read_excel(file_path, sheet_name='Sheet1', header=None)

# 设置读取范围（从0开始计数）
start_row = 1  # 从第2行开始（跳过表头）
# end_row = 110  # 读取到最后一行，可设置为具体行数
end_row = None  # 读取到最后一行，可设置为具体行数

# 提取数据
data = df.iloc[start_row:end_row, :2]  # 取前两列
data.columns = ['Time', 'Voltage_V']  # 重命名列

# 转换为mV
data['Voltage_mV'] = data['Voltage_V'] * 1000

# 绘制图像
plt.figure(figsize=(12, 6))
plt.plot(data['Time'], data['Voltage_mV'], 'b-', linewidth=1)
plt.xlabel('Time (s)', fontsize=12)
plt.ylabel('Voltage (mV)', fontsize=12)
plt.title('Voltage vs Time', fontsize=14)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 显示数据基本信息
print(f"数据范围: 从第{start_row+1}行到第{start_row+len(data)}行")
print(f"时间范围: {data['Time'].min():.3f} - {data['Time'].max():.3f}")
print(f"电压范围: {data['Voltage_mV'].min():.3f} - {data['Voltage_mV'].max():.3f} mV")