total_frames = 8
window_size = 3

base = 0

while base < total_frames:

    end = min(base + window_size, total_frames)

    print("Current window:", list(range(base + 1, end + 1)))

    for frame in range(base, end):
        print("Sending frame:", frame + 1)

    ack = int(input("Enter last acknowledged frame: "))

    if base < ack <= end:
        base = ack
        print("Window moved forward\n")
    else:
        print("Invalid ACK. Window unchanged\n")

print("All frames transmitted")