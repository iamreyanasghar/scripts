#!/usr/bin/env python3
"""
ZSH History Cleaner - Delete specific commands from zsh history
"""

import os
import subprocess
import sys
import readline
from pathlib import Path

def get_zsh_history_file():
    """Get the zsh history file path"""
    history_file = os.environ.get('HISTFILE')
    if not history_file:
        # Default zsh history location
        home = Path.home()
        history_file = home / '.zsh_history'
    return Path(history_file)

def read_history_file(history_file):
    """Read history file with multiple encoding attempts"""
    encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1', 'utf-16']
    
    for encoding in encodings:
        try:
            with open(history_file, 'r', encoding=encoding) as f:
                lines = f.readlines()
            return lines, encoding
        except (UnicodeDecodeError, UnicodeError):
            continue
        except Exception:
            continue
    
    # If all encodings fail, read as binary and decode with errors='ignore'
    try:
        with open(history_file, 'rb') as f:
            content = f.read()
            # Try to decode with utf-8 ignoring errors
            text = content.decode('utf-8', errors='ignore')
            lines = text.splitlines(True)  # Keep line endings
            return lines, 'utf-8 (with errors ignored)'
    except Exception as e:
        raise Exception(f"Cannot read history file: {e}")

def delete_commands_from_history(query):
    """Delete all commands matching the query from zsh history"""
    history_file = get_zsh_history_file()
    
    if not history_file.exists():
        print(f"❌ Error: History file not found at {history_file}")
        return False
    
    try:
        # Read the history file with proper encoding
        lines, encoding_used = read_history_file(history_file)
        
        # Filter out lines that contain the query
        filtered_lines = []
        removed_count = 0
        error_lines = 0
        
        for line in lines:
            try:
                # Check if the line contains the query (case-insensitive)
                # Zsh history format: ": timestamp:0;command"
                if ';' in line:
                    command_part = line.split(';', 1)[1].strip()
                    if query.lower() in command_part.lower():
                        removed_count += 1
                        continue
                filtered_lines.append(line)
            except Exception:
                # If we can't process a line, keep it to avoid data loss
                filtered_lines.append(line)
                error_lines += 1
        
        if removed_count == 0:
            print(f"ℹ️  No commands found matching '{query}'")
            return True
        
        if error_lines > 0:
            print(f"⚠️  Skipped {error_lines} unreadable line(s) (kept them intact)")
        
        # Write filtered lines back to history file
        with open(history_file, 'w', encoding='utf-8') as f:
            f.writelines(filtered_lines)
        
        print(f"✅ Successfully removed {removed_count} command(s) containing '{query}'")
        
        # Refresh zsh history
        refresh_zsh_history()
        
        return True
        
    except PermissionError:
        print(f"❌ Error: Permission denied - Cannot write to {history_file}")
        return False
    except Exception as e:
        print(f"❌ Error: Failed to delete commands - {e}")
        return False

def refresh_zsh_history():
    """Refresh zsh history in the current session"""
    try:
        # Reload history from file
        subprocess.run(['fc', '-R'], shell=True, capture_output=True)
        print("🔄 History refreshed")
    except Exception as e:
        print(f"⚠️  Warning: Could not refresh history automatically: {e}")
        print("   You may need to run: fc -R")

def should_exit(input_text):
    """Check if the input is an exit command"""
    exit_commands = ['/exit', '/quit', '/q', 'exit', 'quit']
    return input_text.strip().lower() in exit_commands

def main():
    print("=" * 60)
    print("🔍 ZSH History Cleaner")
    print("=" * 60)
    print("Enter queries to delete matching commands from zsh history")
    print("Type '/exit' or press Ctrl+D (^D) to exit")
    print("-" * 60)
    
    # Enable history for the input
    readline.parse_and_bind("tab: complete")
    
    total_deleted = 0
    
    while True:
        try:
            # Get user input
            query = input("\n🔎 Enter query to delete: ").strip()
            
            # Check for exit commands
            if should_exit(query):
                print("\n👋 Exiting...")
                break
            
            if not query:
                print("⚠️  Query cannot be empty")
                continue
            
            # Delete matching commands
            if delete_commands_from_history(query):
                total_deleted += 1
            
        except EOFError:
            # Ctrl+D pressed
            print("\n\n👋 Exiting...")
            break
        except KeyboardInterrupt:
            # Ctrl+C pressed
            print("\n\n⚠️  Operation cancelled by user")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            continue
    
    print(f"\n📊 Total operations performed: {total_deleted}")
    print("✨ Done!")

if __name__ == "__main__":
    main()
