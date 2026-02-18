import sys

def attacks(c1, r1, c2, r2):
    """Check if two queens attack each other"""
    return (c1 == c2 or 
            r1 == r2 or 
            c1 + r1 == c2 + r2 or 
            c1 - r1 == c2 - r2)

def is_safe(c, r, col_used, pos_diag_used, neg_diag_used, n):
    """Check if position (c, r) is safe from all conflicts"""
    return (not col_used[c] and 
            not pos_diag_used[c + r] and 
            not neg_diag_used[c - r + n])

def mark(c, r, col_used, pos_diag_used, neg_diag_used, n, occupied):
    """Mark or unmark conflicts for position (c, r)"""
    col_used[c] = occupied
    pos_diag_used[c + r] = occupied
    neg_diag_used[c - r + n] = occupied

def solve_instance(n, preplaced):
    """Solve one n-queens instance"""
    
    # Initialize conflict tracking arrays
    row_used = [False] * (n + 1)
    col_used = [False] * (n + 1)
    pos_diag_used = [False] * (2 * n + 1)
    neg_diag_used = [False] * (2 * n + 1)
    
    # Check if preplaced queens attack each other
    for i in range(len(preplaced)):
        for j in range(i + 1, len(preplaced)):
            c1, r1 = preplaced[i]
            c2, r2 = preplaced[j]
            if attacks(c1, r1, c2, r2):
                return "No solution"
    
    # Mark conflicts from preplaced queens
    for c, r in preplaced:
        row_used[r] = True
        mark(c, r, col_used, pos_diag_used, neg_diag_used, n, True)
    
    # Find rows that need queens
    empty_rows = []
    for r in range(1, n + 1):
        if not row_used[r]:
            empty_rows.append(r)
    
    # If no empty rows, just return preplaced queens sorted
    if not empty_rows:
        all_queens = sorted(preplaced, key=lambda q: q[0])
        result = []
        for c, r in all_queens:
            result.append(str(c))
            result.append(str(r))
        return ' '.join(result)
    
    # Iterative DFS using stack
    placed_queens = []  # Using list as stack
    row_idx = 0
    try_col = 1
    
    while True:
        # Success - filled all empty rows
        if row_idx == len(empty_rows):
            # Combine placed queens and preplaced queens
            all_queens = placed_queens + preplaced
            # Sort by column
            all_queens.sort(key=lambda q: q[0])
            
            # Format output
            result = []
            for c, r in all_queens:
                result.append(str(c))
                result.append(str(r))
            return ' '.join(result)
        
        # Failure - backtracked past start
        if row_idx < 0:
            return "No solution"
        
        current_row = empty_rows[row_idx]
        found = False
        
        # Forward: try to place queen in current row
        for c in range(try_col, n + 1):
            if is_safe(c, current_row, col_used, pos_diag_used, neg_diag_used, n):
                # Place queen
                placed_queens.append((c, current_row))
                mark(c, current_row, col_used, pos_diag_used, neg_diag_used, n, True)
                
                # Move to next row
                row_idx += 1
                try_col = 1
                found = True
                break
        
        # Backward: backtrack if no valid placement
        if not found:
            if not placed_queens:
                return "No solution"
            
            # Undo last placement
            last_c, last_r = placed_queens.pop()
            mark(last_c, last_r, col_used, pos_diag_used, neg_diag_used, n, False)
            
            # Go back and try next column
            row_idx -= 1
            try_col = last_c + 1

def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py <input_file> <output_file>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        for line in infile:
            line = line.strip()
            if not line:
                continue
            
            parts = list(map(int, line.split()))
            n = parts[0]
            
            # Parse preplaced queens
            preplaced = []
            for i in range(1, len(parts), 2):
                col = parts[i]
                row = parts[i + 1]
                preplaced.append((col, row))
            
            # Solve
            result = solve_instance(n, preplaced)
            outfile.write(result + '\n')

if __name__ == "__main__":
    main()