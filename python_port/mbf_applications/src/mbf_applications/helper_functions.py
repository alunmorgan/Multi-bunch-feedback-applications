import datetime

import numpy as np


def hannwin(data: list | np.ndarray, dim: int = 0) -> list | np.ndarray:
    """apply a hanning window to the data."""
    if type(data) is list:
        window = np.hanning(len(data))
        data_windowed = list(data * window)
    else:
        window = np.hanning(data.shape[dim])
        if len(data.shape) > 1:
            s = list(data.shape)
            s[dim] = 1
            data_windowed = data * np.tile(window, (s[0], s[1]))
        else:
            data_windowed = data * window
    return data_windowed


def movmean(data: list, window_size: int) -> list:
    i = 0
    # Initialize an empty list to store moving averages
    moving_averages = []

    # Loop through the array to consider every window.
    while i < len(data) - window_size + 1:
        # Calculate the average of current window
        window_average = sum(data[i : i + window_size]) / window_size

        # Store the average of current
        # window in moving average list
        moving_averages.append(window_average)

        # Shift window to right by one position
        i += 1
    return moving_averages


def reconfigure_to_lists(input_data: list[dict]) -> dict:
    """Change from a list of dictionaries to a dictionary of lists."""
    out: dict = {}
    data_field_names = input_data[0].keys()
    for field_name in data_field_names:
        out[field_name] = []
        for ke in range(len(input_data)):
            out[field_name].append(input_data[ke][field_name])

    return out


def generate_sweep(sweep_start: float, sweep_end: float, sweep_step: float) -> list:
    """Generate a sweep from start to end and back again."""
    sweep_vals = list(np.arange(sweep_start, sweep_end, sweep_step))
    sweep_vals.extend(
        list(
            np.arange(
                sweep_end - sweep_step,
                sweep_start,
                -sweep_step,
            )
        )
    )
    sweep_vals.extend([sweep_start])
    return sweep_vals


def cat_multi_dim(
    cat_dim: int, original_data: np.ndarray, new_data: np.ndarray
) -> np.ndarray:
    """concatinates multi-dimensional data in the cat_dim dimension,
    pads the other dimensions as necessary.
    will return the combined matrix.

    example: combined_data = cat_multi_dim(cat_dim,original_data, new_data)
    """
    ## Padding the arrays to make them the same size in all dimensions
    original_data_size = original_data.shape
    new_data_size = new_data.shape
    # find max in each dimension
    max_size = np.max(np.array([original_data_size, new_data_size]), axis=0)
    padding_original = max_size - original_data_size
    padding_new = max_size - new_data_size
    # do not pad in cat_dim
    padding_original[cat_dim] = 0
    padding_new[cat_dim] = 0

    padded_original = np.pad(
        original_data,
        ((0, padding_original[0]), (0, padding_original[1]), (0, padding_original[2])),
        constant_values=np.nan,
    )
    padded_new = np.pad(
        original_data,
        ((0, padding_new[0]), (0, padding_new[1]), (0, padding_new[2])),
        constant_values=np.nan,
    )

    combined_data = np.concatenate((padded_original, padded_new), axis=cat_dim)
    return combined_data


def construct_datestamped_filename(name_str: str, c: datetime.datetime) -> str:
    """constructs a datestamped filename
    name_str is a identifier string added at the begining of the name.
    c is a datetime object.

    example filename = construct_filename('MBF', clock)
    """
    filename = f"{name_str}_{c.day:02d}_{c.month:02d}_{c.year}_{c.hour:02d}-{c.minute:02d}-{c.second:02d}"

    return filename


def mode_to_frequency(RF, harmonic_number, tune, data):
    """converts a mode scan into the equivalent frequencies."""
    x_data_p1 = (RF / harmonic_number) * (range(harmonic_number / 2) + tune)
    x_data_p2 = RF - (RF / harmonic_number) * (
        range((harmonic_number / 2), (harmonic_number)) + tune
    )
    x_data = np.cat(2, x_data_p1, x_data_p2)
    x_data, ind = np.sort(x_data)
    data = data[ind]
    return x_data, data
