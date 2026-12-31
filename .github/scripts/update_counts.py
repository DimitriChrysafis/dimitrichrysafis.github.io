import base64
import json
import os
import re
import subprocess
import sys

SITE = "repos/DimitriChrysafis/dimitrichrysafis.github.io/contents/index.html"
COUNTS = "repos/DimitriChrysafis/DimitriChrysafis/contents/.github/contributions.json"


def read(path):
    data = json.loads(subprocess.check_output(["gh", "api", path + "?ref=main"]))
    return data["sha"], base64.b64decode(data["content"]).decode()


def update(html, data):
    def replace(prefix, suffix, value):
        nonlocal html
        pattern = re.escape(prefix) + r"([0-9]+)" + re.escape(suffix)
        matches = list(re.finditer(pattern, html))
        if len(matches) != 1 or type(value) is not int or value < int(matches[0][1]):
            raise ValueError("Unexpected page format or decreasing count")
        start, end = matches[0].span(1)
        html = html[:start] + str(value) + html[end:]

    replace("I&rsquo;ve had ", " pull requests merged across all repositories.", data["total"])
    for repo, name in [("unslothai/unsloth", "Unsloth"), ("Neywa-Labs/mlx-audio", "MLX&nbsp;Audio"),
                       ("0xShug0/audio.cpp", "audio.cpp"), ("rohitg00/agentmemory", "agentmemory")]:
        replace(f'<a href="https://github.com/{repo}">{name}</a> (', ")", data["projects"][repo])
    return html


if __name__ == "__main__":
    sha, html = read(SITE)
    updated = update(html, json.loads(read(COUNTS)[1]))
    if updated == html:
        print("Counts already current")
    elif sys.argv[1:] == ["--publish"]:
        payload = {"branch": "main", "message": "refresh merged pull request counts",
                   "sha": sha, "content": base64.b64encode(updated.encode()).decode()}
        subprocess.run(["gh", "api", "-X", "PUT", SITE, "--input", "-", "--silent"],
                       input=json.dumps(payload), text=True, check=True)
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            print("updated=true", file=output)
    else:
        print("Counts changed")
