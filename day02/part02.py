# this is just to initialize the map
pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
distances = {(None,c1):pattern.find(c1,1) for c1 in "roygbv"}
for c1 in "roygbv":
    for c2 in "roygbv":
        pos_c1 = pattern.find(c1)
        pos_c2 = pattern.find(c2,pos_c1+1)
        distances[(c1,c2)] = pos_c2-pos_c1

examples = [("obbvb",16), ("roygbv",11), ("vbgyor",30), ("vvvvvv",35)]
max_examples = [("rybryb","rrbbyy",32), ("vrvbvg","rvvvbg",33), ("groovyyoyo","...",55), ("roygbvroygbvroygbv","...",103)]
with open("input.txt","r") as f:
    problem_input = f.read().strip()

def maximize_distance(program):
    return "".join(sorted(program, key= lambda col: "roygbvr".find(col,1),reverse=True))    

def get_distance(program):
    last = None
    distance = 0
    for p in program:
        distance += distances[(last,p)]
        last = p
    return distance


def main() -> None:
    for eprog,esol in examples:
        print(f"'{eprog}' distance {get_distance(eprog)} solution {esol}")
    for eprog,emaxprog,esol in max_examples:
        maxprog = maximize_distance(eprog)
        print(f" '{eprog}'-> '{maxprog}' (ex: '{emaxprog}') distance {get_distance(maxprog)} solution {esol}")
    print(get_distance(problem_input))
    print(get_distance(maximize_distance(problem_input)))

if __name__ == "__main__":
    main()
