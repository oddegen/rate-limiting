import matplotlib.pyplot as plt
import numpy as np
import os
from simulation import run_simulation
from algorithms.token_bucket import TokenBucket
from algorithms.fixed_window import FixedWindowCounter
from algorithms.sliding_window_log import SlidingWindowLog
from data.data_generator import generate_constant_traffic, generate_poisson_traffic, generate_burst_traffic

def plot_results(results_log, title, filename):
    """
    Plots the allowed vs dropped requests over time.
    """
    timestamps = [r[0] for r in results_log]
    decisions = [r[1] for r in results_log]
    
    # Separate allowed and dropped
    allowed_ts = [t for t, d in zip(timestamps, decisions) if d]
    dropped_ts = [t for t, d in zip(timestamps, decisions) if not d]
    
    # Binning
    if not timestamps:
        return
        
    bins = np.arange(0, np.ceil(max(timestamps)) + 1, 1)
    
    allowed_hist, _ = np.histogram(allowed_ts, bins=bins)
    dropped_hist, _ = np.histogram(dropped_ts, bins=bins)
    
    plt.figure(figsize=(12, 6))
    plt.bar(bins[:-1], allowed_hist, width=1.0, align='edge', label='Allowed', alpha=0.7, color='green')
    plt.bar(bins[:-1], dropped_hist, width=1.0, align='edge', bottom=allowed_hist, label='Dropped', alpha=0.7, color='red')
    
    plt.title(title)
    plt.xlabel('Time (s)')
    plt.ylabel('Requests per Second')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(filename)
    plt.close()

def run_experiment(name, traffic, limit, algorithms, output_dir):
    """
    Runs an experiment with multiple algorithms on the same traffic.
    """
    print(f"Running Experiment: {name}")
    print(f"Traffic: {len(traffic)} requests, Limit: {limit} RPS")
    
    stats = []
    
    for algo_name, algo_instance in algorithms.items():
        print(f"  Testing {algo_name}...")
        res = run_simulation(algo_instance, traffic)
        
        # Plot individual result
        filename = os.path.join(output_dir, f"{name.lower().replace(' ', '_')}_{algo_name.lower().replace(' ', '_')}.png")
        plot_results(res['log'], f"{name} - {algo_name}", filename)
        
        stats.append({
            "Algorithm": algo_name,
            "Allowed": res['allowed_requests'],
            "Dropped": res['dropped_requests'],
            "Rate": res['allowed_requests'] / res['total_requests'] if res['total_requests'] > 0 else 0
        })
        
    return stats

def run_all_experiments(duration, limit, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    # Scenarios
    scenarios = [
        ("Constant Load", generate_constant_traffic(duration, limit * 1.2)), # Slight overload
        ("Poisson Load", generate_poisson_traffic(duration, limit * 1.2)),
        ("Burst Load", generate_burst_traffic(duration, limit * 0.5, limit * 5, 0.1, 1.0))
    ]
    
    all_stats = {}
    
    for name, traffic in scenarios:
        # Re-instantiate algorithms for each run to reset state
        algos = {
            "Token Bucket": TokenBucket(capacity=limit, refill_rate=limit),
            "Fixed Window": FixedWindowCounter(window_size=1.0, max_requests=limit),
            "Sliding Window": SlidingWindowLog(window_size=1.0, max_requests=limit)
        }
        
        stats = run_experiment(name, traffic, limit, algos, output_dir)
        all_stats[name] = stats

    # Print Summary Table
    print("\n=== Summary Results ===")
    for name, stats in all_stats.items():
        print(f"\nScenario: {name}")
        print(f"{'Algorithm':<20} | {'Allowed':<10} | {'Dropped':<10} | {'Accept Rate':<10}")
        print("-" * 60)
        for s in stats:
            print(f"{s['Algorithm']:<20} | {s['Allowed']:<10} | {s['Dropped']:<10} | {s['Rate']:.2%}")
            
    print(f"\nCheck '{output_dir}' folder for graphs.")
