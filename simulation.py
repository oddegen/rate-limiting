import simpy
import time
import numpy as np
from algorithms.token_bucket import TokenBucket
from algorithms.fixed_window import FixedWindowCounter
from algorithms.sliding_window_log import SlidingWindowLog

def traffic_generator(env, traffic_data, algorithm, results_log, counters):
    """
    SimPy process that generates traffic based on pre-calculated timestamps.
    """
    # traffic_data is a sorted list of timestamps
    # We need to yield timeouts to match the inter-arrival times
    
    current_time = 0
    
    for req_time in traffic_data:
        # Wait until the request time
        delay = req_time - current_time
        if delay > 0:
            yield env.timeout(delay)
        
        current_time = req_time
        
        # Process request
        allowed = algorithm.allow_request(env.now)
        
        if allowed:
            counters['allowed'] += 1
        else:
            counters['dropped'] += 1
            
        results_log.append((env.now, allowed))

def run_simulation(algorithm, traffic_data):
    """
    Runs the simulation for a given algorithm and traffic data using SimPy.
    
    Args:
        algorithm (RateLimiter): Instance of the rate limiter algorithm.
        traffic_data (np.array): Array of request timestamps.
        
    Returns:
        dict: Simulation results including allowed/dropped counts and logs.
    """
    env = simpy.Environment()
    
    counters = {'allowed': 0, 'dropped': 0}
    results_log = []
    
    # Start the traffic generator process
    env.process(traffic_generator(env, traffic_data, algorithm, results_log, counters))
    
    start_real_time = time.time()
    
    # Run the simulation until the last request is processed
    if len(traffic_data) > 0:
        env.run(until=traffic_data[-1] + 0.1)
    else:
        env.run(until=1.0)
        
    end_real_time = time.time()
    
    return {
        "total_requests": len(traffic_data),
        "allowed_requests": counters['allowed'],
        "dropped_requests": counters['dropped'],
        "execution_time": end_real_time - start_real_time,
        "log": results_log
    }
