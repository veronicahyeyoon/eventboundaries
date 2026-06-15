import os
import glob
import pandas as pd

# find all the csv files from folder
def files_found_for_human_judged_event_boundaries(folder_path_for_human_judged_event_boundaries):
    find_csv_files_for_human_judged_event_boundaries = glob.glob(os.path.join(folder_path_for_human_judged_event_boundaries, "*.csv"))
    if not os.path.isdir(folder_path_for_human_judged_event_boundaries):
        return print("file not found :(")
    
    return find_csv_files_for_human_judged_event_boundaries


# find files that have corresponding (story) timestamp column
def find_event_boundary_timestamp_column(folder_path_for_human_judged_event_boundaries, story_name):
    all_parsed_timestamps = []
    for iteration_columns_in_csv_file in files_found_for_human_judged_event_boundaries(folder_path_for_human_judged_event_boundaries):
        dataframe_for_csv_file = pd.read_csv(iteration_columns_in_csv_file)
        if story_name in dataframe_for_csv_file.columns:
            print("these are corresponding files:" , iteration_columns_in_csv_file)
            #print(dataframe_for_csv_file["story_1_segments.rt"])
            corresponding_column_values = dataframe_for_csv_file[story_name]
            for column_value in corresponding_column_values:
                if isinstance(column_value, str) and "," in column_value:
                    stripping_brackets_for_numbers = column_value.strip()
                    stripping_brackets_for_numbers = stripping_brackets_for_numbers.replace("[", "")
                    stripping_brackets_for_numbers = stripping_brackets_for_numbers.replace("]", "")
                    column_string_turned_to_numbers = [float(piece.strip()) for piece in stripping_brackets_for_numbers.split(",")]
                    all_parsed_timestamps.append(column_string_turned_to_numbers)
    
    return all_parsed_timestamps
