//! `iconv` for Skua Bash, compatible with Git Bash's `iconv`. See `src/iconv/`.

#[path = "../iconv/mod.rs"]
mod iconv;

fn main() -> std::process::ExitCode {
    iconv::main_exit()
}
