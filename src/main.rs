//! Kupel — Focus-agnostic OSINT investigation skill and CLI for AI agents.
//! Zero external crate dependencies; embeds `.agents/skills/osint/` at build time.

use std::env;
use std::fs;
use std::path::{Path, PathBuf};
use std::process::{Command, ExitCode};

include!(concat!(env!("OUT_DIR"), "/embedded_skill.rs"));

const VERSION: &str = env!("CARGO_PKG_VERSION");
const WEBSITE_URL: &str = "https://kupel.wtf";
const REPO_URL: &str = "https://github.com/Leucosiann/Kupel";

fn print_help() {
    println!(
        "Kupel v{VERSION} — Focus-Agnostic OSINT Investigation Skill for AI Agents\n\n\
Usage:\n  \
  kupel init [--dir <path>] [--global|-g] [--force|-f]   Install skill into .agents/skills/osint/\n  \
  kupel check [check_tools.py options]                   Probe installed local OSINT CLIs (read-only)\n  \
  kupel info                                             Show version and bundled skill modules\n  \
  kupel --version | -V                                   Print version\n  \
  kupel --help | -h                                      Show this help\n\n\
Examples:\n  \
  kupel init                  # Install into current project's .agents/skills/osint/\n  \
  kupel init -g               # Install globally into ~/.agents/skills/osint/\n  \
  kupel check --json          # Inspect local OSINT CLIs as JSON\n\n\
Website: {WEBSITE_URL}\n\
GitHub:  {REPO_URL}"
    );
}

fn home_dir() -> Option<PathBuf> {
    #[cfg(windows)]
    {
        env::var_os("USERPROFILE")
            .or_else(|| env::var_os("HOME"))
            .map(PathBuf::from)
    }
    #[cfg(not(windows))]
    {
        env::var_os("HOME").map(PathBuf::from)
    }
}

fn cmd_init(args: &[String]) -> ExitCode {
    let mut target_dir = match env::current_dir() {
        Ok(d) => d,
        Err(e) => {
            eprintln!("Failed to determine current directory: {e}");
            return ExitCode::FAILURE;
        }
    };
    let mut is_global = false;
    let mut force = false;

    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "-g" | "--global" => is_global = true,
            "-f" | "--force" => force = true,
            "--dir" => {
                if i + 1 >= args.len() {
                    eprintln!("Missing value for --dir");
                    return ExitCode::FAILURE;
                }
                i += 1;
                target_dir = PathBuf::from(&args[i]);
            }
            "-h" | "--help" => {
                print_help();
                return ExitCode::SUCCESS;
            }
            other => {
                eprintln!("Unknown option for init: {other}");
                return ExitCode::FAILURE;
            }
        }
        i += 1;
    }

    let base = if is_global {
        match home_dir() {
            Some(h) => h,
            None => {
                eprintln!("Could not determine home directory.");
                return ExitCode::FAILURE;
            }
        }
    } else {
        target_dir
    };

    let dest = base.join(".agents").join("skills").join("osint");

    if dest.exists() && !force {
        eprintln!(
            "Kupel skill already exists at: {}\nPass --force to overwrite.",
            dest.display()
        );
        return ExitCode::FAILURE;
    }

    if dest.exists() {
        if let Err(e) = fs::remove_dir_all(&dest) {
            eprintln!("Failed to clear existing directory: {e}");
            return ExitCode::FAILURE;
        }
    }

    for (rel, bytes) in SKILL_FILES {
        let out_path = dest.join(rel);
        if let Some(parent) = out_path.parent() {
            if let Err(e) = fs::create_dir_all(parent) {
                eprintln!("Failed to create directory {}: {e}", parent.display());
                return ExitCode::FAILURE;
            }
        }
        if let Err(e) = fs::write(&out_path, bytes) {
            eprintln!("Failed to write {}: {e}", out_path.display());
            return ExitCode::FAILURE;
        }
    }

    let scope = if is_global { "global" } else { "project" };
    println!(
        "Installed Kupel OSINT skill v{VERSION} ({scope}, {} files):",
        SKILL_FILES.len()
    );
    println!("  {}", dest.display());
    println!("\nNext steps:");
    println!("  1. Check optional local OSINT CLIs:  kupel check");
    println!("  2. Browse playbooks & live assays:   {WEBSITE_URL}");
    ExitCode::SUCCESS
}

fn cmd_check(args: &[String]) -> ExitCode {
    let Some((_, script_bytes)) = SKILL_FILES
        .iter()
        .find(|(rel, _)| *rel == "scripts/check_tools.py")
    else {
        eprintln!("Embedded check_tools.py not found.");
        return ExitCode::FAILURE;
    };

    let tmp_path = env::temp_dir().join(format!("kupel_check_tools_{}.py", std::process::id()));
    if let Err(e) = fs::write(&tmp_path, script_bytes) {
        eprintln!("Failed to stage check_tools.py: {e}");
        return ExitCode::FAILURE;
    }

    let candidates: &[&str] = if cfg!(windows) {
        &["python", "py", "python3"]
    } else {
        &["python3", "python"]
    };

    let mut result = None;
    for bin in candidates {
        match Command::new(bin).arg(&tmp_path).args(args).status() {
            Ok(status) => {
                result = Some(status);
                break;
            }
            Err(_) => continue,
        }
    }

    let _ = fs::remove_file(&tmp_path);

    match result {
        Some(status) if status.success() => ExitCode::SUCCESS,
        Some(_) => ExitCode::FAILURE,
        None => {
            eprintln!("Python 3 was not found in PATH. Install Python 3 to run `kupel check`.");
            ExitCode::FAILURE
        }
    }
}

fn cmd_info() -> ExitCode {
    let refs: Vec<&str> = SKILL_FILES
        .iter()
        .filter_map(|(rel, _)| rel.strip_prefix("references/"))
        .filter(|name| Path::new(name).extension().and_then(|e| e.to_str()) == Some("md"))
        .collect();

    println!("Kupel v{VERSION} — Focus-Agnostic OSINT Investigation Skill for AI Agents");
    println!("Website:   {WEBSITE_URL}");
    println!("GitHub:    {REPO_URL}");
    println!("Embedded:  {} skill files", SKILL_FILES.len());
    println!("Modules ({} reference files):", refs.len());
    for name in refs {
        println!("  - {name}");
    }
    ExitCode::SUCCESS
}

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    let Some(cmd) = args.first().map(|s| s.as_str()) else {
        print_help();
        return ExitCode::SUCCESS;
    };

    match cmd {
        "-h" | "--help" => {
            print_help();
            ExitCode::SUCCESS
        }
        "-V" | "--version" => {
            println!("kupel {VERSION}");
            ExitCode::SUCCESS
        }
        "init" => cmd_init(&args[1..]),
        "check" => cmd_check(&args[1..]),
        "info" => cmd_info(),
        other => {
            eprintln!("Unknown command: {other}\nRun \"kupel --help\" for usage.");
            ExitCode::FAILURE
        }
    }
}
