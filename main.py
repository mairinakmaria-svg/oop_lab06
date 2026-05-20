from custom_list import CustomList
from segment_set import SegmentSet
from custom_set import CustomSet


def read_numbers(filename):
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    numbers = []
    for part in text.replace("\n", " ").split():
        numbers.append(int(part))
    return numbers


def read_segments(filename):
    segments = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue

            parts = line.split()
            left = int(parts[0])
            right = int(parts[1])
            segments.append((left, right))
    return segments


def task_641():
    numbers = read_numbers("test_data/numbers_list.txt")
    custom_list = CustomList()

    for number in numbers:
        custom_list.add(number)

    result = []
    for value in custom_list:
        result.append(value)

    return numbers, result


def task_642():
    data = read_segments("test_data/segments.txt")
    segment_set = SegmentSet()

    for left, right in data:
        segment_set.add(left, right)

    result = []
    for segment in segment_set:
        result.append(str(segment))

    return data, result


def task_643():
    numbers = read_numbers("test_data/numbers_set.txt")
    custom_set = CustomSet()

    for number in numbers:
        custom_set.add(number)

    result = []
    for value in custom_set:
        result.append(value)

    return numbers, result


def main():
    list_input, list_result = task_641()
    segments_input, segments_result = task_642()
    set_input, set_result = task_643()

    lines = []
    lines.append("Task 6.4.1")
    lines.append("Input numbers: " + str(list_input))
    lines.append("Iterator result: " + str(list_result))
    lines.append("")

    lines.append("Task 6.4.2")
    lines.append("Input segments: " + str(segments_input))
    lines.append("Iterator result: " + ", ".join(segments_result))
    lines.append("")

    lines.append("Task 6.4.3")
    lines.append("Input numbers: " + str(set_input))
    lines.append("Iterator result: " + str(set_result))

    output = "\n".join(lines)
    print(output)

    with open("output.txt", "w", encoding="utf-8") as file:
        file.write(output)


if __name__ == "__main__":
    main()
