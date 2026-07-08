// daxpy-mt.cc
#include <iostream>
#include <thread>
#include <vector>
#include <cstdlib>
#include <cmath>
#include <chrono>
#include <iomanip>

// gem5 instrumentation (if available)
#ifndef M5OP_H
#define m5_work_begin(a, b) ((void)0)
#define m5_work_end(a, b)   ((void)0)
#endif

#define VECTOR_SIZE 1000000
#define MAX_THREADS 16

void daxpy_thread(double a, double* x, double* y, int start, int end) {
    for (int i = start; i < end; ++i) {
        y[i] = a * x[i] + y[i];
    }
}

int main(int argc, char* argv[]) {
    int num_threads = (argc > 1) ? std::atoi(argv[1]) : 2;
    if (num_threads > MAX_THREADS) {
        std::cerr << "Threads > MAX_THREADS\n";
        return 1;
    }

    double* x = new double[VECTOR_SIZE];
    double* y = new double[VECTOR_SIZE];
    double a = 2.5;

    srand(42);
    for (int i = 0; i < VECTOR_SIZE; ++i) {
        x[i] = (double)rand() / RAND_MAX;
        y[i] = (double)rand() / RAND_MAX;
    }

    int chunk = VECTOR_SIZE / num_threads;
    std::vector<std::thread> threads;
    threads.reserve(num_threads);

    m5_work_begin(0, 0);   // mark parallel region start

    for (int t = 0; t < num_threads; ++t) {
        int start = t * chunk;
        int end = (t == num_threads - 1) ? VECTOR_SIZE : start + chunk;
        threads.emplace_back(daxpy_thread, a, x, y, start, end);
    }

    for (auto& th : threads) th.join();

    m5_work_end(0, 0);     // mark parallel region end

    // verification (optional)
    double sum = 0.0;
    for (int i = 0; i < VECTOR_SIZE; ++i) sum += y[i];
    std::cout << "Threads: " << num_threads << " Sum: " << std::fixed << std::setprecision(6) << sum << std::endl;

    delete[] x;
    delete[] y;
    return 0;
}
