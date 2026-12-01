import time 
import matplotlib.pyplot as plt
 
def measure_time(func, arg, repeats=5, calls=1): 
    """Time of one call to func(arg), in milliseconds.""" 
    func(arg)                     # warm-up call, result thrown away 
    best = None 
    for _ in range(repeats): 
        start = time.perf_counter() 
        for _ in range(calls): 
            func(arg) 
        taken = (time.perf_counter() - start) * 1000 / calls 
        if best is None or taken < best: 
            best = taken 
    return best 
 
def time_once(func, arg): 
    """A single timing of func(arg), in milliseconds.""" 
    start = time.perf_counter() 
    func(arg) 
    return (time.perf_counter() - start) * 1000


def sum_loop(n):
    total = 0
    for i in range(1,n+1):
        total += i
    return total

f_1 = []
f_2 = []
for i in range(30):
    f_1.append(time_once(sum_loop,100000))
    f_2.append(time_once(sum_loop,200000))

print(f_1,f_2)

plt.boxplot([f_1,f_2])
plt.ylabel('time (ms)')
plt.xticks([1,2],['n = 100000','n = 200000'])
plt.savefig("abc.png")
plt.show()


