total_frames = 5
window_size = 3
lost_frame = 2

received = set()

base = 1

while base <= total_frames:

    end = min(base + window_size - 1, total_frames)

    print("\nCurrent window:", list(range(base, end + 1)))

    for frame in range(base, end + 1):

        if frame in received:
            continue

        print("Sending frame:", frame)

        if frame == lost_frame:
            print("Frame lost!")
        else:
            print("Frame received:", frame)
            received.add(frame)
            print("ACK:", frame)

    for frame in range(base, end + 1):
        if frame not in received:
            print("Retransmitting only frame:", frame)
            received.add(frame)
            print("ACK:", frame)

    base = end + 1

print("\nAll frames received:", sorted(received))