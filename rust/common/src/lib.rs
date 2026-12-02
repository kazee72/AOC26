//! Shared helpers for the AOC26 rust days: input loading, parsing, timing.

use std::time::{Duration, Instant};

/// Reads `input.txt` from the directory of the crate that calls this.
pub fn read_input() -> String {
    // `cargo run` injects CARGO_MANIFEST_DIR for the launched binary, so
    // input.txt is found next to the day crate regardless of cwd.
    // Fallback: input.txt in the cwd, for running the built exe directly.
    let path = match std::env::var("CARGO_MANIFEST_DIR") {
        Ok(dir) => std::path::PathBuf::from(dir).join("input.txt"),
        Err(_) => std::path::PathBuf::from("input.txt"),
    };
    std::fs::read_to_string(&path).unwrap_or_else(|_| panic!("failed to read {}", path.display()))
}

/// One integer per line; blank lines and surrounding whitespace are ignored.
pub fn parse_i64_lines(input: &str) -> Vec<i64> {
    input
        .lines()
        .map(str::trim)
        .filter(|l| !l.is_empty())
        .map(|l| l.parse().expect("non-integer line in input"))
        .collect()
}

/// Runs `f`, prints `[label] <elapsed>` to stderr, and returns (result, elapsed).
pub fn time<T>(label: &str, f: impl FnOnce() -> T) -> (T, Duration) {
    let start = Instant::now();
    let result = f();
    let elapsed = start.elapsed();
    eprintln!("[{}] {}", label, fmt_duration(elapsed));
    (result, elapsed)
}

/// Shortest sensible unit: ns, us, ms or s.
pub fn fmt_duration(d: Duration) -> String {
    let ns = d.as_nanos() as f64;
    if ns < 1_000.0 {
        format!("{}ns", ns)
    } else if ns < 1_000_000.0 {
        format!("{:.1}us", ns / 1_000.0)
    } else if ns < 1_000_000_000.0 {
        format!("{:.1}ms", ns / 1_000_000.0)
    } else {
        format!("{:.2}s", ns / 1_000_000_000.0)
    }
}
