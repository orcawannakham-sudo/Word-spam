import time
run_counter = 0
w = input("enter word: ")
word = int(input("how many word: "))
while run_counter < word:
    run_counter += 1
    print(w)
    time.sleep(0.005)#avoid lag
