#!/usr/bin/env python3
"""
Wiki Markdown Sorter

This script automatically sorts markdown documentation files based on their table of contents structure.
It parses markdown files to extract headers, table of contents, and function documentation,
then reorganizes the content to match the order specified in the table of contents.

Features:
- Parses markdown files with TOC (Table of Contents) structure
- Extracts function documentation from ### headers
- Sorts functions according to TOC order
- Creates backup copies of original files (.backup extension)
- Replaces original files with sorted versions
- Handles both flat function lists and sectioned documentation

Usage:
    python fb_wiki_sorter.py                           # Process all .md files, no backup
    python fb_wiki_sorter.py -b                        # Process all .md files, create backup
    python fb_wiki_sorter.py -f filename.md            # Process specific file, no backup
    python fb_wiki_sorter.py -f filename.md -b         # Process specific file, create backup

Arguments:
    -f, --file          Specify a single file to process
    -b, --backup        Create backup files (.backup extension)

Author: FB Wiki Documentation Team
"""

import re
import glob
import os
import sys
import argparse
from collections import deque

# Pre-compile frequently used regex patterns for better performance
BRACKET_CONTENT_PATTERN = re.compile(r'\[([^\]]+)\]')
FUNCTION_HEADER_PATTERN = re.compile(r'^#{3} [A-Za-z0-9_]')
SECTION_HEADER_PATTERN = re.compile(r'^#{2,3} [A-Za-z0-9_]')
ANCHOR_CLEANUP_PATTERN = re.compile(r'[^\w\s\.-]')

# Constants
PLACEHOLDER_SECTION = '- (No registered built-in functions)'

def create_anchor(text):
    """
    Create a markdown anchor from text by converting to lowercase,
    removing special characters, and replacing spaces and dots with dashes.
    
    Args:
        text (str): Text to convert to anchor
        
    Returns:
        str: Clean anchor string
    """
    return ANCHOR_CLEANUP_PATTERN.sub('', text.lower()).replace(' ', '-').replace('.', '-')

def extract_bracket_content(line):
    """
    Extract content from markdown link brackets [content].
    
    Args:
        line (str): Line containing potential bracketed content
        
    Returns:
        str: Content inside brackets or stripped line if no brackets found
    """
    match = BRACKET_CONTENT_PATTERN.search(line)
    return match.group(1) if match else line.rstrip()

def is_valid_function(function_name, function_contents, section_name=None):
    """
    Check if a function name is valid and has content.
    
    Args:
        function_name (str): Name of the function
        function_contents (dict): Dictionary of function contents
        section_name (str, optional): Section name for creating unique key
        
    Returns:
        bool: True if function is valid and has content
    """
    if not function_name:
        return False
        
    # Try section-specific key first, then fallback to function name only
    if section_name:
        unique_key = f"{section_name}::{function_name}"
        if unique_key in function_contents:
            return True
    
    return function_name in function_contents

