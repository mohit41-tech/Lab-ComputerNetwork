import random
import time

def sender(frames):
    print("Stop & Wait protocol simulation")
    i = 0
    while i < len(frames):
        frame = frames[i]
        print("\nSender: Sending frame {}".format(frame))
        time.sleep(2)
        ack = random.choice([True, False])
        if ack:
            print("Receiver: Frame {} received successfully".format(frame))
            print("Sender: Ack {} received. Sending next frame.".format(frame))
            i += 1
        else:
            print("Receiver: Frame {} lost or Ack not received".format(frame))
            print("Sender: Timeout! Resending frame {}".format(frame))

def main():
    frames = [0, 1, 2, 3, 4]
    sender(frames)

main()