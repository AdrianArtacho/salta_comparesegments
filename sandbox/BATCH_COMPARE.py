import sandbox.BATCH2 as BATCH2
import feat_relnorm
import subprocess
import time
import signal

def close_processes(processes):
    for process in processes:
        process.terminate()

def main():
    # Call BATCH.main() and capture the subprocesses
    batch_processes = BATCH2.main()

    print("batch_processes:", batch_processes)

    print("All processes spawned by BATCH.main() have completed.")

    # Add a delay of 5 seconds
    time.sleep(5)

    print("Choose now the folder, where all .json files were stored, to generate a 'relnorm' value for each of them")
    feat_relnorm.main()

if __name__ == '__main__':
    main()
