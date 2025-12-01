import math

class FixedWindowCounter:
    def __init__(self, window_size, max_requests):
        """
        Args:
            window_size (float): Duration of the window in seconds.
            max_requests (int): Maximum requests allowed per window.
        """
        self.window_size = window_size
        self.max_requests = max_requests
        self.windows = {} # Map window_start_time -> count

    def allow_request(self, request_time):
        """
        Checks if a request at request_time is allowed.
        
        Args:
            request_time (float): Timestamp of the request.
            
        Returns:
            bool: True if allowed, False otherwise.
        """
        # Calculate the start of the window for this request
        window_start = math.floor(request_time / self.window_size) * self.window_size
        
        # Cleanup old windows (optional, for memory efficiency in long simulations)
        # In a real system, we'd use a TTL or periodic cleanup. 
        # Here we can just keep the current one or clear very old ones if needed.
        # For simplicity in simulation, we can just access the current window.
        
        current_count = self.windows.get(window_start, 0)
        
        if current_count < self.max_requests:
            self.windows[window_start] = current_count + 1
            return True
        else:
            return False
