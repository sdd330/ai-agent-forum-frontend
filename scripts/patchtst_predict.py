#!/usr/bin/env python3
"""
PatchTST A股预测模型
基于NeuralForecast库实现
"""

import os
import sys
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# 数据库配置
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "stocks",
    "user": "allisonuaeliu",
    "password": ""
}

def install_dependencies():
    """安装依赖"""
    os.system("pip install neuralforecast -q")
    print("✅ NeuralForecast installed")

def get_stock_data(symbol, days=100):
    """从数据库获取股票K线数据"""
    try:
        import psycopg2
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        
        # 获取最近N天的数据
        cur.execute("""
            SELECT trade_date, close
            FROM daily_kline
            WHERE symbol = %s
            ORDER BY trade_date DESC
            LIMIT %s
        """, (symbol, days))
        
        rows = cur.fetchall()
        cur.close()
        conn.close()
        
        if not rows:
            return None
        
        # 转换为DataFrame (NeuralForecast格式)
        df = pd.DataFrame(rows, columns=['ds', 'y'])
        df = df.sort_values('ds').reset_index(drop=True)
        df['ds'] = pd.to_datetime(df['ds'])
        df['unique_id'] = symbol
        
        # 转换为数值类型
        df['y'] = pd.to_numeric(df['y'], errors='coerce')
        
        # 处理缺失值
        df['y'] = df['y'].ffill()
        
        return df
    except Exception as e:
        print(f"Error: {e}")
        return None

def train_patchtst(df, horizon=5):
    """训练PatchTST模型"""
    try:
        from neuralforecast import NeuralForecast
        from neuralforecast.models import PatchTST
        
        # 创建模型 (简化参数)
        model = PatchTST(
            h=horizon,              # 预测步长
            input_size=60,           # 输入长度
        )
        
        # 创建NeuralForecast
        nf = NeuralForecast(
            models=[model],
            freq='D'  # 日线数据
        )
        
        # 训练
        nf.fit(df)
        
        return nf
    except Exception as e:
        print(f"Training error: {e}")
        import traceback
        traceback.print_exc()
        return None

def predict(nf, df, horizon=5):
    """预测"""
    try:
        df_input = df.copy()
        df_input['unique_id'] = 'stock'
        
        # 预测
        preds = nf.predict(df_input)
        
        return preds
    except Exception as e:
        print(f"Prediction error: {e}")
        return None

def main():
    """主函数"""
    # 测试股票
    test_stocks = ['sh600000', 'sh600016', 'sh600036']
    
    for symbol in test_stocks:
        print(f"\n=== Testing {symbol} ===")
        
        # 获取数据
        df = get_stock_data(symbol, days=100)
        if df is None or len(df) < 30:
            print(f"❌ No data for {symbol}")
            continue
        
        print(f"✅ Got {len(df)} days data")
        
        # 训练+预测
        nf = train_patchtst(df, horizon=5)
        if nf is None:
            print(f"❌ Training failed for {symbol}")
            continue
        
        preds = predict(nf, df, horizon=5)
        if preds is not None:
            print(f"✅ Prediction: {preds}")
        else:
            print(f"❌ Prediction failed for {symbol}")

if __name__ == "__main__":
    # 先安装依赖
    # install_dependencies()
    
    main()
