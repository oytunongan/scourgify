import sys, csv

if len(sys.argv) < 3:
    print("Too few coomand-line arguments")
    sys.exit(1)
elif len(sys.argv) > 3:
    print("Too many coomand-line arguments")
    sys.exit(1)
elif len(sys.argv) == 3 and sys.argv[1][-4:] == ".csv" and sys.argv[2][-4:] == ".csv":
    items = []
    headers = []
    try:
        with open(sys.argv[1]) as f:
            reader = csv.DictReader(f)
            for row in reader:
                headers = list(row.keys())
                for i in range(len(headers)):
                    if len(row[headers[i]].split(",")) > 1:
                        first = row[headers[i]].split(",")[1].strip()
                        last = row[headers[i]].split(",")[0]
                    else:
                        house = row[headers[i]]
                items.append([first, last, house])
    except FileNotFoundError:
        sys.exit("Could not read " + sys.argv[1])
    with open(sys.argv[2], "w") as file:
        writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
        writer.writeheader()
        for line in items:
            writer.writerow({"first": line[0], "last": line[1], "house": line[2]})
else:
    sys.exit("Not a CSV file")
