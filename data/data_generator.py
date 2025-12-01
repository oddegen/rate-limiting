import numpy as np
import matplotlib.pyplot as plt
import os

def generate_constant_traffic(total_duration, rate):
    """
    Generates requests at a constant rate.
    
    Args:
        total_duration (float): Total duration in seconds.
        rate (float): Requests per second.
        
    Returns:
        np.array: Array of timestamps.
    """
    num_requests = int(total_duration * rate)
    return np.linspace(0, total_duration, num_requests)

def generate_poisson_traffic(total_duration, rate):
    """
    Generates requests following a Poisson process (exponential inter-arrival times).
    
    Args:
        total_duration (float): Total duration in seconds.
        rate (float): Average requests per second (lambda).
        
    Returns:
        np.array: Array of timestamps.
    """
    # Expected number of requests
    expected_requests = int(total_duration * rate * 1.2) # Generate a bit more to be safe
    
    # Generate inter-arrival times
    inter_arrivals = np.random.exponential(1.0 / rate, expected_requests)
    
    # Calculate timestamps
    timestamps = np.cumsum(inter_arrivals)
    
    # Filter out timestamps beyond total_duration
    return timestamps[timestamps <= total_duration]

def generate_burst_traffic(total_duration, normal_rate, burst_rate, burst_probability, burst_duration):
    """
    Generates traffic with occasional bursts.
    
    Args:
        total_duration (float): Total duration in seconds.
        normal_rate (float): Normal requests per second.
        burst_rate (float): Burst requests per second.
        burst_probability (float): Probability of a burst starting at any second.
        burst_duration (float): Duration of a burst in seconds.
        
    Returns:
        np.array: Array of timestamps.
    """
    timestamps = []
    current_time = 0
    
    while current_time < total_duration:
        # Determine if we are in a burst or normal period
        is_burst = np.random.random() < burst_probability
        
        # Duration of this segment (1 second or remaining time)
        segment_duration = min(1.0, total_duration - current_time)
        
        current_rate = burst_rate if is_burst else normal_rate
        
        # Generate requests for this segment
        if is_burst:
             # For burst, we can use constant or high-rate poisson. Let's use high-rate poisson for variability
             num_requests = int(np.random.poisson(current_rate * segment_duration))
             segment_timestamps = np.sort(np.random.uniform(current_time, current_time + segment_duration, num_requests))
        else:
             # Normal traffic (Poisson)
             num_requests = int(np.random.poisson(current_rate * segment_duration))
             segment_timestamps = np.sort(np.random.uniform(current_time, current_time + segment_duration, num_requests))
        
        timestamps.extend(segment_timestamps)
        current_time += segment_duration
        
    return np.array(timestamps)

def plot_traffic_distribution(timestamps, title, filename):
    """
    Plots the traffic distribution (requests per second).
    """
    if len(timestamps) == 0:
        print(f"No data to plot for {title}")
        return

    # Bin the timestamps into 1-second intervals
    bins = np.arange(0, np.ceil(timestamps.max()) + 1, 1)
    hist, _ = np.histogram(timestamps, bins=bins)
    
    plt.figure(figsize=(10, 5))
    plt.bar(bins[:-1], hist, width=1.0, align='edge', alpha=0.7)
    plt.title(title)
    plt.xlabel('Time (s)')
    plt.ylabel('Requests per Second')
    plt.grid(True, alpha=0.3)
    plt.savefig(filename)
    plt.close()

if __name__ == "__main__":
    # Test and generate plots
    os.makedirs("results", exist_ok=True)
    
    print("Generating Constant Traffic...")
    constant_ts = generate_constant_traffic(60, 10)
    plot_traffic_distribution(constant_ts, "Constant Traffic (10 RPS)", "results/dist_constant.png")
    
    print("Generating Poisson Traffic...")
    poisson_ts = generate_poisson_traffic(60, 10)
    plot_traffic_distribution(poisson_ts, "Poisson Traffic (Avg 10 RPS)", "results/dist_poisson.png")
    
    print("Generating Burst Traffic...")
    burst_ts = generate_burst_traffic(60, 5, 50, 0.1, 1.0)
    plot_traffic_distribution(burst_ts, "Burst Traffic (Normal 5, Burst 50)", "results/dist_burst.png")
    
    print("Done. Check 'results' folder for plots.")
