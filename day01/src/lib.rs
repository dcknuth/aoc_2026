use std::collections::HashMap;

pub fn part1(s: &String) -> u32 {
    let mut total: u32 = 1;
    let mut counts: HashMap<String, usize> = HashMap::new();
    for id in s.trim_end().lines() {
        if !id.is_empty() {
            *counts.entry(id.to_string()).or_insert(0) += 1;
        }
    }
    // sort by count
    let mut sorted: Vec<_> = counts.into_iter().collect();
    sorted.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(&b.0)));
    // product of top three
    for (value, _count) in &sorted[..3] {
        total *= value.parse::<u32>().expect("trouble converting to u32");
    }
    total
}

pub fn part2(s: &String) -> u32 {
    let mut total: u32 = 1;
    let mut counts: HashMap<String, usize> = HashMap::new();
    for id in s.trim_end().lines() {
        if !id.is_empty() {
            *counts.entry(id.to_string()).or_insert(0) += 1;
        }
    }
    // sort by count
    let mut sorted: Vec<_> = counts.into_iter().collect();
    sorted.sort_by(|a, b| a.1.cmp(&b.1).then(a.0.cmp(&b.0)));
    // product of top three
    for (value, _count) in &sorted[..3] {
        total *= value.parse::<u32>().expect("trouble converting to u32");
    }
    total
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_part1() {
        let s = "57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76".to_string();
        assert_eq!(part1(&s), 186276);
    }

    #[test]
    fn test_part2() {
        let s = "57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76".to_string();
        assert_eq!(part2(&s), 193050);
    }
}