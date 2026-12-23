def load_data(filename):
    data = []
    with open(filename, "r") as file:
        for line in file:
            data.append(line.strip().split(" "))
    # for line in data:
    #    print(line)
    og_length = len(data)
    betweens = [
        dict(
            name=x[0],
            bet1=x[-3],
            bet2=x[-1]
        )
        for x in data if x[2] == "between"
    ]
    # print("betweens: ", len(betweens))

    vectors = [
        dict(
            name=x[0],
            vect=tuple(map(int, x[2].split(","))),
            frm=x[-1]
        )
        for x in data if "," in x[2]
    ]

    knowns = [
        dict(
            name=x[0],
            pos=tuple(map(int, x[-1].split(",")))
        )
        for x in data if x[2] == "at"
    ]
    return betweens, vectors, knowns

if __name__ == "__main__":

    betweens, vectors, knowns = load_data("data.txt")

    # match_counter = 0
    # for b in betweens:
    #    for v in vectors:
    #        if b["bet1"] == v["name"] and b["bet2"] == v["frm"]:
    #            match_counter += 1

    # print((len(betweens)+len(vectors)+len(knowns))==len(data))
    # everyone is here
    print(len(knowns))

    while True:
        changes = 0
        for k in knowns:
            linked = [x for x in vectors if x["frm"] == k["name"]]
            if len(linked) > 0:
                for l in linked:
                    dick = dict(
                        name=l["name"],
                        pos=tuple(map(lambda x, y: x + y, k["pos"], l["vect"]))
                    )
                    knowns.append(dick)
                    vectors.remove(l)
                    changes += 1
        for v in vectors:
            linked = [x for x in betweens if
                x["bet1"] == v["name"] and x["bet2"] == v["frm"]]
            if len(linked) > 0:
                for l in linked:
                    dick = dict(
                        name=l["name"],
                        vect=tuple(map(lambda x: x / 2, v["vect"])),
                        frm=v["frm"]
                    )
                    vectors.append(dick)
                    betweens.remove(l)
                    changes += 1
        for b in betweens:
            point_1 = [x for x in knowns if x["name"] == b["bet1"]]
            point_2 = [x for x in knowns if x["name"] == b["bet2"]]
            if len(point_1) > 0 and len(point_2) > 0:
                dick = dict(
                    name=b["name"],
                    pos=tuple(
                        map(
                            lambda x, y: x + (y - x) / 2,
                            point_1[0]["pos"],
                            point_2[0]["pos"]
                        )
                    ),
                )
                knowns.append(
                    dick
                )
                betweens.remove(b)
                changes += 1
        if changes == 0:
            break
    #print("Verifying data:", len(knowns) + len(betweens) + len(vectors) == og_length)
    print(f"there are {len(knowns) + len(betweens) + len(vectors)} entries")

    print(next((n for n in vectors if n["name"] == "RBRW"), None))
    print(next((n for n in knowns if n["name"] == "RBRW"), None))

