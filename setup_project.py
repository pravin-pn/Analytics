"""Create the demo board, or supply its number to resume. Requires gh and project scope."""
import json
import subprocess
import sys

owner = "pravin-pn"
repo = owner + "/Analytics"
title = "Analytics | Sales Reporting Pilot"


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True).strip()


def project(command, *args):
    return json.loads(gh("project", command, *args, "--owner", owner, "--format", "json"))


def run():
    if gh("api", "user", "--jq", ".login") != owner:
        sys.exit("Sign in as the repository owner.")
    board = (project("view", sys.argv[1]) if len(sys.argv) > 1
             else project("create", "--title", title))
    if board["title"] != title:
        sys.exit("Unexpected project title")
    number = str(board["number"])
    print("Resume with python setup_project.py", number, flush=True)
    gh("project", "link", number, "--owner", owner, "-R", repo)
    def fields():
        return {f["name"]: f for f in project("field-list", number)["fields"]}
    original = fields()
    for key, options in {"Lead team": "Hub,North,South", "Priority": "P0,P1,P2",
                         "Start": "", "Target": "", "Stage": "Portfolio,Decision,Build,Review,Acceptance,Release,Support,Idea"}.items():
        if key not in original:
            extra = ["SINGLE_SELECT", "--single-select-options", options] if options else ["DATE"]
            project("field-create", number, "--name", key, "--data-type", *extra)
    schema = fields()
    for i, row in enumerate([
        "Hub P0 Portfolio 01-04 02-12", "Hub P0 Decision 01-04 01-15",
        "Hub P1 Build 01-04 01-15", "Hub P0 Build 01-18 01-29",
        "North P1 Review 01-18 01-29", "South P1 Review 01-18 01-29",
        "North P0 Acceptance 02-01 02-03", "Hub P1 Release 02-04 02-05",
        "South P2 Support 02-08 02-12", "South P2 Idea", "North P2 Idea"], 1):
        item = project("item-add", number, "--url", f"https://github.com/{repo}/issues/{i}")
        values = dict(zip(["Lead team","Priority","Stage","Start","Target"],row.split()))
        values["Status"] = "Done" if i == 3 else "In Progress" if i in (1,2,5) else "Todo"
        for key, value in values.items():
            field = schema[key]
            if key in ("Start", "Target"):
                args = ["--date", "2027-" + value]
            else:
                option = next(o for o in field["options"] if o["name"].lower() == value.lower())
                args = ["--single-select-option-id", option["id"]]
            gh("project","item-edit","--id",item["id"],"--project-id",board["id"],
               "--field-id",field["id"],*args)
    print(board["url"])


if __name__ == "__main__":
    run()
