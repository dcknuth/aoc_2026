use std::collections::HashMap;

pub fn part1(s: &String) -> u32 {
    let waypoints: Vec<char> = vec!['r', 'o', 'y', 'g', 'b', 'v'];
    let mut index: usize = 0;
    let mut steps: u32 = 0;
    let mut chars = s.chars();

    while let Some(c) = chars.next() {
        index = (index + 1) % 6; // remainder works here, no negatives
        steps += 1;
        while waypoints[index] != c {
            index = (index + 1) % 6;
            steps += 1;
        }
    }

    steps
}

pub fn part2(s: &String) -> u32 {
    let mut steps: u32 = 0;
    let waypoints: Vec<char> = vec!['r', 'o', 'y', 'g', 'b', 'v'];
    let mut chars = s.chars();
    let mut counts: HashMap<char, usize> = HashMap::new();
    while let Some(c) = chars.next() {
        *counts.entry(c).or_insert(0) += 1;
    }
    // add Rs
    if let Some(i) = counts.get(&'r') {
        steps += 6 * *i as u32;
    }
    // step through the other waypoints from the farthest
    let mut dist = 5u32;
    for j in (1..=5usize).rev() {
        if let Some(k) = counts.get(&waypoints[j]) {
            steps += dist;
            steps += 6 * (k - 1) as u32;
            dist = 5;
        } else {
            dist -= 1;
        }
    }

    steps
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_part1() {
        let s = "obbvb".to_string();
        assert_eq!(part1(&s), 16);
    }

    #[test]
    fn test_part2() {
        let s = "rybryb".to_string();
        assert_eq!(part2(&s), 32);
    }
}