# Rate Limiting Algorithms Simulation

This project simulates and evaluates the effectiveness of three common rate limiting algorithms: **Token Bucket**, **Fixed Window Counter**, and **Sliding Window Log**. It allows you to test these algorithms under various traffic patterns (Constant, Poisson, Burst) and visualize the results.

## 1. Algorithms Explained

### Token Bucket
The Token Bucket algorithm controls the rate of traffic by maintaining a bucket of tokens.
- **Mechanism**: Tokens are added to the bucket at a fixed refill rate. The bucket has a maximum capacity, discarding any tokens added beyond this limit.
- **Enforcement**: When a request arrives, it attempts to consume a token. If a token is available, the request is allowed; otherwise, it is dropped.
- **Characteristics**: This algorithm allows for bursts of traffic up to the bucket's capacity while enforcing a long-term average rate.

```mermaid
flowchart TD
    Start(Request arrives at t) --> Refill{Refill Bucket}
    Refill -->|Add tokens based on time elapsed| Check[Check Token Count]
    Check -->|Tokens > 0| Decrement[Decrement Token]
    Decrement --> Allow((Allow))
    Check -->|Tokens = 0| Drop((Drop))
```

### Fixed Window Counter
The Fixed Window Counter algorithm divides time into discrete, fixed-size windows (e.g., 1 second).
- **Mechanism**: A counter tracks the number of requests received within the current window.
- **Enforcement**: If the counter exceeds the defined limit, subsequent requests within that window are dropped. The counter resets to zero at the start of each new window.
- **Characteristics**: This approach is memory efficient but susceptible to "boundary attacks," where a burst of traffic at the end of one window and the start of the next can result in twice the allowed rate.

```mermaid
flowchart TD
    Start(Request arrives at t) --> CalcWindow[Calculate Window Key]
    CalcWindow --> Fetch[Get Counter for Key]
    Fetch --> Check{Counter < Limit?}
    Check -->|Yes| Increment[Increment Counter]
    Increment --> Allow((Allow))
    Check -->|No| Drop((Drop))
```

### Sliding Window Log
The Sliding Window Log algorithm maintains a precise log of request timestamps.
- **Mechanism**: A dynamic window moves with time (e.g., the window covers the interval `[current_time - window_size, current_time]`).
- **Enforcement**: Upon a request's arrival, the system counts the number of logs within the current window. If the count is below the limit, the request is allowed and logged; otherwise, it is dropped.
- **Characteristics**: This method provides highly accurate rate limiting and smooths traffic effectively, but it incurs higher memory and computational costs due to log storage and processing.

```mermaid
flowchart TD
    Start(Request arrives at t) --> Clean[Remove timestamps < t - Window]
    Clean --> Count[Count timestamps in log]
    Count --> Check{Count < Limit?}
    Check -->|Yes| Log[Add t to log]
    Log --> Allow((Allow))
    Check -->|No| Drop((Drop))
```

## 2. Conceptual Model

### System Overview
The system is modeled as a discrete-time simulation using **SimPy**.
- **Traffic Generator**: Produces requests with timestamps `t`.
- **Rate Limiter**: Decides `Allow` or `Drop` based on logic.
- **Metrics Collector**: Records results for analysis.

**Assumption**: Requests arriving at the exact same timestamp are processed sequentially (atomic processing).

### System Architecture
```mermaid
graph LR
    G[Traffic Generator] -->|Request(t)| RL[Rate Limiter]
    RL -->|Allow| S[Server/Consumer]
    RL -->|Drop| D[Dropped Requests]
    RL -.->|Log Decision| M[Metrics Collector]
    style RL fill:#f9f,stroke:#333,stroke-width:2px
```

## 3. Tutorial: How to Test

### Prerequisites
Ensure you have the dependencies installed:
```bash
python3 -m venv venv
source venv/bin/activate
pip install simpy numpy matplotlib
```

### Running a Basic Simulation
To run the simulation with default settings (60 seconds, 10 RPS limit):
```bash
python3 main.py
```
This will:
1.  Generate traffic patterns (Constant, Poisson, Burst).
2.  Run all 3 algorithms against each pattern.
3.  Print a summary table to the console.
4.  Save graphs to the `results/` directory.

### Customizing Experiments
You can adjust the duration, rate limit, and output folder using CLI arguments.

**Example: Testing a High Load**
Simulate 30 seconds with a limit of 50 requests per second:
```bash
python3 main.py --duration 30 --limit 50 --output results_high_load
```

**Example: Quick Test**
Run a short 10-second test:
```bash
python3 main.py --duration 10 --limit 5
```

### Interpreting Results
After running the simulation, check the `results/` folder (or your custom output folder). You will find images like:
- `constant_load_token_bucket.png`: Shows how the Token Bucket handled constant traffic.
- `burst_load_sliding_window.png`: Shows how the Sliding Window handled bursty traffic.

**Green Bars** = Allowed Requests
**Red Bars** = Dropped Requests
