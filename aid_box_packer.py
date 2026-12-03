def pack_aid_box(foods, max_weight):
    ranked = sorted(foods, key=lambda x: x[2] / x[1], reverse=True)
    remaining = max_weight
    total_nutrition = 0.0
    selected = []

    for name, weight, nutrition in ranked:
        if remaining <= 0 or weight <= 0:
            break
        taken = min(weight, remaining)
        ratio = taken / weight
        gained = nutrition * ratio
        selected.append((name, taken, gained))
        total_nutrition += gained
        remaining -= taken

    return selected, total_nutrition


def main():
    foods = [
        ("Rice", 10.0, 3600.0),
        ("Lentils", 6.0, 2100.0),
        ("Oil", 4.0, 3520.0),
        ("Dates", 5.0, 1400.0),
    ]
    box_capacity = 12.0

    plan, total = pack_aid_box(foods, box_capacity)
    print(f"Total nutrition: {total:.2f}")
    for item, kg, value in plan:
        print(f"{item}: {kg:.2f} kg (nutrition: {value:.2f})")


if __name__ == "__main__":
    main()
