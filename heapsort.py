import time

def heapify(arr, length):
    for i in range(length):
        l = 2*i+1
        r = 2*i+2
        # Check if left child is larger
        if l<length and arr[l]>arr[i]:
            arr[l], arr[i] = arr[i], arr[l]
            print(f"Left Child check\n{arr}\n")
        # Check if right child is larger
        if r<length and arr[r]>arr[i]:
            arr[r], arr[i] = arr[i], arr[r]
            time.sleep(0.5)
            print(f"Right Child check\n{arr}\n")
        heapify(arr, i)

def extraction(arr):
    time.sleep(0.5)
    print(f"Array = {arr}")
    time.sleep(0.5)
    print("HEAPIFY")
    heapify(arr, len(arr))
    for i in range(len(arr)-1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        time.sleep(0.5)
        print(f"EXTRACTION\n{arr}\n")
        heapify(arr, i)

arr = [5, 2, 4, 7, 3]
extraction(arr)
