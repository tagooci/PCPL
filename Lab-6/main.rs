fn sort_by_absolute(values: &mut [i32]) {
    values.sort_by_key(|x| std::cmp::Reverse(x.unsigned_abs()));
}

macro_rules! show {
    ($label:expr, $values:expr) => {
        println!("{}: {:?}", $label, $values);
    };
}

fn main() {
    let mut data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4];
    show!("До сортировки", data);
    sort_by_absolute(&mut data);
    show!("После сортировки", data);
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn mixed_numbers() {
        let mut data = [4, -30, 0, 123];
        sort_by_absolute(&mut data);
        assert_eq!(data, [123, -30, 4, 0]);
    }

    #[test]
    fn equal_keys_keep_order() {
        let mut data = [1, -4, 4, -1];
        sort_by_absolute(&mut data);
        assert_eq!(data, [-4, 4, 1, -1]);
    }

    #[test]
    fn smallest_integer() {
        let mut data = [0, i32::MIN, i32::MAX];
        sort_by_absolute(&mut data);
        assert_eq!(data, [i32::MIN, i32::MAX, 0]);
    }
}
