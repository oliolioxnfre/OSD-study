
# Quizzes

## Quiz 1
- Which among the following is/are part of a process address space?
    - Stack, Heap, Code Section
- Who initializes the trap table, and when?
    - Device driver during its initialization
    - User process during creation
    - CPU at boot time
    - OS at boot time
    - Answer: OS at Boot Time
- Which among the following is/are true about a process?
    - Processes run to completion without being interrupted
    - Processes reside on the disk
    - Different processes can share the CPU
    - Two processes examining the same memory address 0xffe84264 see the same values
- OS uses the BLANK instruction to start the execution of the user program
    - Answer: 
- Which among the following is/are true about trap instruction?
    - It raises the privilege level of the system from the user to the kernel mode
    - It is a privileged instruction
    - Traps are generated only when privileged instructions are executed by a process
    - Trap tables are installed by the CPU during boot time
    - Answer:
- What is the mechanism used to prevent a process from performing restricted operations?
    - Answer:
- What abstraction does modern OS typically provide for storage?
    - Answer: file



## QUIZ 2
1
1 / 1 point
Multiple Choice
Which of the following policies gives the best response time?


First In First Out

, Not Selected

Shortest Job First

, Not Selected
Correct answer:

Round robin


Shortest Time to Completion First

, Not Selected
Results for question 2.
2
1 / 1 point
Multiple Choice
When process A is context-switched to schedule process B, what is the new state of Process A and Process B after Process B is scheduled?


Process A is blocked, Process B is running

, Not Selected
Correct answer:

Process A is ready, Process B is running


Process A is blocked, Process B is ready

, Not Selected

Process A is ready, Process B is ready

, Not Selected
Results for question 3.
3
1 / 1 point
Multiple Choice
Which signal is generated when you press Ctrl-C while a process is running in the foreground?


SIGKILL

, Not Selected

SIGTSTP

, Not Selected
Correct answer:

SIGINT


SIGTERM 

, Not Selected
Results for question 4.
4
2 / 2 points
Fill in the Blank
The average turnaround time for the following workload with the Shortest Job First Policy is 
Correct answer:
8.7
 seconds (round the answer to one decimal digit)

Process 	Arrival Time (seconds)	Run time (seconds)
A	0	3
B	0	10
C	5	2
Results for question 5.
5
2 / 2 points
Fill in the Blank
The average turnaround time for the following workload with the Shortest Time to Completion First Policy is 
Correct answer:
10.3
 seconds (round the answer to one decimal digit)

Process	Arrival Time (seconds)	Run time (seconds)
A	0	10
B	2	6
C	4	3

## Quiz 3
1) Assume the operating system (OS) has 200 tickets. OS assigns 120 tickets to User A and 80 tickets to User B. User A runs two processes, P1 and P2, and assigns tickets to them in its own currency. P1 is assigned 200 tickets, and P2 is assigned 400 tickets. What percent of CPU time is available to Process P1?
- 20%
- 50%
- 30%
- 40%
- Answer: 20%

2) Assume time slice = 20. If Processes A, B, and C have 30, 40, and 50 tickets, respectively, and arrival time T=0, at what time does Stride scheduling complete one scheduling cycle?
- T = 240
- T = 1200
- T = 940
- T = 600
- Answer: T = 240

3) Which among the following are True?
- SQMS does not scale well because of limited queue space
- MQMS uses work stealing to handle load imbalance
- MQMS always maintain process's cache affinity
- SQMS always maintain process's cache affinity
- Answer: MQMS uses work stealing to handle load imbalance

4) CFS scheduling uses BLANK and BLANK to strike a balance between fairness and context-switching overhead
- My answer: min_granularity and sched_latency (marked incorrect, then regraded to full credit)
- Answer: sched_latency and min_granularity

5) Assume time slice = 20. If Processes A, B, and C have 30, 40, and 50 tickets, respectively, and the arrival time is T=0. With Stride scheduling, how many times did Process A run within the first scheduling cycle?
- 5
- 20
- 15
- 30
- My answer: 5 (marked incorrect, then regraded to full credit)
- Posted answer: 20
- Note: A actually runs 3 times in the 12-slice cycle that ends at T = 240, so no option is correct. 20 is A's stride (600 / 30); 5 is how many times C runs. See Notebooks/Quizzes_1-6_Practice.ipynb.

