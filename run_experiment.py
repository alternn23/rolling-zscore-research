import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt
from rolling_stats import RollingZScore

def run_real_market_experiment():
      print("Downloading real S&P 500 market data...")
      
      ticker_data = yf.Ticker('^GSPC').history(start='2000-01-01', end='2024-01-01')
      real_returns = ticker_data['Close'].pct_change().dropna().values      
      real_returns = (real_returns - np.mean(real_returns)) / np.std(real_returns)
      
      N_POINTS = len(real_returns)
      print(f"Loaded {N_POINTS} real trading days.")
      
      Z_THRESHOLD = 3.0
      window_sizes = [10, 30, 50, 100, 250, 500]
      real_rates = []

      print("Running real data through O(1) rolling window...")

      for w in window_sizes:
            tracker = RollingZScore(w)
            alarms = 0
            for x in real_returns:
                  z = tracker.update(x)
                  if abs(z) > Z_THRESHOLD:
                        alarms += 1
                  
            rate = (alarms / N_POINTS) * 100
            real_rates.append(rate)
            print(f"Window {w}: {rate:.4f}% false alarms")

      print("Generating chart...")
      plt.figure(figsize=(10, 6))
      plt.plot(window_sizes, real_rates, marker='o', color='red', linewidth=2, label='S&P 500 Real Data')
      
      plt.axhline(y=0.27, color='green', linestyle='--', linewidth=2, label='Theoretical Expectation (0.27%)')
      
      plt.title('The 3-Sigma Illusion: False Alarms on the S&P 500')
      plt.xlabel('Rolling Window Size (Days)')
      plt.ylabel('False Alarm Rate (%)')
      plt.xticks(window_sizes, window_sizes)
      plt.legend()
      plt.grid(True, alpha=0.3)
      
      plt.savefig('sp500_results.png', dpi=300)
      print("Success: Chart saved as 'sp500_results.png'")

if __name__ == "__main__":
    run_real_market_experiment()