def parse_contents(file_path):
    """
    Parse markdown file to extract headers, table of contents, and function contents.
    
    Args:
        file_path (str): Path to the markdown file to parse
        
    Returns:
        tuple: (headers, table_of_contents, function_contents)
            - headers: list of header lines before TOC
            - table_of_contents: dict mapping section names to function lists
            - function_contents: dict mapping "section::function" keys to their content
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = deque(file)
    
    # Extract header section (before TOC)
    headers = []
    while lines:
        line = lines.popleft()
        if line.lstrip().startswith('-'):
            lines.appendleft(line)
            break
        else:
            headers.append(line)
    
    # Parse table of contents structure
    table_of_contents = {}
    current_section = None
    while lines:
        line = lines.popleft()
        if line.startswith('## '):
            lines.appendleft(line)
            break
        
        if line.startswith('---'):
            break
        
        if line.startswith('-'):
            current_section = []
            section_name = extract_bracket_content(line)
            table_of_contents[section_name] = current_section
        elif current_section is not None:
            function_name = extract_bracket_content(line)
            if function_name:
                current_section.append(function_name)

    # Parse function contents
    function_contents = {}
    current_section_name = None
    
    while lines:
        line = lines.popleft()
        
        # Check for section header (## Section Name)
        if line.startswith('## '):
            current_section_name = line[3:].strip()
            continue
            
        # Check for function header (### function_name)
        if not FUNCTION_HEADER_PATTERN.match(line):
            continue

        function_name = line[3:].strip()
        if not function_name:
            break

        function_content = []
        while lines:
            line = lines.popleft()
            if line.startswith('---') or SECTION_HEADER_PATTERN.match(line):
                # Put back the line for next iteration
                lines.appendleft(line)
                break
            function_content.append(line)

        # Create unique key combining section and function name
        if current_section_name:
            unique_key = f"{current_section_name}::{function_name}"
        else:
            unique_key = function_name
            
        function_contents[unique_key] = function_content

    return headers, table_of_contents, function_contents

def write_flat_structure(file_handle, table_of_contents, function_contents):
    """
    Write flat function structure (no sections) to file.
    
    Args:
        file_handle: Open file handle to write to
        table_of_contents: Dict mapping section names to function lists
        function_contents: Dict mapping function names to their content
    """
    # Write flat function index
    available_functions = [name for name in table_of_contents.keys() 
                          if is_valid_function(name, function_contents)]
    
    for function_name in available_functions:
        anchor = create_anchor(function_name)
        file_handle.write(f"- [{function_name}](#{anchor})\n")
    file_handle.write('\n---\n\n')

    # Write function contents
    valid_function_names = [name for name in function_contents.keys() 
                           if is_valid_function(name, function_contents)]
    
    for i, function_key in enumerate(valid_function_names):
        # Extract function name from key (handle both "section::name" and "name" formats)
        function_name = function_key.split("::")[-1] if "::" in function_key else function_key
        file_handle.write(f"### {function_name}\n")
        file_handle.writelines(function_contents[function_key])
        
        if i < len(valid_function_names) - 1:
            file_handle.write("---\n\n")

def write_sectioned_structure(file_handle, table_of_contents, function_contents):
    """
    Write sectioned structure to file.
    
    Args:
        file_handle: Open file handle to write to
        table_of_contents: Dict mapping section names to function lists
        function_contents: Dict mapping function names to their content
    """
    # Write structured table of contents
    for section_name, function_list in table_of_contents.items():
        section_anchor = create_anchor(section_name)
        file_handle.write(f"- [{section_name}](#{section_anchor})\n")
        
        for function_name in function_list:
            if not function_name:
                continue  # Skip empty entries but continue processing
            
            # Use section-function format for anchor with cleaned section name
            function_anchor = f"{section_anchor}-{function_name}"
            file_handle.write(f"  - [{function_name}](#{function_anchor})\n")

    # Write function contents by section
    for section_name, function_list in table_of_contents.items():
        file_handle.write(f"## {section_name}\n")
        
        valid_function_names = [name for name in function_list 
                               if is_valid_function(name, function_contents, section_name)]
        
        for i, function_name in enumerate(valid_function_names):
            section_anchor = create_anchor(section_name)
            file_handle.write(f"<a id=\"{section_anchor}-{function_name}\"></a>\n")
            file_handle.write(f"### {function_name}\n")
            
            # Try section-specific key first, then fallback to function name only
            unique_key = f"{section_name}::{function_name}"
            if unique_key in function_contents:
                file_handle.writelines(function_contents[unique_key])
            else:
                file_handle.writelines(function_contents[function_name])
            
            if i < len(valid_function_names) - 1:
                file_handle.write("---\n\n")

def write_sorted_markdown(file_handle, headers, table_of_contents, function_contents):
    """
    Write sorted markdown content to file handle.
    
    Args:
        file_handle: Open file handle to write to
        headers: List of header lines
        table_of_contents: Dict mapping section names to function lists
        function_contents: Dict mapping function names to their content
    """
    # Write headers
    file_handle.writelines(headers)

    # Determine structure type and write accordingly
    has_sections = any(len(function_list) > 0 for function_list in table_of_contents.values())
    
    if has_sections:
        write_sectioned_structure(file_handle, table_of_contents, function_contents)
    else:
        write_flat_structure(file_handle, table_of_contents, function_contents)

def process_file(file_path, create_backup=False):
    """
    Process a single markdown file: parse, sort, backup, and replace.
    
    Args:
        file_path (str): Path to the markdown file to process
        create_backup (bool): Whether to create backup file
        
    Returns:
        bool: True if processing succeeded, False otherwise
    """
    print(f"Processing {file_path}...")
    
    try:
        headers, table_of_contents, function_contents = parse_contents(file_path)
        
        # Skip files with no content or placeholder content
        if not table_of_contents:
            print(f"Skipping {file_path}: No table of contents found")
            return False

        if (len(table_of_contents) == 1 and 
            PLACEHOLDER_SECTION in table_of_contents):
            print(f"Skipping {file_path}: Contains placeholder content")
            return False
            
    except Exception as e:
        print(f"Error parsing {file_path}: {e}")
        return False
    
    # Generate sorted output file
    base_name = os.path.splitext(file_path)[0]
    output_file = f"{base_name}-sorted.md"
    
    with open(output_file, 'w', encoding='utf-8') as file:
        write_sorted_markdown(file, headers, table_of_contents, function_contents)
    
    # Handle backup and file replacement
    try:
        if create_backup:
            backup_file = f"{file_path}.backup"
            os.rename(file_path, backup_file)
            print(f"Backed up {file_path} to {backup_file}")
            os.rename(output_file, file_path)
            print(f"Replaced {file_path} with sorted version")
        else:
            os.remove(file_path)  # Remove original
            os.rename(output_file, file_path)  # Replace with sorted version
            print(f"Replaced {file_path} with sorted version (no backup)")
        
        return True
    except OSError as e:
        print(f"Error handling file operations for {file_path}: {e}")
        # Clean up temporary file if it exists
        if os.path.exists(output_file):
            os.remove(output_file)
        return False

def clean_backup_files():
    """Remove all existing backup files in current directory."""
    backup_files = glob.glob('*.backup')
    for backup_file in backup_files:
        os.remove(backup_file)

def get_markdown_files():
    """Get list of all markdown files in current directory."""
    return glob.glob('*.md')

def main():
    """
    Main function to process markdown files using command line arguments.
    Processes either a specific file or all .md files in current directory.
    Optionally creates backup copies based on arguments.
    """
    # Set up command line argument parser
    parser = argparse.ArgumentParser(
        prog='fb_wiki_sorter',
        description='Wiki Markdown Sorter - Automatically sort markdown documentation files based on their table of contents structure',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Description:
  This tool parses markdown files to extract table of contents and function documentation,
  then reorganizes the content to match the TOC order. It handles both flat function lists
  and sectioned documentation structures.

Examples:
  %(prog)s                                    Process all .md files, no backup
  %(prog)s -b                                 Process all .md files, create backup
  %(prog)s -f builtin-character.md            Process specific file, no backup  
  %(prog)s -f builtin-character.md -b         Process specific file, create backup

Features:
  • Automatically detects TOC structure
  • Sorts functions according to TOC order
  • Preserves original formatting and content
  • Optional backup creation
  • Batch processing support

For more information, see the script documentation.
        """
    )
    
    parser.add_argument('-f', '--file', type=str, metavar='FILENAME',
                        help='Process only the specified markdown file (e.g., builtin-character.md)')
    parser.add_argument('-b', '--backup', action='store_true',
                        help='Create backup files with .backup extension before replacing originals')
    parser.add_argument('--version', action='version', version='%(prog)s 1.0.0',
                        help='Show version information and exit')
    
    args = parser.parse_args()
    
    # Process specific file if provided
    if args.file:
        target_file = args.file
        
        # Validate file exists and is a markdown file
        if not os.path.exists(target_file):
            print(f"Error: File '{target_file}' not found")
            sys.exit(1)
        
        if not target_file.endswith('.md'):
            print(f"Error: File '{target_file}' is not a markdown file (.md)")
            sys.exit(1)
        
        # Process single file
        success = process_file(target_file, create_backup=args.backup)
        status = "Successfully processed" if success else "Failed to process"
        print(f"{status} {target_file}")
        return
    
    # Process all markdown files in current directory
    print("Processing all .md files in current directory...")
    
    # Clean up any existing backup files if not creating new ones
    if not args.backup:
        clean_backup_files()
            
    # Get all markdown files
    markdown_files = get_markdown_files()
    
    if not markdown_files:
        print("No .md files found in current directory")
        return
    
    # Process all files
    processed_count = sum(1 for file_path in markdown_files 
                         if process_file(file_path, create_backup=args.backup))
    
    backup_msg = " (with backup)" if args.backup else " (no backup)"
    print(f"\nCompleted! Successfully processed {processed_count} out of {len(markdown_files)} files{backup_msg}.")

if __name__ == '__main__':
    main()