## Quiz 4
- Assume we have 3 threads, T1, T2, and T3, with the same arrival time t=0.  The scheduling policy is priority-based. Priority order is T1 > T2 > T3. T1 runs the function func1, T2 runs the function func2, and T3 runs the function func3. 
Note: Assume file read takes 3 ms to complete. func2() and func3() takes 13ms and 18ms to complete. One iteration of a for loop takes 1 ms. On the Disk IO, a thread will enter a blocked state, and the priority scheduler will schedule another thread. When a higher-priority process is in a ready state, it will be scheduled immediately by the scheduler. 
typedef struct __lock_t {
    int flag;
} lock_t;

lock_t *shared;
int counter = 0;

void init(lock_t *lock) {
   //0: lock is available, 1: lock is held
    lock->flag = 0;
}

void lock(lock_t *lock) {
    while (TestAndSet(&lock->flag, 1) == 1)
     ; // spin-wait (do nothing)
}

void unlock(lock_t *lock) {
    lock->flag = 0;
}

func1() {
   FILE *fp = open("/disk1/file.txt", "r");              
   char buffer[256];
   while (fgets(buffer, sizeof(buffer), fp) != NULL)
   {
        printf("%s", buffer);
   }
   fclose(fp);
   lock(shared);
   counter += 1;
   unlock(shared);
   exit();
}

func2() {
   lock(shared);
   for (index = 0; index < 10; index++)
          if (index % 2 == 1)
             counter += 1;
   unlock(shared);
   exit();
}

func3() {
   int index = 0, array[10000];
   for (index = 0; index < 15; index ++)
         array[index] =  1;
   exit();
}
Which among the following is True?
T2 finishes first
None of the threads runs to completion
T1 finishes first
T3 finishes first
Answer: None of the threads runs to completion.

- If performance is not a concern, which among the following limits the number of possible threads within a process?
Virtual address space
All of the above
Number of CPUs
Synchronization primitives provided by the thread library
- Answer: Virtual address space.
## QUIZ 5
In the classical Producer-Consumer problem using a bounded buffer and semaphores, why must the mutex operation (protecting the critical section buffer access) be placed after checking the empty or full semaphore, rather than before?
Checking an empty or full semaphore will release the mutex lock before putting the process to sleep 
It violates mutual exclusion if checked before
Placing a mutex before empty/full can lead to deadlock if a producer blocks while holding the mutex when the buffer is full

Answer: Placing a mutex before empty/full can lead to deadlock if a producer blocks while holding the mutex when the buffer is full.

If the order is wrong, the producer runs:

wait(mutex);   // acquires the lock
wait(empty);   // buffer is full, so it blocks while still holding mutex

The only process that can free a slot is a consumer, and the consumer must first wait(mutex), which the sleeping producer still holds. Each is waiting on the other, so neither can proceed. The same thing happens with a consumer that grabs the mutex and then blocks on full when the buffer is empty.

The correct order checks the counting semaphore first, then takes the lock:

wait(empty);  wait(mutex);  /* add item */  signal(mutex);  signal(full);

A process only acquires the mutex once it knows it can make progress.

The other two options are wrong for these reasons:

“Checking empty/full releases the mutex before sleeping” is false. Plain semaphores don’t do that. You’re thinking of condition variables in a monitor, where wait() atomically releases the lock.
“It violates mutual exclusion” is also false. With the wrong order, the mutex still guarantees only one process is in the buffer at a time. Safety is preserved; the failure is liveness, in the form of deadlock.

Consider the following code snippet. 
sem_t s;
void *child(void *arg) {
    printf("child\n");
    sem_post(&s); // signal here: child is done
    return NULL;
}

int main(int argc, char *argv[]) {
    sem_init(&s, 0, 1); 
    printf("parent: begin\n");
    pthread_t c;
    Pthread_create(&c, NULL, child, NULL);
    sem_wait(&s); // wait here for child
    printf("parent: end\n");
    return 0;
}
Assume that the parent gets context-switched before executing sem_wait, and the child gets scheduled and executes sem_post. What happens when the parent is rescheduled?

Both child and parent will be blocked
The parent returns from sem_wait and complete its execution
The parent is put to sleep in sem_wait and gets blocked forever
None of the above

Answer: The parent returns from sem_wait and completes its execution.

The semaphore starts at 1 (sem_init(&s, 0, 1)). The child runs first and calls sem_post, which raises the value to 2. When the parent is rescheduled, sem_wait decrements it to 1. The value never goes negative, so the parent doesn’t block, and it prints parent: end.

The trap here is that initializing to 1 is a bug for this pattern. With a value of 1, the parent wouldn’t block even if the child hadn’t run yet: sem_wait would decrement 1 → 0 and return right away, so the parent could print parent: end before the child prints anything. For the semaphore to act as a “wait for child” join, it must be initialized to 0. Then the parent blocks until the child posts.

