def select_meetings(meetings):
    sorted_meetings = sorted(meetings, key=lambda x: (x[1], x[0]))
    accepted = []
    last_end = float("-inf")

    for meeting in sorted_meetings:
        name, start, end = meeting
        if start >= last_end:
            accepted.append(meeting)
            last_end = end

    return accepted


def main():
    sample_meetings = [
        ("M1", 9, 10),
        ("M2", 9, 11),
        ("M3", 10, 12),
        ("M4", 11, 13),
        ("M5", 12, 14),
        ("M6", 13, 15),
    ]

    result = select_meetings(sample_meetings)
    print("Accepted meetings count:", len(result))
    for name, start, end in result:
        print(f"{name}: {start} - {end}")


if __name__ == "__main__":
    main()
