"""Verify same-origin references without external services; optionally probe outbound links."""
import argparse, concurrent.futures, json, subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids = [], set()
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        for attr in ("href","src"):
            if values.get(attr):
                self.links.append(values[attr])

def main():
    args=argparse.ArgumentParser()
    args.add_argument("--probe",action="store_true")
    options=args.parse_args()
    root=Path(__file__).resolve().parents[1]
    paths=("", "over-mij", "fromu", "mifamiribuku", "familiekring", "maatschappij", "contact")
    urls=set()
    count=0
    for route in paths:
        f=root/route/"index.html"
        for link in Links(f).links:
            u=urlsplit(urljoin("https://fabianvroom.org/"+(route+"/" if route else ""),link))
            if u.hostname!="fabianvroom.org":
                if u.scheme=="https": urls.add(u.geturl())
                continue
            local=root/u.path.lstrip("/")
            if local.is_dir(): local/="index.html"
            assert local.is_file(), (f,u.geturl())
            if u.fragment:
                assert u.fragment in Links(local).ids,(f,u.geturl())
            count+=1
    print(json.dumps({"internal_references":count,"unique_outbound":len(urls)}),flush=True)
    if options.probe:
        def check(u):
            r=subprocess.run(["curl","-LsS","--max-time","14","--retry","1","-o","/dev/null","-w","%{http_code}",u],capture_output=True,text=True)
            return {"url":u,"status":r.stdout[-3:],"error":r.stderr.strip()}
        with concurrent.futures.ThreadPoolExecutor(5) as pool:
            print(json.dumps(list(pool.map(check,sorted(urls))),ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
