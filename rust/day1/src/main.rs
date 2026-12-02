use std::fs;

fn main() {
    let mut input: Vec<u16> = get_input();

    let mut three_most_common: Vec<u16> = Vec::new();

    for _i in 0..3 {
        let most_common: u16 = get_most_common(&mut input);
        three_most_common.push(most_common);
        input.retain(|&n| n != most_common);
    }

}

fn get_most_common(input: &mut Vec<u16>) -> u16 {

    let mut current_most_common: u16 = 0;
    let mut current_most_common_amount: usize = 0;

    let unique_nums: Vec<u16> = filter_duplicates(input);

    for unique in unique_nums.iter() {
        let num_count: usize = input.iter().filter(|&n| *n == *unique).count();

        if num_count > current_most_common_amount {
            current_most_common = *unique;
            current_most_common_amount = num_count;
        }
    }

    current_most_common

}

fn filter_duplicates(input: &mut Vec<u16>) -> Vec<u16> {
    let mut filtered_vec: Vec<u16> = Vec::new();

    for value in input.iter() {
        if !filtered_vec.contains(value) {
            filtered_vec.push(*value);
        }
    }

    filtered_vec
} 

fn get_input() -> Vec<u16>{
    let content: String = fs::read_to_string("input.txt").expect("err");
    let values: Vec<u16> = content.split_whitespace().map(|s| s.parse::<u16>().expect("non number")).collect();
    values
}