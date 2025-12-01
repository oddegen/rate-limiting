from collections import deque

class SlidingWindowLog:
    def __init__(self, window_size, max_requests):
        """
        Args:
            window_size (float): Duration of the window in seconds.
            max_requests (int): Maximum requests allowed in the window.
        """
        self.window_size = window_size
        self.max_requests = max_requests
        self.request_log = deque()

    def allow_request(self, request_time):
        """
        Checks if a request at request_time is allowed.
        
        Args:
            request_time (float): Timestamp of the request.
            
        Returns:
            bool: True if allowed, False otherwise.
        """
        # Remove timestamps that are outside the window [request_time - window_size, request_time]
        while self.request_log and self.request_log[0] <= request_time - self.window_size:
            self.request_log.popleft()
            
        if len(self.request_log) < self.max_requests:
            self.request_log.append(request_time)
            return True
        else:
            return False
