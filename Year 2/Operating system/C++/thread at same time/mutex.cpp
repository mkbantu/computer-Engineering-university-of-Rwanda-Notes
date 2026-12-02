#include <iostream>
#include <thread>
#include <vector>
#include <mutex>

using namespace std;

// ------------------------------------------------------------
// MUTEX = MUTual EXclusion lock.
// Only ONE thread may hold the lock at a time.
// A thread that reaches a locked mutex must WAIT until it is free.
// ------------------------------------------------------------

int unsafe_counter = 0;          // shared by all threads
int safe_counter = 0;            // shared by all threads

mutex counter_mutex;             // protects safe_counter

const int INCREMENTS = 100000;   // many repeats make the race visible

void increment_unsafe() {
    for (int i = 0; i < INCREMENTS; ++i) {
        // This looks like one step, but it is really three:
        //   1) read counter   2) add 1   3) write counter
        // Two threads can interleave here and lose an update.
        ++unsafe_counter;
    }
}

void increment_safe() {
    for (int i = 0; i < INCREMENTS; ++i) {
        lock_guard<mutex> lock(counter_mutex); // lock on entry, unlock on exit

        // Only one thread at a time can execute this block.
        ++safe_counter;

        // lock_guard releases the mutex automatically here,
        // even if an exception is thrown.
    }
}

int main() {
    const int THREADS = 4;
    vector<thread> workers;

    cout << "Each of " << THREADS << " threads adds 1 exactly "
         << INCREMENTS << " times.\n";
    cout << "Expected final value: " << THREADS * INCREMENTS << "\n\n";

    // --- Without a mutex: race condition ---
    for (int i = 0; i < THREADS; ++i)
        workers.emplace_back(increment_unsafe);

    for (auto& t : workers)
        t.join();

    cout << "Without mutex : " << unsafe_counter
         << "  (usually too small - updates were lost)\n";
    workers.clear();

    // --- With a mutex: mutual exclusion ---
    for (int i = 0; i < THREADS; ++i)
        workers.emplace_back(increment_safe);

    for (auto& t : workers)
        t.join();

    cout << "With mutex    : " << safe_counter
         << "  (always correct)\n";

    return 0;
}
