import argparse, collections, ipaddress, json, re
from pathlib import Path
PATTERN=re.compile(r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>\S+) port \d+")
def analyze(lines,threshold=5):
    attempts=collections.Counter()
    users=collections.Counter()
    for line in lines:
        match=PATTERN.search(line)
        if not match: continue
        try: ip=str(ipaddress.ip_address(match["ip"]))
        except ValueError: continue
        attempts[ip]+=1; users[match["user"]]+=1
    return {"failed_attempts":sum(attempts.values()),"by_ip":dict(attempts.most_common()),"by_user":dict(users.most_common()),"review_sources":[ip for ip,count in attempts.most_common() if count>=threshold]}
def main():
    p=argparse.ArgumentParser(); p.add_argument("log",type=Path); p.add_argument("--threshold",type=int,default=5)
    a=p.parse_args()
    if a.threshold<1: p.error("threshold must be positive")
    with a.log.open(encoding="utf-8",errors="replace") as f: print(json.dumps(analyze(f,a.threshold),indent=2))
if __name__=="__main__": main()
