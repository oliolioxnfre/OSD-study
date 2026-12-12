# CS 416 Quizzes

Every quiz question with its answer and a short explanation. For full explanations and extra practice quizzes, see [`notebooks/Midterm_Practice.ipynb`](../notebooks/practice/Midterm_Practice.ipynb) (Quizzes 1–6) and [`notebooks/Final_Exam_Practice.ipynb`](../notebooks/practice/Final_Exam_Practice.ipynb) (Quizzes 7–11, plus the [Spring 24 sample final](../notebooks/practice/Final_Exam_Practice.ipynb#sample-final) worked in full).

| Quiz | Topic | Lectures |
|---|---|---|
| [1](#quiz-1) | Processes, address spaces, traps, limited direct execution | 1–3 |
| [2](#quiz-2) | Scheduling policies and metrics, process states, signals | 4–6 |
| [3](#quiz-3) | Lottery, stride, CFS, multicore scheduling | 7–8 |
| [4](#quiz-4) | Threads, spinlocks, priority scheduling | 9–10 |
| [5](#quiz-5) | Semaphores, condition variables, bounded buffer | 11 |
| [6](#quiz-6) | Address translation, base and bounds, segmentation | 12–14 |
| [7](#quiz-7) | Paging: address format, VPN mask and shift, CR3 | 14–15 |
| [8](#quiz-8) | Multi-level and inverted page tables | 16 |
| [9](#quiz-9) | Directories, `stat`, open, hard and soft links, file offsets after `fork` | 19–20 |
| [10](#quiz-10) | File size, allocation, fsck, crash consistency | 19–21 |
| [11](#quiz-11) | Journaling write order, checkpointing, barriers, revoke records; LFS | 22–23 |

---

## Quiz 1

> The posted copy only had answers for 1.2 and 1.7. The other answers are worked out from Lectures 1–3, not taken from an official key.

**1.1** Which of the following are part of a process address space?
- Stack · Heap · Code section

**Answer:** All three. An address space is code, data, heap and stack.

**1.2** Who initializes the trap table, and when?
- Device driver during its initialization
- User process during creation
- CPU at boot time
- OS at boot time

**Answer:** OS at boot time. The kernel runs in kernel mode at boot and tells the hardware where its trap handlers are, with a privileged instruction.

**1.3** Which of the following are true about a process?
- Processes run to completion without being interrupted
- Processes reside on the disk
- Different processes can share the CPU
- Two processes examining the same memory address 0xffe84264 see the same values

**Answer:** Only "different processes can share the CPU" (by time sharing). Processes are preempted by timer interrupts; a *program* lives on disk, a process lives in memory; and each process has its own virtual address space, so the same address can hold different values.

**1.4** The OS uses the ____ instruction to start executing the user program.

**Answer:** return-from-trap. It switches to user mode and jumps to the program's entry point.

**1.5** Which of the following are true about the trap instruction?
- It raises the privilege level from user to kernel mode
- It is a privileged instruction
- Traps are generated only when privileged instructions are executed
- Trap tables are installed by the CPU at boot time

**Answer:** Only "it raises the privilege level". User programs must be able to execute trap (that's how they make system calls), so it isn't privileged. Traps also come from system calls and errors such as divide by zero. The OS, not the CPU, installs the trap table.

**1.6** What mechanism prevents a process from performing restricted operations?

**Answer:** User mode vs. kernel mode (as part of limited direct execution). In user mode, privileged instructions trap to the OS.

**1.7** What abstraction does a modern OS typically provide for storage?

**Answer:** Files (and directories).

---

## Quiz 2

**2.1** Which policy gives the best response time?
- FIFO · SJF · **Round robin** · STCF

**Answer:** Round robin. Every job gets the CPU within one time slice of arriving.

**2.2** Process A is context-switched out so that process B can be scheduled. What are their states afterwards?

**Answer:** A is **ready**, B is **running**. A was preempted, not waiting on I/O, so it isn't blocked.

**2.3** Which signal does Ctrl-C send to a foreground process?
- SIGKILL · SIGTSTP · **SIGINT** · SIGTERM

**Answer:** SIGINT. (Ctrl-Z sends SIGTSTP.)

**2.4** Average turnaround time with **SJF** (one decimal place):

| Process | Arrival | Run time |
|---|---|---|
| A | 0 | 3 |
| B | 0 | 10 |
| C | 5 | 2 |

**Answer:** **8.7 s.** SJF is non-preemptive: A runs 0–3, B runs 3–13 (C arrives at 5 but can't preempt), C runs 13–15. Turnarounds are 3, 13 and 10, so the average is 26 / 3 = 8.7.

**2.5** Average turnaround time with **STCF** (one decimal place):

| Process | Arrival | Run time |
|---|---|---|
| A | 0 | 10 |
| B | 2 | 6 |
| C | 4 | 3 |

**Answer:** **10.3 s.** A runs 0–2, B preempts and runs 2–4, C (3 left, less than B's 4) runs 4–7, B runs 7–11, A runs 11–19. Turnarounds are A 19, B 9, C 3, so the average is 31 / 3 = 10.3.

---

## Quiz 3

**3.1** The OS has 200 tickets: 120 to user A, 80 to user B. User A gives its processes P1 = 200 and P2 = 400 tickets in its own currency. What share of the CPU does P1 get?
- **20%** · 50% · 30% · 40%

**Answer:** 20%. A has 120 / 200 = 60% of the CPU, and P1 has 200 / 600 = 1/3 of A's share. 60% × 1/3 = 20%.

**3.2** Time slice = 20. A, B and C have 30, 40 and 50 tickets and all arrive at T = 0. When does stride scheduling complete one scheduling cycle?
- **T = 240** · T = 1200 · T = 940 · T = 600

**Answer:** T = 240. With a big number of 600, the strides are 20, 15 and 12. All passes are equal again at 60, after A runs 3 times, B 4 and C 5. That's 12 slices × 20 = 240.

**3.3** Which of the following is true?
- SQMS doesn't scale because of limited queue space
- **MQMS uses work stealing to handle load imbalance**
- MQMS always maintains cache affinity
- SQMS always maintains cache affinity

**Answer:** Work stealing. SQMS scales poorly because of lock contention on its single queue, not queue space. Neither design *always* keeps affinity: MQMS moves jobs when it steals or migrates them.

**3.4** CFS uses ____ and ____ to balance fairness and context-switch overhead.

**Answer:** `sched_latency` and `min_granularity` (in either order). The time slice is sched_latency / n, but never below min_granularity. (This was first marked wrong, then regraded to full credit.)

**3.5** Same setup as 3.2. How many times does process A run in the first scheduling cycle?
- 5 · 20 · 15 · 30

**Answer:** **None of the options is correct: A runs 3 times.** The posted key says 20, which is A's *stride* (600 / 30). 5 is how many times C runs. The question was regraded to full credit.

---

## Quiz 4

**4.1** Threads T1, T2 and T3 arrive at t = 0 under **priority** scheduling, with T1 > T2 > T3. A file read takes 3 ms and blocks the thread; one loop iteration takes 1 ms; a ready higher-priority thread preempts immediately.

```c
void lock(lock_t *l)   { while (TestAndSet(&l->flag, 1) == 1) ; }   // spin
void unlock(lock_t *l) { l->flag = 0; }

func1() {                       // T1
    fp = open("/disk1/file.txt", "r");
    while (fgets(buf, 256, fp)) printf("%s", buf);   // blocking disk I/O
    fclose(fp);
    lock(shared); counter += 1; unlock(shared);
    exit();
}
func2() {                       // T2
    lock(shared);
    for (i = 0; i < 10; i++) if (i % 2 == 1) counter += 1;
    unlock(shared);
    exit();
}
func3() {                       // T3
    for (i = 0; i < 15; i++) array[i] = 1;
    exit();
}
```

Which is true?
- T2 finishes first · **None of the threads runs to completion** · T1 finishes first · T3 finishes first

**Answer:** None finishes. T1 blocks on disk I/O, so T2 runs and takes the lock. When T1's I/O completes, T1 preempts T2 and **spins** on the lock forever. T2 holds the lock but never runs again, because T1 always has higher priority. T3 has the lowest priority and never runs. This is priority inversion with a spinlock.

> The setup says func2 takes 13 ms, but its loop is 10 iterations × 1 ms. The mismatch doesn't change the answer.

**4.2** If performance isn't a concern, what limits the number of threads in a process?
- **Virtual address space** · All of the above · Number of CPUs · Synchronization primitives

**Answer:** Virtual address space. Every thread needs its own stack inside the process's address space. The number of CPUs only limits how many threads run *at once*.

---

## Quiz 5

**5.1** In the bounded-buffer producer/consumer with semaphores, why must the `mutex` wait come **after** the wait on `empty`/`full`?
- Checking empty/full releases the mutex before sleeping
- It violates mutual exclusion if checked before
- **Taking the mutex first can deadlock if a producer blocks while holding it**

**Answer:** Deadlock. With the wrong order, a producer does `wait(mutex)` and then `wait(empty)` on a full buffer, and sleeps **holding the mutex**. Only a consumer can free a slot, but the consumer needs the mutex first. The correct order is:

```c
wait(empty); wait(mutex); /* add item */ signal(mutex); signal(full);
```

The first option describes condition variables, not semaphores. The second is false because mutual exclusion still holds; what fails is liveness.

**5.2** The parent is context-switched out before `sem_wait`, and the child runs `sem_post` first. What happens when the parent runs again?

```c
sem_t s;
void *child(void *arg) { printf("child\n"); sem_post(&s); return NULL; }

int main() {
    sem_init(&s, 0, 1);              // note: 1
    printf("parent: begin\n");
    pthread_create(&c, NULL, child, NULL);
    sem_wait(&s);                    // wait for child
    printf("parent: end\n");
}
```

- Both are blocked · **The parent returns from sem_wait and completes** · The parent blocks forever · None of the above

**Answer:** The parent completes. The value goes 1 → 2 (child's post) → 1 (parent's wait); it never goes negative, so the parent doesn't block.

> **Bug in the code:** for a "wait for the child" pattern, the semaphore must start at **0**. Starting at 1, the parent would pass `sem_wait` even if the child hadn't run yet. In this particular interleaving, the answer is the same either way.

**5.3** A thread calls `signal()` on a condition variable with no waiters. Which is true?
- The signaling process is suspended
- A later wait won't block
- The signal is stored for future use
- **The signal is lost and has no effect**

**Answer:** It's lost. A condition variable is just a queue of waiters with no counter, so a later `wait()` still blocks. That's why CVs are always used with a state variable (`while (!done) wait(&c, &m);`). The second and third options describe **semaphores**, which do remember posts.

**5.4** Two processes call `wait()` at the same time on a binary semaphore initialized to 1. Which is true?
- Both enter the critical section · None of the above · **One enters, the other blocks** · Both block

**Answer:** One enters and the other blocks. `wait()` is atomic, so the calls are serialized: the first takes the value from 1 to 0 and enters; the second blocks until `signal()`.

**5.5** To implement a lock with a semaphore, `sem_init(&m, 0, X)`: X = ?

**Answer:** **1.** One thread gets in, and the rest block until it posts. (Compare 5.2: ordering/join uses **0**.)

---

## Quiz 6

**6.1** How many address translations does this code need?

```
128: movl 0x0(%ebx), %eax
132: addl $0x03, %eax
135: movl %eax, 0x0(%ebx)
```

**Answer:** **5:** 3 instruction fetches, 1 load and 1 store. The `addl` only touches registers, so it costs just its fetch.

**6.2** A byte-addressable machine has a 32-bit memory address register. What's the maximum memory size, in MB?

**Answer:** **4096 MB** (2³² B = 4 GB).

**6.3** Which are true about base and bounds?
- It supports dynamic relocation
- If a process's 4 KB address space only uses 2 KB, only 2 KB is loaded
- Address translation is done at runtime
- It makes sure all addresses a process generates are legal

**Answer:** The 1st, 3rd and 4th. The OS can relocate a process by changing the base; the MMU adds the base on every access; and the bounds check rejects illegal addresses. The 2nd is false: the whole 4 KB is placed in memory contiguously, used or not (internal fragmentation).

**6.4** 32-bit logical addresses with segmentation and up to 4096 segments. What's the maximum segment size, in MB?

**Answer:** **1 MB.** 4096 = 2¹² gives 12 segment bits, leaving 32 − 12 = 20 offset bits, and 2²⁰ B = 1 MB.

**6.5** A process with a 4 KB address space is loaded at physical address 13 KB. Which physical address does virtual address 3000 translate to?

**Answer:** **16312.** 3000 < 4096, so the access is legal: 13 × 1024 + 3000 = 13312 + 3000 = 16312.

---

## Quiz 7

**7.1** 32-bit address space, 4 KB pages, `VPN = (VirtualAddress & VPN_MASK) >> SHIFT`. VPN_MASK = 0x____, SHIFT = ____.

**Answer:** **VPN_MASK = 0xFFFFF000, SHIFT = 12.** 4 KB = 2¹², so the low 12 bits are the offset and the top 20 bits are the VPN. The mask keeps the top 20 bits; the shift moves them down.

**7.2** 16-bit logical address space, 16-byte pages. Which are possible translations of logical address **0x1504**?
- 0x124 · 0x2304 · 0x2007 · 0x10504

**Answer:** **0x124, 0x2304 and 0x10504.** 16-byte pages mean the offset is the last hex digit, **4**, and translation never changes the offset. 0x2007 ends in 7. 0x10504 is fine because physical addresses can be wider than virtual ones.

**7.3** On x86, the hardware-managed TLB walks the page table on a miss. Which register tells it where the current page table is?

**Answer:** **CR3** (the page directory base register). It holds the physical address of the current process's top-level page table, and the OS reloads it on every context switch.

**7.4** 32-bit address space, 4 KB pages. How many virtual pages are there?

**Answer:** **2²⁰ = 1,048,576.** 12 offset bits leave 20 VPN bits. Lecture 15 writes this as "1 MB", meaning about 1M entries.

**7.5** Same setup. How many bits are in the offset?

**Answer:** **12**, not 20 (20 is the VPN). The offset depends only on the page size: 4 KB = 2¹².

---

## Quiz 8

**8.1** 16-bit address space, 128-byte pages, 4-byte PTEs, 2-level paging. How many bits are in the **page directory index**?

**Answer:** **4.** Offset = 7 bits (2⁷ = 128), so VPN = 9 bits. A page holds 128 / 4 = 32 = 2⁵ PTEs, so the page table index is 5 bits. That leaves 9 − 5 = 4 bits for the directory. The split is **4 | 5 | 7**.

**8.2** Same system. How many bits are in the **page table index**?

**Answer:** **5.** Each page-table page holds 32 entries, because each piece of the page table must fit in one page.

**8.3** 16-bit address space, 256-byte pages. How many offset bits?

**Answer:** **8** (2⁸ = 256).

**8.4** 1 MB of physical memory, 1 KB pages, and an **inverted** page table. How many entries does it have?

**Answer:** **1024.** An inverted page table has one entry per physical frame: 2²⁰ / 2¹⁰ = 2¹⁰.

**8.5** 16-bit address space, 256-byte pages, 4-byte PTEs, 2-level paging. How many **second-level** pages are needed?

**Answer:** **4.** Offset = 8 bits, so VPN = 8 bits and there are 256 virtual pages. A page holds 256 / 4 = 64 PTEs, so 256 / 64 = 4 pages (when the whole address space is mapped).

---

## Quiz 9

**9.1** The data block of a directory inode contains ____.

**Answer:** **A list of directory entries**, each pairing a name with an inode number, e.g. `(file.txt, 1234)`, including `.` and `..` (usually also the record length and name length). The files' data and metadata live in their own inodes and blocks.

**9.2** To see the metadata for any file, the system call used is ____.

**Answer:** **`stat()`** (`fstat()` for an open file descriptor, `lstat()` for a symlink itself). It returns the inode's fields: inode number, size, link count, owner, permissions and times.

**9.3** True or false: opening a file to read doesn't result in a write operation to disk.

**Answer:** **False.** `open()` by itself only reads (the inodes and data blocks along the path), but reading the file updates the inode's last-accessed time (atime), and that inode has to be written back to disk.

**9.4** You have a file named `file.txt`. After `ln -s file.txt file1.txt` (soft link), the number of inodes for the two files is ____.

**Answer:** **2.** A soft link is a separate file with its own inode, whose contents are the target's path.

**9.5** Same, but with `ln file.txt file1.txt` (hard link). The number of inodes is ____.

**Answer:** **1.** A hard link is just another directory entry for the same inode; the inode's link count goes from 1 to 2.

**9.6** What does this print?

```c
int fd = open("file.txt", O_RDONLY);
assert(fd >= 0);
int rc = fork();
if (rc == 0) {
    rc = lseek(fd, 15, SEEK_SET);
} else if (rc > 0) {
    (void) wait(NULL);
    printf("parent: offset %d\n", (int) lseek(fd, 0, SEEK_CUR));
}
```

**Answer:** **`parent: offset 15`.** After `fork`, parent and child descriptors point to the same open file table entry, which holds the offset. The child sets it to 15; the parent waits, then reads the current offset. Only the parent prints.

---

## Quiz 10

**10.1** 4 KB blocks and 4-byte pointers. If **all** the inode's pointers are **double indirect**, how big must the pointer array be to support a 16 GB file?

**Answer:** **16 bytes (4 pointers).** A block holds 4 KB / 4 B = 1024 pointers, so one double indirect pointer reaches 1024 × 1024 × 4 KB = 4 GB. 16 GB / 4 GB = 4 pointers × 4 B = 16 B.

**10.2** Which allocation strategy causes **external fragmentation**?
- Indexed · Extent-based · File allocation table · **Contiguous**

**Answer:** **Contiguous.** Each file needs one unbroken run of blocks, so free space splits into holes too small to use. If you can pick more than one, extent-based also has the problem, in a milder form. Indexed and FAT can use any free block.

**10.3** fsck finds an inode with a block pointer **outside the valid range** of the partition. What does it do?
- Wraps the pointer around to block 0
- Reallocates the block by formatting the partition table
- **Clears the invalid pointer and adjusts the file's size or block count**

**Answer:** It clears the pointer. The block doesn't exist, so there's nothing to recover; fsck removes the pointer and makes the inode consistent. The other two options aren't real fsck actions.

**10.4** No recovery logic. A write updates the **inode, then the bitmap, then the data block**. The system crashes just before the data block is written. Which are true?
- The data block may be rewritten by other writes
- **The data block may leak sensitive data**
- **The data block holds garbage**

**Answer:** Leak and garbage. The inode points to the block and the bitmap marks it used, so the metadata is consistent, but the block still holds its old contents (possibly a deleted file's data). It can't be rewritten by other writes, because the bitmap says it's allocated.

**10.5** No recovery logic. A write updates the **bitmap, then the data block, then the inode**. The system crashes just before the inode is written. Which are true?
- **The FS is inconsistent and the new data isn't accessible to the user**
- The data block may be rewritten by other writes
- The inode will be updated at boot, so the FS will eventually be consistent

**Answer:** Only the first. The bitmap says the block is used, but no inode points to it: an inconsistency, and a leaked block. It can't be rewritten, because the bitmap marks it allocated. And with no recovery logic, nothing fixes the inode.

---

## Quiz 11

> Answers checked against the Lecture 22 and 23 slides and OSTEP chapters 42–43 (the revoke record is from OSTEP §42.3, not the slides).

**11.1** If Write(X) is the completion time of writing X, which write orders guarantee correct recovery in **metadata journaling**?
- Write(TxB) < Write(Journal_metadata) < Write(TxE) < Write(Data)
- **Write(Data) < Write(TxB) < Write(Journal_metadata) < Write(TxE)**
- **Write(TxB) < Write(Data) < Write(Journal_metadata) < Write(TxE)**
- **Write(TxB) < Write(Journal_metadata) < Write(Data) < Write(TxE)**

**Answer:** The last three. In ordered metadata journaling the data block (written in place, not journaled) must finish **before the commit block TxE**, as must TxB and the journal metadata; the data may finish before, between or after them. The first order is unordered (writeback) mode: a crash after TxE but before the data write leaves the replayed inode pointing to garbage. The slides draw the data write first; OSTEP says it can overlap TxB and the metadata.

**11.2** Writing the pending metadata and data updates from the journal to their final locations in the file system is called ____.

**Answer:** **Checkpointing.** ("The writing of the actual data (in place) is called checkpoint.") Not to be confused with the journal write, the commit (TxE), freeing, or crash recovery (replay).

**11.3** In LFS, which structures change their physical location on disk whenever a file is modified?
- **Data blocks** · **inode** · **inode map** · Checkpoint region

**Answer:** Data blocks, inode and inode map. LFS never overwrites in place: the new data, the updated inode (new pointers) and the updated imap piece (the inode's new address) all go to the end of the log. The checkpoint region stays at a fixed location (two copies, one at each end of the disk) and is only updated in place, periodically (about every 30 s), to point to the latest imap pieces.

**11.4** To enforce the ordering of writes to the disk, the file system adds a ____ within the journal before the transaction commit block.

**Answer:** **Write barrier** (disk barrier, implemented with a disk cache flush). It guarantees the journal entries are durable before TxE is written. A checksum in the commit block is what lets you drop this barrier.

**11.5** To prevent overwriting a reused block (freed by deleting a file or directory) during crash recovery, ext3 adds a new type of record called a ____ record.

**Answer:** **Revoke.** A deleted directory's block may have been journaled (directories are metadata) and then reused for a new file's unjournaled data; replaying the old copy would overwrite it. Deleting writes a revoke record, and recovery first scans for revoke records and never replays revoked blocks.
