from flask import Flask, jsonify
from flask_cors import CORS
import random

# 初始化 Flask 应用
app = Flask(__name__)
# 启用 CORS 以允许前端跨域请求
CORS(app)

# 模拟 2025 年中国各省男女结婚意愿数据
# 数据基于一般趋势模拟：
# 1. 经济发达地区（如上海、北京）意愿较低
# 2. 西部地区（如贵州、西藏）意愿较高
# 3. 普遍男性意愿高于女性

import json
import os

def get_data():
    """
    从本地数据文件加载数据
    """
    data_path = os.path.join(os.path.dirname(__file__), 'data.json')
    if os.path.exists(data_path):
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        # 如果文件不存在，返回空或执行收集脚本（此处简单返回空）
        return []

@app.route('/api/marriage-willingness', methods=['GET'])
def marriage_data():
    """
    获取 2025 年各省结婚意愿数据的接口
    """
    data = get_data()
    return jsonify({
        "code": 200,
        "msg": "success",
        "data": data
    })

if __name__ == '__main__':
    # 启动服务，端口 5000
    print("正在启动后端服务...")
    app.run(debug=True, port=5000)
