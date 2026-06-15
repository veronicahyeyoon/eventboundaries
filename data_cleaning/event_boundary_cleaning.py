import numpy as np

#basic filtering/cleaning/story length cleaning --> cleaning house :)

# filters out any event boundary presses within x seconds of each other
def filter_out_min_press_seconds(list_of_timestamps, min_seconds = 6):
    cleaned_list_of_timestamps = [list_of_timestamps[0]] # start with the first timestamp
    for timestamp in list_of_timestamps:
        if timestamp - cleaned_list_of_timestamps[-1] >= min_seconds:
            cleaned_list_of_timestamps.append(timestamp)

    return cleaned_list_of_timestamps


#filters out any participant with less than x total event boundary presses
def filter_out_min_number_elements(participants_lists_of_timestamps, min_number_of_elements = 5):
    final_filtered_participants = []
    for participant_list in participants_lists_of_timestamps:
        if len(participant_list) >= min_number_of_elements:
            final_filtered_participants.append(participant_list)
    
    return final_filtered_participants


# some story length conversions to ms
def turn_story_to_milliseconds(story_length_in_seconds = 221):
    story_length_in_ms = int(story_length_in_seconds * 1000)
    #print(story_length_in_ms)
    
    return story_length_in_ms


# making binary arrays for participants
def turn_participant_list_to_binary_arrays(participants_lists_of_timestamps, story_length_in_seconds):
    all_participants_turned_to_binary_array = []

    for each_participant_list in participants_lists_of_timestamps:
        array_for_one_participant = np.zeros(int(turn_story_to_milliseconds(story_length_in_seconds)), dtype = int)

        for exact_timestamp_pressed in each_participant_list:
            exact_timestamp_ms = int(exact_timestamp_pressed * 1000)
            margin_of_error_for_press_ms = int (0.5 * 1000)

            start_of_timestamp_with_margin_of_error_for_press = max(0, 
                                                            exact_timestamp_ms - margin_of_error_for_press_ms) #range control
            end_of_timestamp_with_margin_of_error_for_press = min(int(turn_story_to_milliseconds(story_length_in_seconds)) - 1, 
                                                                exact_timestamp_ms + margin_of_error_for_press_ms +1) #range control
            array_for_one_participant[start_of_timestamp_with_margin_of_error_for_press:
                                    end_of_timestamp_with_margin_of_error_for_press] = 1
        all_participants_turned_to_binary_array.append(array_for_one_participant)
    
    final_participant_binary_array = np.array(all_participants_turned_to_binary_array)
    print(final_participant_binary_array)

    return final_participant_binary_array