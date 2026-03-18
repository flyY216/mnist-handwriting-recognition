# 手写数字识别项目

一个基于LeNet-5神经网络的手写数字识别程序。这是我学习人工智能编程基础课程的作业。

## 项目功能

- 训练模型识别手写数字（0-9）
- 用训练好的模型预测新的手写数字图片
- 查看和分析MNIST数据集

## 文件说明

├── src/                    # 源代码文件夹
│   ├── models/             # 保存训练好的模型
│   │   └── lenet-mnist.pkl # 训练好的模型（准确率99.1%）
│   ├── digits/             # 放测试图片的文件夹
│   ├── train.py            # 训练模型
│   ├── predict.py          # 预测数字
│   ├── model.py            # LeNet-5神经网络模型
│   ├── preprocess.py       # 图片预处理（自动判断黑白背景）
│   └── inspect_data.py     # 查看和分析MNIST数据集
├── data/                   # MNIST数据集（自动下载，已git忽略）
├── README.md               # 项目说明文档
├── requirements.txt        # Python依赖包
└── .gitignore              # Git忽略文件配置

## 环境要求

- Python 3.8+
- PyTorch
- torchvision
- opencv-python
- numpy
- matplotlib

## 安装步骤

### 1. 创建虚拟环境（推荐）

**使用conda：**

```bash
conda create -n mnist_env python=3.8 -y
conda activate mnist_env
```

**或者使用venv：**

```bash
python -m venv mnist_env
mnist_env\Scripts\activate  # Windows
```

### 2. 安装依赖

```bash
pip install torch torchvision opencv-python numpy matplotlib
```

如果下载速度慢，可以使用国内镜像：

```bash
pip install torch torchvision opencv-python numpy matplotlib -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 使用方法

### 训练模型

```bash
cd src
python train.py
```

- 会自动下载MNIST数据集到`../data/`文件夹
- 训练约10-20轮，准确率可达99%以上
- 最佳模型自动保存到`models/lenet-mnist.pkl`

### 预测自己的图片

1. 将手写数字图片（jpg/png格式）放入`src/digits/`文件夹
2. 运行预测：

```bash
cd src
python predict.py
```

### 查看数据集信息

```bash
cd src
python inspect_data.py
```

## 预处理说明

`preprocess.py`会自动处理不同类型的图片：

- **白底黑字**（普通照片/扫描件）：自动反转成黑底白字
- **黑底白字**（MNIST标准格式）：保持原样

## 训练结果

- 训练轮数：12轮
- 最高准确率：**99.1%**
- 测试集表现：10张标准测试图片全部正确识别，平均置信度99.97%

## 遇到的问题及解决方法

### 1. 数据集下载失败

- **问题**：原始官网链接失效（404错误）
- **解决**：PyTorch自动切换到备用镜像下载成功

### 2. 预测置信度低

- **问题**：自绘图片（白底黑字）预测置信度只有20-40%
- **解决**：改进预处理函数，自动判断背景颜色并做相应反转

## 参考资料

- [LeNet-5论文] Gradient-Based Learning Applied to Document Recognition
- [MNIST数据集官网](http://yann.lecun.com/exdb/mnist/)
- [PyTorch官方文档](https://pytorch.org/docs/stable/index.html)

## 许可证

MIT License

## 作者

黄莹

## 致谢

感谢人工智能编程基础课程老师的指导。




