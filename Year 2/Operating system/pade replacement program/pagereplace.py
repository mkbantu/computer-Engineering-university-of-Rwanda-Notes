# GROUP 9 - PAGE REPLACEMENT SIMULATOR
# Algorithms: FIFO, LRU and Optimal

PREDEFINED_PAGES = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]


def get_pages():
    print("\nChoose the page reference string:")
    print("1. Use predefined pages")
    print("2. Enter my own pages")

    choice = input("Your choice (1 or 2): ").strip()

    if choice == "1":
        pages = PREDEFINED_PAGES.copy()
        print("Using predefined pages:", pages)
        return pages

    if choice == "2":
        while True:
            raw = input("Enter page numbers separated by spaces (e.g. 7 0 1 2 0 3): ")
            try:
                pages = [int(value) for value in raw.split()]
                if pages:
                    return pages
                print("Please enter at least one page number.")
            except ValueError:
                print("Invalid input. Enter whole numbers separated by spaces.")

    print("Invalid choice. Please choose 1 or 2.")
    return get_pages()


def get_frame_count():
    while True:
        try:
            count = int(input("\nEnter number of memory frames: "))
            if count > 0:
                return count
            print("Frame count must be greater than zero.")
        except ValueError:
            print("Please enter a whole number.")


def simulate_fifo(pages, frame_count):
    memory = []
    next_to_replace = 0
    states, statuses = [], []

    for page in pages:
        if page in memory:
            status = "HIT"
        else:
            status = "FAULT"
            if len(memory) < frame_count:
                memory.append(page)
            else:
                memory[next_to_replace] = page
                next_to_replace = (next_to_replace + 1) % frame_count

        states.append(memory.copy())
        statuses.append(status)

    return states, statuses


def simulate_lru(pages, frame_count):
    memory = []
    last_used = {}
    states, statuses = [], []

    for time, page in enumerate(pages):
        if page in memory:
            status = "HIT"
        else:
            status = "FAULT"
            if len(memory) < frame_count:
                memory.append(page)
            else:
                least_recently_used = min(memory, key=lambda p: last_used[p])
                memory.remove(least_recently_used)
                memory.append(page)

        last_used[page] = time
        states.append(memory.copy())
        statuses.append(status)

    return states, statuses


def simulate_optimal(pages, frame_count):
    memory = []
    states, statuses = [], []

    for index, page in enumerate(pages):
        if page in memory:
            status = "HIT"
        else:
            status = "FAULT"
            if len(memory) < frame_count:
                memory.append(page)
            else:
                future_pages = pages[index + 1:]
                next_uses = []

                for stored_page in memory:
                    if stored_page in future_pages:
                        next_uses.append(future_pages.index(stored_page))
                    else:
                        next_uses.append(float("inf"))

                page_to_remove = memory[next_uses.index(max(next_uses))]
                memory.remove(page_to_remove)
                memory.append(page)

        states.append(memory.copy())
        statuses.append(status)

    return states, statuses


def print_vertical_table(pages, states, statuses, frame_count):
    # Each page request is displayed in its own row.
    headers = ["Step", "Page"] + [f"Frame {i + 1}" for i in range(frame_count)] + ["Result"]
    rows = []

    for i, (page, state, status) in enumerate(zip(pages, states, statuses), start=1):
        row = [str(i), str(page)]
        for frame_index in range(frame_count):
            row.append(str(state[frame_index]) if frame_index < len(state) else "-")
        row.append(status)
        rows.append(row)

    widths = [len(header) for header in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    def format_row(row):
        return " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(row))

    separator = "-+-".join("-" * width for width in widths)
    total_width = len(separator)

    print("\n" + "=" * total_width)
    print("PAGE REPLACEMENT TRACE".center(total_width))
    print("=" * total_width)
    print(format_row(headers))
    print(separator)
    for row in rows:
        print(format_row(row))
    print("=" * total_width)

    faults = statuses.count("FAULT")
    hits = statuses.count("HIT")

    print(f"\nTotal page requests : {len(pages)}")
    print(f"Total page hits     : {hits}")
    print(f"Total page faults   : {faults}")

    if pages:
        print(f"Page fault rate     : {faults / len(pages) * 100:.2f}%")
        print(f"Page hit rate       : {hits / len(pages) * 100:.2f}%")


def main():
    print("=" * 48)
    print("       PAGE REPLACEMENT SIMULATOR")
    print("=" * 48)

    print("\nChoose a page replacement algorithm:")
    print("1. FIFO (First In, First Out)")
    print("2. LRU (Least Recently Used)")
    print("3. Optimal")

    algorithm_choice = input("Your choice (1, 2 or 3): ").strip()

    algorithms = {
        "1": ("FIFO", simulate_fifo),
        "2": ("LRU", simulate_lru),
        "3": ("Optimal", simulate_optimal)
    }

    if algorithm_choice not in algorithms:
        print("Invalid algorithm choice. Please run the program again.")
        return

    algorithm_name, algorithm_function = algorithms[algorithm_choice]

    pages = get_pages()
    frame_count = get_frame_count()

    print(f"\nSelected algorithm: {algorithm_name}")
    print(f"Reference string: {pages}")
    print(f"Number of frames: {frame_count}")

    states, statuses = algorithm_function(pages, frame_count)
    print_vertical_table(pages, states, statuses, frame_count)


if __name__ == "__main__":
    main()