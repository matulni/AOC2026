use std::collections::HashMap;
use std::fs;

type Value = u64;
type Reps = u64;
type Rank = Vec<Entry>;
type Counter = HashMap<Value, Reps>;
type Comparator = fn(&Entry, &Entry) -> bool;

struct Entry {
    value: Value,
    reps: Reps,
}

fn count(data: Vec<Value>) -> Counter {
    let mut counter: Counter = HashMap::new();

    for val in data {
        counter.entry(val).and_modify(|rep| *rep += 1).or_insert(1);
    }

    counter
}

fn _compute_rank_position(rank: &Rank, new_entry: &Entry, comparator: Comparator) -> usize {
    for (i, entry) in rank.iter().enumerate() {
        if comparator(new_entry, entry) {
            return i;
        }
    }
    rank.len()
}

fn compute_rank(counter: &Counter, rank_len: usize, comparator: Comparator) -> Rank {
    let mut rank = Vec::<Entry>::new();
    for (&value, &reps) in counter {
        let entry = Entry { value, reps };
        let pos = _compute_rank_position(&rank, &entry, comparator);
        if pos < rank_len {
            rank.insert(pos, entry);
            if rank.len() > rank_len {
                rank.pop();
            }
        }
    }
    rank
}

fn compute_answer(rank: &Rank) -> u64 {
    rank.iter().map(|e| e.value).product()
}

fn comparator_part_1(e1: &Entry, e2: &Entry) -> bool {
    e1.reps > e2.reps
}

fn comparator_part_2(e1: &Entry, e2: &Entry) -> bool {
    e1.reps < e2.reps
}

fn main() {
    let contents =
        fs::read_to_string("../data/day01.txt").expect("Should have been able to read the file");

    let mut data = Vec::<Value>::new();
    for line in contents.lines().filter(|line| !line.is_empty()) {
        data.push(line.parse::<Value>().unwrap());
    }

    let rank_len = 3;
    let counter = count(data);

    let rank_1 = compute_rank(&counter, rank_len, comparator_part_1);
    let rank_2 = compute_rank(&counter, rank_len, comparator_part_2);

    let answer_1 = compute_answer(&rank_1);
    let answer_2 = compute_answer(&rank_2);

    println!("Part 1: {answer_1}");
    println!("Part 2: {answer_2}");
}
