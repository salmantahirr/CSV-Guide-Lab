"""Read-only validator for a two-column inventory export."""
import csv,sys
from pathlib import Path
def inspect(path):
    with Path(path).open(encoding='utf-8-sig',newline='') as stream:
        reader=csv.reader(stream,strict=True)
        if next(reader,None)!=['sku','quantity']:
            return ['Expected header sku,quantity']
        seen=set()
        errors=[]
        for row in reader:
            problem=None
            if len(row)!=2 or not row[0].strip():
                problem='Missing SKU or incorrect column count'
            elif row[0].strip() in seen:
                problem='Duplicate SKU'
            elif not (row[1].isascii() and row[1].isdigit()):
                problem='Use a nonnegative whole quantity'
            else:
                seen.add(row[0].strip())
            if problem: errors.append(f'Line {reader.line_num} — {problem}')
        return errors if seen or errors else ['No inventory rows']
if __name__=='__main__':
    try:
        issues=inspect(sys.argv[1])
    except (OSError,IndexError,UnicodeError,csv.Error):
        print('Provide a readable UTF-8 CSV file with valid quoting')
        sys.exit(2)
    print('\n'.join(issues) or 'PASS — inventory format accepted')
    sys.exit(int(bool(issues)))
