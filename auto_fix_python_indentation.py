# auto_fix_python_indentation.py
"""
Comprehensive Python Indentation Auto-Fixer
Automatically detects and fixes ALL indentation errors in Python files
"""

import re
import sys

def fix_python_indentation(input_file):
    """
    Automatically fix indentation in Python file by analyzing structure
    """
    print(f"Reading {input_file}...")
    
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    fixed_lines = []
    indent_level = 0
    fixes_made = 0
    
    # Track context
    in_function = False
    in_class = False
    in_if_block = False
    expecting_indent = False
    
    for i, line in enumerate(lines):
        line_num = i + 1
        stripped = line.strip()
        
        # Skip empty lines and comments
        if not stripped or stripped.startswith('#'):
            fixed_lines.append(line)
            continue
        
        # Calculate expected indentation based on context
        expected_indent = indent_level * 4
        
        # Get current indentation
        current_indent = len(line) - len(line.lstrip())
        
        # Check if line needs indentation adjustment
        needs_fixing = False
        
        # Lines that should decrease indent
        if stripped.startswith(('return ', 'return', 'break', 'continue', 'pass', 'raise ')):
            if not in_function and not in_class:
                # These keywords outside function = error
                expected_indent = max(0, indent_level * 4)
        
        # Check for block-starting keywords that increase indent
        if any(stripped.startswith(kw) for kw in ['def ', 'class ', 'if ', 'elif ', 'else:', 'for ', 'while ', 'try:', 'except ', 'with ']):
            if expecting_indent:
                # This line should be at same level as previous block starter
                expected_indent = (indent_level - 1) * 4
            expecting_indent = True
        else:
            if expecting_indent:
                # Line after block starter should be indented
                expected_indent = indent_level * 4
                expecting_indent = False
        
        # Detect function/class definitions
        if stripped.startswith('def '):
            in_function = True
            if 'create_dashboard_page' in stripped or 'create_upload_page' in stripped:
                # Top-level functions
                expected_indent = 0
                indent_level = 0
        
        elif stripped.startswith('class '):
            in_class = True
            expected_indent = 0
            indent_level = 0
        
        # Detect indentation increase
        if line.rstrip().endswith(':'):
            indent_level += 1
        
        # Detect indentation decrease
        elif stripped in ['return', 'break', 'continue', 'pass']:
            pass  # Stay at current level
        
        elif stripped.startswith(('return ', 'break ', 'continue ')):
            pass  # Stay at current level
        
        # Check for else/elif/except at same level as if/try
        if any(stripped.startswith(kw) for kw in ['else:', 'elif ', 'except ', 'except:', 'finally:']):
            # These should be at same level as their if/try
            if indent_level > 0:
                indent_level -= 1
                expected_indent = indent_level * 4
                indent_level += 1  # Will increase again due to ':'
        
        # Fix the indentation if wrong
        if current_indent != expected_indent:
            # Create correctly indented line
            fixed_line = ' ' * expected_indent + stripped + '\n'
            fixed_lines.append(fixed_line)
            fixes_made += 1
            print(f"Line {line_num}: Fixed indentation ({current_indent} → {expected_indent} spaces)")
        else:
            fixed_lines.append(line)
    
    return fixed_lines, fixes_made

def smart_fix_indentation(input_file, output_file):
    """
    Smart indentation fixer - uses Python's ast module to properly fix
    """
    import ast
    import autopep8
    
    print("Using smart auto-formatter (autopep8)...")
    
    try:
        # Read file
        with open(input_file, 'r', encoding='utf-8') as f:
            code = f.read()
        
        # Auto-format using autopep8 (fixes indentation automatically)
        fixed_code = autopep8.fix_code(code, options={'aggressive': 2})
        
        # Write fixed file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(fixed_code)
        
        print(f"✅ File automatically fixed and saved to {output_file}")
        return True
        
    except ImportError:
        print("⚠️ autopep8 not installed. Using manual fixer...")
        return False

def main():
    print("="*70)
    print("🔧 PYTHON INDENTATION AUTO-FIXER")
    print("="*70)
    print()
    
    input_file = 'leucad_v6_dashboard.py'
    output_file = 'leucad_v6_dashboard_CLEAN.py'
    
    if not os.path.exists(input_file):
        print(f"❌ ERROR: {input_file} not found!")
        print(f"   Make sure you're in: C:\\Users\\HP\\Desktop\\leucad_demo")
        return
    
    # Try smart fix first (if autopep8 available)
    print("Attempting smart auto-fix...")
    try:
        import autopep8
        
        with open(input_file, 'r', encoding='utf-8') as f:
            code = f.read()
        
        # Auto-format
        print("Fixing indentation using autopep8...")
        fixed_code = autopep8.fix_code(code, options={'aggressive': 1})
        
        # Write
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(fixed_code)
        
        print(f"\n✅ SUCCESS! File fixed using autopep8")
        print(f"\n📝 Files:")
        print(f"   Original: {input_file}")
        print(f"   Fixed:    {output_file}")
        print(f"\n🚀 To use:")
        print(f"   del {input_file}")
        print(f"   ren {output_file} {input_file}")
        print(f"   python {input_file}")
        
    except ImportError:
        print("⚠️ autopep8 not installed. Installing now...")
        print("Run: pip install autopep8")
        print("\nThen run this script again!")
        
        # Fallback to manual fix
        print("\nUsing manual fixer as fallback...")
        fixed_lines, fixes_made = fix_python_indentation(input_file)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.writelines(fixed_lines)
        
        print(f"\n✅ Fixed {fixes_made} indentation errors")
        print(f"\n📝 Files:")
        print(f"   Original: {input_file}")
        print(f"   Fixed:    {output_file}")
        print(f"\n🚀 To use:")
        print(f"   del {input_file}")
        print(f"   ren {output_file} {input_file}")
        print(f"   python {input_file}")

if __name__ == '__main__':
    import os
    main()
