"""Writes a SLSA v1 provenance predicate for this workflow run. Usage: provenance.py OUT [BASE_DIGEST]"""
import json, os, sys
e = os.environ
repo = e["GITHUB_SERVER_URL"] + "/" + e["GITHUB_REPOSITORY"]
path, ref = e["GITHUB_WORKFLOW_REF"].split("/", 2)[2].split("@", 1)
p = {"buildDefinition": {
        "buildType": "https://actions.github.io/buildtypes/workflow/v1",
        "externalParameters": {"workflow": {"repository": repo, "path": path, "ref": ref}},
        "internalParameters": {},
        "resolvedDependencies": [{"uri": "git+%s@%s" % (repo, ref), "digest": {"gitCommit": e["GITHUB_SHA"]}}]},
     "runDetails": {
        "builder": {"id": repo + "/" + path + "@" + ref},
        "metadata": {"invocationId": "%s/actions/runs/%s/attempts/%s" % (repo, e["GITHUB_RUN_ID"], e["GITHUB_RUN_ATTEMPT"])}}}
if len(sys.argv) > 2:
    p["base_images"] = [{"final_stage": True, "digest": sys.argv[2]}]
json.dump(p, open(sys.argv[1], "w"))
