from collections import deque
import math

class RollingZScore :
      def __init__ (self, window_size) :
            self.window_size = window_size
            self.window = deque(maxlen=window_size)
            self.mean = 0.0
            # M2 -> sum of squared differences from the mean
            self.M2 = 0.0

      def update (self, x) :
            # welford's algorithm

            n = len(self.window)
            if n < self.window_size :
                  self.window.append(x)
                  n += 1
                  delta = x - self.mean
                  self.mean += delta / n
                  self.M2 += delta * (x - self.mean)
            else :
                  x_out = self.window[0]
                  self.window.append(x)
                  delta_in = x - self.mean
                  delta_out = x_out - self.mean

                  self.mean += (x - x_out) / self.window_size
                  self.M2 += delta_in * (x - self.mean) - delta_out * (x_out - self.mean)
                  self.M2 = max(0.0, self.M2)

            current_n = len(self.window)
            if current_n < 2 :
                  return 0.0
            
            variance = self.M2 / (current_n - 1)
            standard_dev = math.sqrt(max(0.0, variance))

            if standard_dev > 0 :
                  return (x - self.mean) / standard_dev
            return 0.0