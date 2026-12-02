#include <iostream>
#include <thread>
#include <queue>
#include <mutex>
#include <condition_variable>
#include <chrono>

using namespace std;

// ------------------------------------------------------------
// MONITOR = a shared object whose data is accessed only through
// synchronized operations. It combines:
//   * private shared data        -> the queue
//   * a mutex                    -> only one thread inside an operation
//   * condition variables        -> threads wait until a state is true
//
// Here the monitor is a bounded buffer (size 3) used by
// producers and consumers - the classic producer/consumer problem.
// ------------------------------------------------------------

class BoundedBufferMonitor {
private:
    queue<int> buffer;
    const size_t capacity;

    mutable mutex m;                 // protects the buffer
    condition_variable not_full;     // signalled when space becomes available
    condition_variable not_empty;    // signalled when an item becomes available

public:
    explicit BoundedBufferMonitor(size_t cap) : capacity(cap) {}

    // Monitor operation: insert an item (blocks if the buffer is full)
    void produce(int item) {
        unique_lock<mutex> lock(m);

        not_full.wait(lock, [this] { return buffer.size() < capacity; });

        buffer.push(item);
        cout << "Produced " << item
             << "  (buffer size = " << buffer.size() << ")\n";

        lock.unlock();               // release before signalling
        not_empty.notify_one();      // wake ONE waiting consumer
    }

    // Monitor operation: remove an item (blocks if the buffer is empty)
    int consume() {
        unique_lock<mutex> lock(m);

        not_empty.wait(lock, [this] { return !buffer.empty(); });

        int item = buffer.front();
        buffer.pop();
        cout << "Consumed " << item
             << "  (buffer size = " << buffer.size() << ")\n";

        lock.unlock();
        not_full.notify_one();       // wake ONE waiting producer
        return item;
    }
};

BoundedBufferMonitor buffer(3);

void producer(int id) {
    for (int i = 1; i <= 4; ++i) {
        int item = id * 10 + i;      // e.g. producer 2 -> 21, 22, ...
        buffer.produce(item);
        this_thread::sleep_for(chrono::milliseconds(100));
    }
}

void consumer(int id) {
    for (int i = 0; i < 4; ++i) {
        int item = buffer.consume();
        cout << "  -> Consumer " << id << " got " << item << "\n";
        this_thread::sleep_for(chrono::milliseconds(150));
    }
}

int main() {
    cout << "Monitor demo: bounded buffer of size 3\n";
    cout << "Producers wait when full; consumers wait when empty.\n\n";

    thread p1(producer, 1);
    thread p2(producer, 2);
    thread c1(consumer, 1);
    thread c2(consumer, 2);

    p1.join();
    p2.join();
    c1.join();
    c2.join();

    cout << "\nAll producers and consumers finished.\n";
    return 0;
}
