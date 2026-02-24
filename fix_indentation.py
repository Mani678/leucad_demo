# fix_indentation.py
"""
Auto-fix indentation in leucad_v6_dashboard.py
Run this to automatically correct the indentation errors at lines 684-687
"""

def fix_indentation(input_file, output_file):
    """Fix indentation issues in Python file"""
    
    print(f"Reading {input_file}...")
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    fixed_lines = []
    fixes_made = 0
    
    for i, line in enumerate(lines):
        line_num = i + 1
        
        # Fix line 684: if statement needs 4 spaces
        if line_num == 684 and line.strip().startswith('if ') and 'Priority' in line:
            fixed_lines.append('    if \'Priority\' in patterns.columns:\n')
            print(f"✓ Fixed line {line_num}: Added indentation to 'if Priority' statement")
            fixes_made += 1
        
        # Fix line 685: high_risk_count needs 8 spaces
        elif line_num == 685 and 'high_risk_count' in line and 'isin' in line:
            fixed_lines.append('        high_risk_count = len(patterns[patterns[\'Priority\'].isin([\'Critical\', \'High\'])])\n')
            print(f"✓ Fixed line {line_num}: Added indentation to high_risk_count assignment")
            fixes_made += 1
        
        # Fix line 686: else needs 4 spaces
        elif line_num == 686 and line.strip() == 'else:':
            fixed_lines.append('    else:\n')
            print(f"✓ Fixed line {line_num}: Added indentation to 'else'")
            fixes_made += 1
        
        # Fix line 687: high_risk_count needs 8 spaces
        elif line_num == 687 and 'high_risk_count' in line and 'RiskScore' in line:
            fixed_lines.append('        high_risk_count = len(patterns[patterns[\'RiskScore\'] >= 6])\n')
            print(f"✓ Fixed line {line_num}: Added indentation to high_risk_count calculation")
            fixes_made += 1
        
        else:
            # Keep line as is
            fixed_lines.append(line)
    
    # Write fixed file
    print(f"\nWriting fixed file to {output_file}...")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.writelines(fixed_lines)
    
    print(f"\n{'='*60}")
    print(f"✅ SUCCESS! Fixed {fixes_made} indentation errors")
    print(f"{'='*60}")
    print(f"\n📝 Files:")
    print(f"   Original: {input_file} (preserved)")
    print(f"   Fixed:    {output_file} (ready to use)")
    print(f"\n🚀 Next steps:")
    print(f"   1. Delete {input_file}")
    print(f"   2. Rename {output_file} to leucad_v6_dashboard.py")
    print(f"   3. Run: python leucad_v6_dashboard.py")
    print(f"\n{'='*60}")

if __name__ == '__main__':
    print("="*60)
    print("🔧 Leucad v6 Indentation Fixer")
    print("="*60)
    print()
    
    input_file = 'leucad_v6_dashboard.py'
    output_file = 'leucad_v6_dashboard_FIXED.py'
    
    try:
        fix_indentation(input_file, output_file)
    except FileNotFoundError:
        print(f"\n❌ ERROR: Could not find '{input_file}'")
        print(f"   Make sure you run this script in: C:\\Users\\HP\\Desktop\\leucad_demo")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
