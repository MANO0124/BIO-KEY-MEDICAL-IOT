import wfdb
import matplotlib.pyplot as plt


def load_ecg(record_path):
    # Load ECG record using wfdb
    record = wfdb.rdrecord(record_path)
    ecg_signal = record.p_signal[:, 0]  # first channel
    fs = record.fs  # sampling frequency
    return ecg_signal, fs


def plot_ecg(ecg_signal, fs, seconds=10):
    samples = int(seconds * fs)
    plt.figure(figsize=(12, 4))
    plt.plot(ecg_signal[:samples])
    plt.title("ECG Signal (MIT-BIH Record 100)")
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    ecg, fs = load_ecg("data/100")
    plot_ecg(ecg, fs)
