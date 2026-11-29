import sys
from linkcheck.runner import check_urls


def main():
    if len(sys.argv) > 1:
        p = sys.argv[1]
    else:
        p = "urls.txt"
    f = open(p)
    lines = f.readlines()
    f.close()
    u = []
    for l in lines:
        if l.strip() != "":
            if not l.startswith("#"):
                u.append(l.strip())
    r = check_urls(u)
    ok_count = 0
    broken_count = 0
    for x in r:
        if x["ok"] == True:
            ok_count = ok_count + 1
            print(x["url"] + " -> " + str(x["status"]) + " OK")
        else:
            broken_count = broken_count + 1
            if x.get("error"):
                print(x["url"] + " -> BROKEN (" + x["error"] + ")")
            else:
                print(x["url"] + " -> BROKEN (" + str(x["status"]) + ")")
    print("---")
    print(str(ok_count) + " ok, " + str(broken_count) + " broken")


if __name__ == "__main__":
    main()
