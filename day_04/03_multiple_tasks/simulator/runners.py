from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from multiprocessing import pool
from time import perf_counter

from work import process


def measure(run, tasks, workers):
   start = perf_counter()
   result = run(tasks, workers)
   end = perf_counter()

   passed = end - start
   return result, passed


def run_sequential(tasks, workers):
    results = []

    for task in tasks:
        result = process(task)
        results.append(result)

    return results


def run_threaded(tasks, workers):
    # TODO: Map process over the tasks with a ThreadPoolExecutor of max_workers=workers
    # TODO: Return the results as a list


    with ThreadPoolExecutor(max_workers=workers) as  pool:
        results = list (pool.map(process, tasks))


    return results






def run_processes(tasks, workers):
    # TODO: Do the same with a ProcessPoolExecutor
    pass
