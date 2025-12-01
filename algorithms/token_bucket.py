class TokenBucket:
    def __init__(self, capacity, refill_rate):
        """
        Args:
            capacity (int): Maximum number of tokens in the bucket.
            refill_rate (float): Tokens added per second.
        """
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.tokens = capacity
        self.last_refill_time = 0

    def allow_request(self, request_time):
        """
        Checks if a request at request_time is allowed.
        
        Args:
            request_time (float): Timestamp of the request.
            
        Returns:
            bool: True if allowed, False otherwise.
        """
        # Calculate tokens to add
        time_elapsed = request_time - self.last_refill_time
        
        # Only refill if time has moved forward (handles simultaneous requests)
        if time_elapsed > 0:
            tokens_to_add = time_elapsed * self.refill_rate
            self.tokens = min(self.capacity, self.tokens + tokens_to_add)
            self.last_refill_time = request_time
        
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        else:
            return False
