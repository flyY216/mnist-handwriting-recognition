import torch
from model import Model
from preprocess import preprocess_image
import os


def predict_digit(image_path):
    # 加载模型
    model_path = 'models/lenet-mnist.pkl'


    model = torch.load(model_path)
    model.eval()  # 设置为评估模式

    # 预处理图像
    input_tensor = preprocess_image(image_path)
    input_tensor = input_tensor.float()
    # 预测
    with torch.no_grad():
        output = model(input_tensor)
        _, predicted = torch.max(output, 1)
        confidence = torch.nn.functional.softmax(output, dim=1)[0][predicted.item()] * 100

    return predicted.item(), confidence.item()


if __name__ == '__main__':
    digits_dir = 'digits'

    # 获取所有图片文件
    image_files = [f for f in os.listdir(digits_dir)
                       if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp'))]


    for filename in image_files:
        image_path = os.path.join(digits_dir, filename)
        digit, confidence = predict_digit(image_path)
        print(f"文件: {filename}, 预测结果: {digit}, 置信度: {confidence:.2f}%")


