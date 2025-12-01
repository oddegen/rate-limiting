import argparse
from analysis import run_all_experiments

def main():
    parser = argparse.ArgumentParser(description="Rate Limiting Algorithms Simulation")
    
    parser.add_argument(
        "--duration", 
        type=float, 
        default=60.0, 
        help="Duration of the simulation in seconds (default: 60.0)"
    )
    
    parser.add_argument(
        "--limit", 
        type=int, 
        default=10, 
        help="Rate limit in requests per second (default: 10)"
    )
    
    parser.add_argument(
        "--output", 
        type=str, 
        default="results", 
        help="Directory to save results and plots (default: results)"
    )
    
    args = parser.parse_args()
    
    print(f"Starting simulation with:")
    print(f"  Duration: {args.duration}s")
    print(f"  Limit: {args.limit} RPS")
    print(f"  Output: {args.output}")
    print("-" * 30)
    
    run_all_experiments(args.duration, args.limit, args.output)

if __name__ == "__main__":
    main()