In this specific interleaving (child posts first), the answer is the same with either initial value: the parent proceeds without sleeping.

A thread executes signal(), but no process is waiting on the condition variable. Which of the following is True?
The signaling process is suspended
When a thread executes a wait for the signal in the future it will not be blocked
Signal is stored for future use
Signal is lost and has no effect

Answer: The signal is lost and has no effect.

Condition variables have no memory. A condition variable is just a queue of waiting threads, with no counter attached. If signal() runs and the queue is empty, nothing happens. A thread that calls wait() later will block until some future signal arrives.

This is the key difference from semaphores: sem_post() increments a counter, so the “signal” is remembered and a later sem_wait() passes through. That’s why condition variables are always paired with a state variable checked under the lock:

c
while (!done)
    pthread_cond_wait(&c, &m);

The flag holds the “memory” that the condition variable lacks.

The other options are wrong for these reasons:

The signaling process is suspended. No. Under Mesa semantics, which pthreads uses, the signaler keeps running. Even under Hoare semantics, it only yields when there’s a waiter to hand off to.
A future wait won’t block and the signal is stored for future use. Both describe semaphore behavior, not condition variables.

Consider two processes using a binary semaphore initialized to 1. If both processes execute wait() at the same time, which among the following is True
Both enter critical section
None of the above
One enters critical section, the other is blocked
Both are blocked

Answer: One enters the critical section, and the other is blocked.

wait() is atomic, so even if both processes call it “at the same time,” the operations are serialized. Whichever process’s wait() takes effect first decrements the semaphore from 1 to 0 and enters the critical section. The second one sees 0 (or drives it negative, depending on the implementation), so it blocks until the first calls signal().

This is exactly mutual exclusion, which a binary semaphore initialized to 1 exists to provide.

The other options are wrong for these reasons:

Both enter. This would only happen if wait() weren’t atomic, a race where both read 1 before either decrements. Atomicity rules it out.
Both are blocked. The initial value of 1 guarantees one process gets through.

To implement a lock with a semaphore, the value of X in sem_init(&m, 0, X); is (enter numeric value)

1

A lock should let exactly one thread in at a time. Starting at 1, the first sem_wait drops the value to 0 and enters. Anyone else who calls sem_wait blocks until the holder calls sem_post. This is a binary semaphore used as a mutex.

Compare with the earlier ordering/join pattern, which used 0 because the waiter is supposed to block until someone else posts.

# Quiz 6
1)
How many address translations need to be done for the execution of the following code snippet?
128: movl 0x0(%ebx), %eax;
132: addl $0x03, %eax;
135: movl %eax, 0x0(%ebx)

Question Blank 1 of 1

Counting instruction and data address translations for each access.

5

Every memory access needs a virtual-to-physical translation:

3 instruction fetches, one each at addresses 128, 132, and 135
1 data read: movl 0x0(%ebx), %eax loads from memory
1 data write: movl %eax, 0x0(%ebx) stores to memory

The addl $0x03, %eax only touches a register, so it needs no data translation beyond its own fetch.

3 + 1 + 1 = 5

If the memory address register of a byte-addressable machine is 32 bits, what is the maximum possible size of the memory? 

Question Blank 1 of 1
 (give the answer in MB)

2³² bytes = 4 GB = 4096 MB

Which of the following is True about memory virtualization using Base and Bounds?
It supports dynamic relocation
If a process's address space is 4KB, but it only uses 2KB, then only 2KB of virtual memory is loaded into memory
Address translation is done at runtime
Make sure that all addresses generated by a process is legal

The true statements are:

It supports dynamic relocation. The OS can move a process by copying its memory and updating the base register.
Address translation is done at runtime. The hardware (MMU) adds the base to every virtual address as it is generated.
It makes sure every address the process generates is legal. The bounds register check raises an exception for any out-of-range address.

False: “only 2KB of virtual memory is loaded.” Base and bounds places the entire address space contiguously in physical memory, so all 4KB is allocated even if only 2KB is used. That wasted space is internal fragmentation.

If the logical address of a process is 32 bits long and the machine uses segmentation for address translation, what is the maximum allowed size of a segment if it allows up to 4096 segments? 

Question Blank 1 of 1
 BLANK MB

1 MB

4096 segments = 2¹², so 12 bits select the segment. That leaves 32 − 12 = 20 offset bits, and 2²⁰ bytes = 1 MB.

A process with a 4 KB address space is loaded at a physical address of 13 KB. If it performs a memory access at virtual address 3000, the translated physical address is
Question Blank 1 of 1

16312

