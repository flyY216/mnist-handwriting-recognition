import cv2
import numpy as np
from torchvision import transforms


def preprocess_image(image_path):
    # 读取图像并转为灰度图
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 调整为28×28尺寸（LeNet输入要求）
    resized = cv2.resize(gray, (28, 28), interpolation=cv2.INTER_AREA)

    # 反转颜色（MNIST中数字为白色，背景为黑色）
    # 计算平均亮度
    mean_brightness = np.mean(resized)

    if mean_brightness > 127:  # 白底黑字（你的图片）
        inverted = 255 - resized  # 需要反转

    else:  # 黑底白字（MNIST格式）
        inverted = resized  # 保持原样


    # 归一化像素值到[0,1]
    normalized = inverted / 255.0

    # 转换为PyTorch张量并添加批次维度
    transform = transforms.Compose([
        transforms.ToTensor(),  # 转为张量并自动归一化
    ])
    tensor = transform(normalized).unsqueeze(0)  # 添加批次维度

    return tensor