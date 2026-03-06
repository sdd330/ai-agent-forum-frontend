#!/usr/bin/env python3
"""
优化版RL交易系统 - 多股票训练
"""

import numpy as np
import psycopg2
from datetime import datetime
import gymnasium as gym
from gymnasium import spaces
from stable_baselines3 import PPO, A2C
from stable_baselines3.common.callbacks import BaseCallback
import warnings
warnings.filterwarnings('ignore')

DB_CONFIG = {"host": "localhost", "database": "stocks", "user": "allisonuaeliu"}

class OptimizedStockEnv(gym.Env):
    """优化版交易环境"""
    
    def __init__(self, symbols=['sh600000'], initial_cash=50000):
        super().__init__()
        
        self.symbols = symbols
        self.initial_cash = initial_cash
        self.current_symbol_idx = 0
        self.current_step = 0
        
        # 加载所有股票数据
        self.data = self._load_all_data()
        
        # 状态: 价格变化, 成交量变化, 持仓比例, 现金比例, RSI, MACD
        self.observation_space = spaces.Box(low=-10, high=10, shape=(10,), dtype=np.float32)
        
        # 动作: 0=卖出1/3, 1=持有, 2=买入1/3, 3=清仓, 4=满仓
        self.action_space = spaces.Discrete(5)
        
        self._reset_state()
    
    def _load_all_data(self):
        """加载多只股票数据"""
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        
        data = {}
        for symbol in self.symbols:
            cur.execute("""
                SELECT trade_date, open, high, low, close, volume
                FROM daily_kline
                WHERE symbol = %s
                ORDER BY trade_date DESC
                LIMIT 60
            """, (symbol,))
            
            rows = cur.fetchall()
            if rows:
                closes = np.array([float(r[4]) for r in rows][::-1], dtype=np.float32)
                volumes = np.array([float(r[5]) for r in rows][::-1], dtype=np.float32)
                
                # 计算技术指标
                rsi = self._calculate_rsi(closes)
                macd = self._calculate_macd(closes)
                
                data[symbol] = {
                    'closes': np.array(closes, dtype=np.float32),
                    'volumes': np.array(volumes, dtype=np.float32),
                    'rsi': rsi,
                    'macd': macd
                }
        
        cur.close()
        conn.close()
        return data
    
    def _calculate_rsi(self, closes, period=14):
        """计算RSI"""
        if len(closes) < period + 1:
            return np.zeros(len(closes))
        
        deltas = np.diff(closes)
        gains = np.where(deltas > 0, deltas, 0)
        losses = np.where(deltas < 0, -deltas, 0)
        
        avg_gain = np.mean(gains[:period])
        avg_loss = np.mean(losses[:period])
        
        rsi = np.zeros(len(closes))
        rsi[period] = 100 - (100 / (1 + avg_gain / (avg_loss + 1e-8)))
        
        for i in range(period + 1, len(closes)):
            avg_gain = 0.9 * avg_gain + 0.1 * gains[i-1]
            avg_loss = 0.9 * avg_loss + 0.1 * losses[i-1]
            rsi[i] = 100 - (100 / (1 + avg_gain / (avg_loss + 1e-8)))
        
        return rsi
    
    def _calculate_macd(self, closes, fast=12, slow=26, signal=9):
        """计算MACD"""
        if len(closes) < slow + 1:
            return np.zeros(len(closes))
        
        ema_fast = self._ema(closes, fast)
        ema_slow = self._ema(closes, slow)
        macd = ema_fast - ema_slow
        signal_line = self._ema(macd, signal)
        histogram = macd - signal_line
        
        return np.array([macd[-1], signal_line[-1], histogram[-1]])
    
    def _ema(self, data, period):
        """计算EMA"""
        ema = np.zeros(len(data))
        ema[0] = data[0]
        multiplier = 2 / (period + 1)
        for i in range(1, len(data)):
            ema[i] = (data[i] - ema[i-1]) * multiplier + ema[i-1]
        return ema
    
    def _reset_state(self):
        self.cash = self.initial_cash
        self.shares = 0
        self.current_step = 30
        self.current_symbol_idx = 0
    
    def _get_observation(self):
        if len(self.data) == 0:
            return np.zeros(10, dtype=np.float32)
        
        symbol = list(self.data.keys())[self.current_symbol_idx]
        d = self.data[symbol]
        
        if self.current_step >= len(d['closes']):
            return np.zeros(10, dtype=np.float32)
        
        closes = d['closes'][:self.current_step+1]
        volumes = d['volumes'][:self.current_step+1]
        
        # 价格变化
        p_change = (closes[-1] - closes[-2]) / (closes[-2] + 1e-8) if len(closes) > 1 else 0
        p_change_1 = (closes[-2] - closes[-3]) / (closes[-3] + 1e-8) if len(closes) > 2 else 0
        
        # 成交量变化
        v_change = (volumes[-1] - volumes[-2]) / (volumes[-2] + 1e-8) if len(volumes) > 1 else 0
        
        # 持仓状态
        position_ratio = self.shares * closes[-1] / self.initial_cash
        cash_ratio = self.cash / self.initial_cash
        
        # RSI (归一化到 -1~1)
        rsi = d['rsi'][self.current_step] / 100 * 2 - 1 if self.current_step < len(d['rsi']) else 0
        
        # MACD
        macd = d['macd'] / closes[-1] if closes[-1] > 0 else 0
        
        return np.array([
            p_change, p_change_1, v_change,
            position_ratio, cash_ratio,
            rsi, macd[0], macd[1], macd[2],
            1.0 if self.shares > 0 else 0.0
        ], dtype=np.float32)
    
    def step(self, action):
        symbol = list(self.data.keys())[self.current_symbol_idx]
        d = self.data[symbol]
        price = d['closes'][self.current_step]
        
        # 动作执行
        if action == 0 and self.shares > 0:  # 卖出1/3
            sell = max(1, self.shares // 3)
            self.cash += sell * price * 0.9997
            self.shares -= sell
        elif action == 1:  # 持有
            pass
        elif action == 2:  # 买入1/3
            buy = int((self.cash * 0.3) / price)
            if buy > 0:
                self.cash -= buy * price
                self.shares += buy
        elif action == 3 and self.shares > 0:  # 清仓
            self.cash += self.shares * price * 0.9997
            self.shares = 0
        elif action == 4:  # 满仓
            buy = int(self.cash / price)
            if buy > 0:
                self.cash -= buy * price
                self.shares += buy
        
        # 奖励
        reward = 0
        if self.current_step > 0:
            prev_price = d['closes'][self.current_step - 1]
            if self.shares > 0:
                reward = (price - prev_price) / prev_price * 10  # 持仓收益放大
        
        # 风险惩罚
        if position_ratio := self.shares * price / self.initial_cash:
            reward -= abs(position_ratio - 0.5) * 0.1  # 仓位偏离惩罚
        
        self.current_step += 1
        
        done = self.current_step >= len(d['closes']) - 1
        
        obs = self._get_observation()
        info = {'value': self.cash + self.shares * price, 'shares': self.shares}
        
        return obs, reward, done, False, info
    
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        
        # 随机选择一只股票
        if len(self.symbols) > 1:
            self.current_symbol_idx = np.random.randint(0, len(self.symbols))
        
        self._reset_state()
        self.current_step = 30
        
        return self._get_observation(), {}


def train_optimized(symbols, steps=10000):
    """训练优化版模型"""
    print(f"🚀 训练多股票模型: {symbols}")
    
    env = OptimizedStockEnv(symbols=symbols, initial_cash=50000)
    
    model = PPO(
        "MlpPolicy",
        env,
        learning_rate=3e-4,
        n_steps=2048,
        batch_size=64,
        n_epochs=10,
        gamma=0.99,
        ent_coef=0.01,  # 增加探索
        verbose=1
    )
    
    print("📊 训练中...")
    model.learn(total_timesteps=steps, progress_bar=True)
    
    return model


def evaluate(model, symbols):
    """评估模型"""
    print(f"\n🔄 评估模型...")
    
    results = []
    for symbol in symbols:
        env = OptimizedStockEnv([symbol], initial_cash=50000)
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
        
        results.append({
            'symbol': symbol,
            'final_value': values[-1],
            'return': (values[-1] - 50000) / 50000 * 100
        })
        print(f"  {symbol}: ¥{values[-1]:.2f} ({(values[-1]-50000)/50000*100:.2f}%)")
    
    return results


if __name__ == "__main__":
    # 强势股列表
    symbols = ['sh688480', 'sh688308', 'sh688257', 'sh600301', 'sh603738']
    
    # 训练
    model = train_optimized(symbols, steps=10000)
    model.save("/tmp/ppo_optimized")
    
    # 评估
    results = evaluate(model, symbols)
    
    # 汇总
    avg_return = np.mean([r['return'] for r in results])
    print(f"\n📊 平均收益率: {avg_return:.2f}%")
