import argparse, random, math

def gen_hosts(n):
    return [{"id":f"h{i}", "cpu":64, "ram":256, "cpu_free":64, "ram_free":256, "cost":1.0} for i in range(n)]

def gen_vms(n):
    vms = []
    for i in range(n):
        cpu = random.choice([1,2,4,8,16])
        ram = random.choice([2,4,8,16,32,64])
        vms.append({"id":f"vm{i}", "cpu":cpu, "ram":ram})
    return vms

def place_vms(hosts, vms):
    # First-Fit Decreasing by CPU
    vms = sorted(vms, key=lambda x:(x["cpu"], x["ram"]), reverse=True)
    placement = {}
    for vm in vms:
        for h in hosts:
            if h["cpu_free"]>=vm["cpu"] and h["ram_free"]>=vm["ram"]:
                placement[vm["id"]] = h["id"]
                h["cpu_free"] -= vm["cpu"]
                h["ram_free"] -= vm["ram"]
                break
        else:
            # add new host if none fits
            nid = f"h{len(hosts)}"
            hosts.append({"id":nid, "cpu":64, "ram":256, "cpu_free":64-vm["cpu"], "ram_free":256-vm["ram"], "cost":1.0})
            placement[vm["id"]] = nid
    return placement, hosts

def metrics(hosts, total_vms):
    used_hosts = [h for h in hosts if h["cpu_free"]<h["cpu"] or h["ram_free"]<h["ram"]]
    avg_cpu = sum((h["cpu"]-h["cpu_free"])/h["cpu"] for h in used_hosts)/max(1,len(used_hosts))
    avg_ram = sum((h["ram"]-h["ram_free"])/h["ram"] for h in used_hosts)/max(1,len(used_hosts))
    cost = len(used_hosts) * 1.0
    return {"used_hosts":len(used_hosts), "total_hosts":len(hosts), "avg_cpu_util":round(avg_cpu,2), "avg_ram_util":round(avg_ram,2), "est_cost":cost, "vms":total_vms}

if __name__=="__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--hosts", type=int, default=5)
    ap.add_argument("--vms", type=int, default=30)
    args = ap.parse_args()
    hosts = gen_hosts(args.hosts)
    vms = gen_vms(args.vms)
    placement, hosts = place_vms(hosts, vms)
    m = metrics(hosts, args.vms)
    print("Placement summary:", m)