Base = 13 KB = 13 × 1024 = 13312. Virtual address 3000 is within the 4096-byte bound, so the physical address is 13312 + 3000 = 16312.

# Quiz 7
o perform address translation with paging for a 32-bit address space with a 4KB page size, we need to extract the virtual page number (VPN) from the logical address. If we use the formula
VPN = (VirtualAddress & VPN_MASK) >> SHIFT
to get the VPN, the value of VPN_MASK is 0x
Question Blank 1 of 2
 and the value of SHIFT is 
Question Blank 2 of 2

VPN_MASK = 0xFFFFF000, SHIFT = 12

A 4 KB page is 2¹² bytes, so the low 12 bits of the address are the page offset. The upper 20 bits are the VPN. The mask keeps those top 20 bits, and shifting right by 12 moves them down into place.

Assume a 16-bit logical address space with a 16-byte page. What are the possible translations for the logical address 0x1504

0x124

0x2304

0x2007

0x10504

0x124, 0x2304, and 0x10504

With a 16-byte page, the offset is the low 4 bits, which is the last hex digit. Paging only changes the page/frame number and leaves the offset alone. The offset of 0x1504 is 0x4, so any valid physical address has to end in 4:

0x124: frame 0x12, offset 4 ✓
0x2304: frame 0x230, offset 4 ✓
0x2007: offset 7 ✗
0x10504: frame 0x1050, offset 4 ✓. This is fine because physical memory can be larger than the 16-bit logical space.

In Intel x86 architecture, the hardware-managed TLB in the MMU handles TLB misses by performing a page table walk. The hardware uses the 
Question Blank 1 of 1
 register to determine the location of the current page table

CR3. It's also called the PDBR, the Page Directory Base Register. It holds the physical address of the top-level page table for the current process, and the OS reloads it on every context switch.

Lectures
Folder

Double check the answers in Lecture 14, 15, 16 You can use pdfgrep if u want. I just installed it

I'll search those lectures for the relevant material.

I checked all three answers against Lectures 14–16, and all three still stand.

VPN_MASK = 0xFFFFF000, SHIFT = 12. Lectures 14 and 15 both have a table showing that a 4 KB page uses a 12-bit offset, which leaves 20 bits for the VPN in a 32-bit address. Lecture 15 works it out as "Bits for vpn = 32 – lg(4KB) = 32 – 12 = 20". The slides don't write out the mask and shift formula. They follow directly from that split: the mask keeps the top 20 bits, and the shift drops the 12 offset bits.
0x124, 0x2304, 0x10504. Lecture 15 says the offset passes through translation unchanged ("VPN offset → PPN offset"). It also says the virtual and physical address formats don't need the same number of bits, which is why the 17-bit 0x10504 is still a valid answer.
CR3. Lecture 15 says it outright: "Hardware finds page table base with register (e.g., CR3 on x86)", and the OS swaps that register on a context switch. Lecture 16 adds that x86 uses multi-level page tables "hardware can walk", because on a hardware-handled TLB miss the hardware needs a known structure to walk.

pdfgrep wasn't available in the shell I can run on your computer, so I searched the PDFs with pdftotext instead.

Assume a  32-bit address space with 4KB pages. If we divide the virtual address into the virtual page number and the offset, the number of virtual pages available is 
Question Blank 1 of 1

2²⁰ = 1,048,576 (about 1 million)

A 4 KB page needs a 12-bit offset, which leaves 32 − 12 = 20 bits for the VPN, so there are 2²⁰ virtual pages. Lecture 15 writes this count as "1 MB" (meaning about 1M entries). If the blank wants a plain number, enter 1048576.

Assume a  32-bit address space with 4KB pages. If we divide the virtual address into the virtual page number and the offset, the number of bits in the Offset is

20 right?

No, the offset is 12 bits. 20 is the number of VPN bits.

The offset has to address every byte inside a 4 KB page, and 4 KB = 2¹² bytes, so it needs 12 bits. That leaves 32 − 12 = 20 bits for the VPN.


# Quiz 8
Assume a 16-bit address space with 128-byte pages and a 4-byte page table entry. In a 2-level paging system, the number of bits in the Page Directory Index of the virtual address is
Question Blank 1 of 1
 (answer in decimal number system)

4

Page offset: 128-byte pages = 2⁷, so the offset is 7 bits.
VPN: 16 − 7 = 9 bits.
Entries per page-table page: 128 / 4 = 32 = 2⁵, so the page table index is 5 bits.
Page directory index: 9 − 5 = 4 bits.

Assume a 16-bit address space with 128-byte pages and a 4-byte page table entry. In a 2-level paging system, the number of bits in the page table index of the virtual address is 
Question Blank 1 of 1
 (answer in decimal number system)

