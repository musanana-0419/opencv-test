# test_opencv.py
import cv2 # type: ignore
import numpy as np

# 创建一个黑色图像
img = np.zeros((100, 100, 3), dtype=np.uint8)

# 保存到文件（测试写入能力）
cv2.imwrite('test.jpg', img)
print("✅ 成功创建并保存 test.jpg")

# 读取回来
loaded = cv2.imread('test.jpg')
if loaded is not None:
    print("✅ 成功读取 test.jpg")
else:
    print("❌ 读取失败")
