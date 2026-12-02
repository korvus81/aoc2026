# this is just to initialize the map
pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
distances = {(None,c1):pattern.find(c1,1) for c1 in "roygbv"}
for c1 in "roygbv":
    for c2 in "roygbv":
        pos_c1 = pattern.find(c1)
        pos_c2 = pattern.find(c2,pos_c1+1)
        distances[(c1,c2)] = pos_c2-pos_c1

examples = [("obbvb",16), ("roygbv",11), ("vbgyor",30), ("vvvvvv",35)]
with open("input.txt","r") as f:
    input = f.read().strip()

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
    print(get_distance(input))    

if __name__ == "__main__":
    main()
