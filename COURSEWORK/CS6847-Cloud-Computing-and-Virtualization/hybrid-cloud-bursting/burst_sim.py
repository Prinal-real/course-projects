import argparse, random, statistics

def demand_profile(t):
    base = 80 + 50*(0.5+0.5*random.random())
    if 9 <= (t%24) <= 18: base *= 1.5
    return int(base)

def simulate(ticks, cap):
    records = []
    for t in range(ticks):
        load = demand_profile(t)
        onprem = min(load, cap)
        cloud = max(0, load-cap)
        latency_ms = 20 + (cloud>0)*15  # simple penalty
        cost_cloud = cloud * 0.0006
        slo = latency_ms <= 50
        records.append((t, load, onprem, cloud, latency_ms, cost_cloud, slo))
    return records

if __name__=="__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--ticks", type=int, default=24)
    ap.add_argument("--cap", type=int, default=100)
    args = ap.parse_args()
    recs = simulate(args.ticks, args.cap)
    breaches = sum(1 for r in recs if not r[6])
    total_cost = sum(r[5] for r in recs)
    avg_latency = statistics.mean(r[4] for r in recs)
    print(f"SLO breaches: {breaches}/{len(recs)} | avg latency: {avg_latency:.1f} ms | est cloud cost: ${total_cost:.2f}")
    for r in recs:
        print(f"T{r[0]:02d} load={r[1]:3d} onprem={r[2]:3d} cloud={r[3]:3d} latency={r[4]}ms cost=${r[5]:.2f}")
