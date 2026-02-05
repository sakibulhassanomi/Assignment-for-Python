import yfinance as yf
import pandas as pd


class GoldenCrossBot:
    def __init__(self, symbol, start_date, end_date, budget=5000):
        self.symbol = symbol        
        self.start_date = start_date 
        self.end_date = end_date     
        self.budget = budget         
        self.balance = budget        
        self.position = 0            
        self.data = None

  
    def fetch_and_clean_data(self):
     
        df = yf.download(self.symbol, start=self.start_date, end=self.end_date, progress=False)
        
       
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
            
      
        self.data = df.drop_duplicates().ffill()

    def generate_signals(self):
        self.data['MA50'] = self.data['Close'].rolling(window=50).mean()
        self.data['MA200'] = self.data['Close'].rolling(window=200).mean()
        
        self.data = self.data.dropna(subset=['MA200']).copy()
        self.data['Signal'] = 0
        self.data.loc[self.data['MA50'] > self.data['MA200'], 'Signal'] = 1

    def execute_strategy(self):
        for i in range(len(self.data)):
            current_price = float(self.data['Close'].iloc[i])
            current_signal = self.data['Signal'].iloc[i]

            if current_signal == 1 and self.position == 0:
                self.position = self.balance // current_price
                self.balance -= (self.position * current_price)
                if self.position > 0:
                    print(f"BUY: {self.position} shares at ${current_price:.2f}")
            elif current_signal == 0 and self.position > 0:
                self.balance += (self.position * current_price)
                print(f"SELL: {self.position} shares at ${current_price:.2f}")
                self.position = 0

            if i == len(self.data) - 1 and self.position > 0:
                self.balance += (self.position * current_price)
                print(f"FORCE CLOSE: Sold at ${current_price:.2f}")
                self.position = 0

    def evaluate(self):
        profit_loss = self.balance - self.budget
        print(f"\n--- ফলাফল ---")
        print(f"প্রাথমিক বাজেট: ${self.budget}")
        print(f"বর্তমান ব্যালেন্স: ${self.balance:.2f}")
        print(f"মোট লাভ/ক্ষতি: ${profit_loss:.2f}")

bot = GoldenCrossBot("AAPL", "2018-01-01", "2023-12-31")
bot.fetch_and_clean_data()
bot.generate_signals()
bot.execute_strategy()
bot.evaluate()