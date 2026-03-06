#!/usr/bin/env python3
"""
A股RL交易环境 - 使用PostgreSQL数据
基于stable-baselines3的PPO算法
"""

import os
import numpy as np
import psycopg2
from datetime import datetime, timedelta
import gymnasium as gym
from gymnasium import spaces
from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env

# 数据库配置
DB_CONFIG = {
    "host": "localhost",
    "database": "stocks",
    "user": "allisonuaeliu"
}

class StockTradingEnv(gym.Env):
    """A股股票交易环境"""
    
    def __init__(self, symbol='sh600000', initial_cash=50000):
        super().__init__()
        
        self.symbol = symbol
        self.initial_cash = initial_cash
        self.cash = initial_cash
        self.shares = 0
        self.current_step = 0
        
        # 加载数据
        self.data = self._load_data()
        self.max_steps = len(self.data) - 30  # 留30天做测试
        
        # 状态空间: [价格变化率, 成交量变化率, 账户状态, 持仓状态]
        self.observation_space = spaces.Box(
            low=-np.inf, high=np.inf, shape=(6,), dtype=np.float32
        )
        
        # 动作空间: 0=卖出, 1=持有, 2=买入
        self.action_space = spaces.Discrete(3)
        
    def _load_data(self):
        """从数据库加载数据"""
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        
        # 获取最近120天数据
        cur.execute("""
            SELECT trade_date, open, high, low, close, volume
            FROM daily_kline
            WHERE symbol = %s
            ORDER BY trade_date DESC
            LIMIT 120
        """, (self.symbol,))
        
        rows = cur.fetchall()
        cur.close()
        conn.close()
        
        # 转换为numpy数组
        data = np.array(rows, dtype=[
            ('date', 'U10'),
            ('open', 'f8'),
            ('high', 'f8'),
            ('low', 'f8'),
            ('close', 'f8'),
            ('volume', 'f8')
        ])
        
        return data[::-1]  # 正序
    
    def _get_observation(self):
        """获取状态"""
        if self.current_step < 2:
            return np.zeros(6, dtype=np.float32)
        
        # 价格变化率
        price_change = (self.data[self.current_step]['close'] - self.data[self.current_step-1]['close']) / self.data[self.current_step-1]['close']
        
        # 成交量变化率
        vol_change = (self.data[self.current_step]['volume'] - self.data[self.current_step-1]['volume']) / (self.data[self.current_step-1]['volume'] + 1e-8)
        
        # 前一天变化率
        price_change_1 = (self.data[self.current_step-1]['close'] - self.data[self.current_step-2]['close']) / self.data[self.current_step-2]['close']
        
        # 账户状态 (持仓比例)
        position_ratio = self.shares * self.data[self.current_step]['close'] / self.initial_cash
        
        # 现金比例
        cash_ratio = self.cash / self.initial_cash
        
        # 持仓状态 (0/1)
        has_position = 1.0 if self.shares > 0 else 0.0
        
        return np.array([
            price_change,
            price_change_1,
            vol_change,
            position_ratio,
            cash_ratio,
            has_position
        ], dtype=np.float32)
    
    def _calculate_reward(self):
        """计算奖励"""
        if self.current_step == 0:
            return 0
        
        # 持仓盈亏
        if self.shares > 0:
            current_value = self.shares * self.data[self.current_step]['close']
            prev_value = self.shares * self.data[self.current_step-1]['close']
            reward = (current_value - prev_value) / self.initial_cash
        else:
            reward = 0
        
        return reward
    
    def step(self, action):
        """执行动作"""
        current_price = self.data[self.current_step]['close']
        done = False
        
        # 动作: 0=卖出1/3, 1=持有, 2=买入1/3
        if action == 0 and self.shares > 0:  # 卖出
            sell_shares = max(1, self.shares // 3)
            self.cash += sell_shares * current_price * 0.9997  # 扣除手续费
            self.shares -= sell_shares
            
        elif action == 2:  # 买入
            buy_shares = int((self.cash * 0.3) / current_price)
            if buy_shares > 0:
                self.cash -= buy_shares * current_price
                self.shares += buy_shares
        
        # 计算奖励
        reward = self._calculate_reward()
        
        # 更新步骤
        self.current_step += 1
        
        # 检查结束
        if self.current_step >= self.max_steps:
            done = True
            # 最终清仓奖励
            final_value = self.cash + self.shares * current_price
            reward += (final_value - self.initial_cash) / self.initial_cash
        
        obs = self._get_observation()
        info = {'value': self.cash + self.shares * current_price}
        
        return obs, reward, done, False, info
    
    def reset(self, seed=None, options=None):
        """重置环境"""
        super().reset(seed=seed)
        self.cash = self.initial_cash
        self.shares = 0
        self.current_step = 30  # 从第30天开始 (有足够历史数据)
        
        return self._get_observation(), {}
    
    def render(self):
        print(f"Step: {self.current_step}, Cash: {self.cash:.2f}, Shares: {self.shares}")


def train_model(symbol='sh600000', steps=10000):
    """训练PPO模型"""
    print(f"🚀 开始训练 {symbol}...")
    
    # 创建环境
    env = StockTradingEnv(symbol=symbol, initial_cash=50000)
    
    # 检查环境
    check_env(env)
    
    # 创建PPO模型
    model = PPO(
        "MlpPolicy",
        env,
        learning_rate=3e-4,
        n_steps=2048,
        batch_size=64,
        n_epochs=10,
        gamma=0.99,
        verbose=1
    )
    
    # 训练
    print(f"📊 训练中...")
    model.learn(total_timesteps=steps, progress_bar=True)
    
    # 保存模型
    model_path = f"/tmp/ppo_stock_{symbol}"
    model.save(model_path)
    print(f"💾 模型已保存: {model_path}")
    
    return model


def backtest(model, symbol='sh600000'):
    """回测"""
    print(f"\n🔄 回测 {symbol}...")
    
    env = StockTradingEnv(symbol=symbol, initial_cash=50000)
    obs, _ = env.reset()
    
    total_reward = 0
    values = []
    
    while True:
        action, _ = model.predict(obs)
        obs, reward, done, _, info = env.step(action)
        total_reward += reward
        values.append(info['value'])
        
        if done:
            break
    
    print(f"✅ 回测完成!")
    print(f"   初始资金: ¥50,000")
    print(f"   最终价值: ¥{values[-1]:.2f}")
    print(f"   总收益: {(values[-1] - 50000) / 50000 * 100:.2f}%")
    
    return values


if __name__ == "__main__":
    # 训练模型
    model = train_model('sh600000', steps=5000)
    
    # 回测
    backtest(model, 'sh600000')