5

Each page-table page is 128 bytes and each entry is 4 bytes, so one page holds 128 / 4 = 32 = 2⁵ entries. That means the page table index needs 5 bits.

The full 16-bit address breaks down as 4 bits for the directory index, 5 bits for the page table index and 7 bits for the offset.

Assume a 16-bit address space with 256-byte pages. The number of bits in the offset part of the virtual address is 
Question Blank 1 of 1
 (answer in decimal number system)

8

256-byte pages = 2⁸ bytes, so the offset needs 8 bits to address every byte in a page.

In a system with 1 MB of physical memory and a 1 KB page size, if translations are maintained in an inverted page table, the number of entries in the page table is 
Question Blank 1 of 1
 (answer in decimal number system)

1024

An inverted page table has one entry per physical frame. With 1 MB of memory and 1 KB pages, that's 2²⁰ / 2¹⁰ = 2¹⁰ = 1024 entries.

Assume a 16-bit address space with 256-byte pages and a 4-byte page table entry. In a 2-level paging system, the number of pages needed in the second level to maintain the translations is 
Question Blank 1 of 1
 (answer in decimal number system)

4

Offset: 256-byte pages = 2⁸, so the offset is 8 bits, which leaves 16 − 8 = 8 bits of VPN. That means there are 2⁸ = 256 virtual pages to map.
Entries per page-table page: 256 / 4 = 64.
Second-level pages needed: 256 / 64 = 4.

# Quiz 9

# Quiz 10
1
In a file system with a 4 KB block size and 4-byte pointers, if all disk pointers in the inode are double indirect pointers, the size of the pointer array to support a 16 GB file is

2
Which of the following allocation strategies causes external fragmentation?
Indexed allocation
Extent based allocation
File allocation table
Contiguous allocation

3
When FSCK discovers an inode containing a block pointer that references a block number outside the valid range of the partition, which of the following actions are taken? 
It wraps the out-of-range pointer around to block number 0
It reallocates the invalid block number by formatting the partition table
It clears the invalid block pointer from the inode and adjusts the file's recorded size or block count accordingly

4
Assume the file system has no recovery logic incorporated. Suppose that, as part of a disk write, 3 blocks are updated: the inode block, the bitmap block, and the data block in the mentioned order. If the system crashes just before updating the data block, which of the following are true about the disk state when it boots up?
Data block may be rewritten by some other writes
Data block may leak sensitive data
Data block hold garbage data

5
Assume the file system has no recovery logic incorporated. Suppose that, as part of a file write, 3 blocks are updated: the bitmap block, the data block, and the inode block, in the mentioned order. If the system crashes just before updating the inode block, which of the following are true about the disk state when it boots up?
The file system is in an inconsistent state and the file will not be able accessible to the user
Data block may be rewritten by some other writes
The inode will be updated when the system boots up so system will eventually be in a consistent state

1. Answer: 4 pointers, so a 16-byte array

One 4 KB block holds 4 KB ÷ 4 B = 1024 pointers.
One double indirect pointer covers 1024 × 1024 × 4 KB = 4 GB.
A 16 GB file needs 16 ÷ 4 = 4 double indirect pointers. At 4 bytes each, the array is 16 bytes.

2. Answer: Contiguous allocation
Each file has to sit in one continuous run of blocks. Over time, the free space breaks into gaps too small to use. If the question lets you pick more than one, also pick extent-based allocation. Extents are contiguous runs too, so they have the same problem in a milder form. Indexed allocation and FAT don't cause external fragmentation.

3. Answer: It clears the invalid block pointer from the inode and adjusts the file's recorded size or block count
FSCK can't recover a block that doesn't exist, so it removes the bad pointer and fixes the inode's size or block count to match. The other two options are made up.

4. Answers: "Data block may leak sensitive data" and "Data block hold garbage data"
The inode and bitmap were written, so the inode points to the block and the bitmap marks it as allocated. The metadata is consistent. But the new data never got written, so the block still holds whatever was there before. That could be old contents from a deleted file, which could be someone else's sensitive data.

"May be rewritten by some other writes" is false. The bitmap marks the block as allocated, so nothing else will be given that block.

5. Answer: "The file system is in an inconsistent state and the file will not be accessible to the user"
The bitmap says the block is allocated, but no inode points to it. That's an inconsistency, and the block is lost (a space leak). The user can't reach the new data.

"May be rewritten by other writes" is false, for the same reason as in Q4: the bitmap marks the block as in use.
"The inode will be updated at boot" is false. The question says there's no recovery logic, so nothing will fix it.