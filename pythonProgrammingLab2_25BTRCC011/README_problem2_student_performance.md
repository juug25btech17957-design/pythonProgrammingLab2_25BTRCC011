# Problem 2: Student Grade Calculator & Report Card Generator

## Assignment Overview
This Python program calculates a student's overall performance based on marks in 5 subjects and generates a professional report card with grade assignment.

## Features
✅ Multi-subject performance tracking (5 subjects)  
✅ Student identification (Name + USN/Roll No)  
✅ Automatic percentage calculation  
✅ Dynamic grade assignment based on performance thresholds  
✅ Professional report card generation  
✅ Formatted output with alignment and spacing  

## Grading System

| Percentage Range | Grade | Description |
|-----------------|-------|-------------|
| ≥ 90% | O | Outstanding |
| 80-89% | A+ | Excellent |
| 70-79% | A | Very Good |
| 60-69% | B | Good |
| 50-59% | C | Satisfactory |
| < 50% | RA | Re-appear |

## Program Logic

### Input Phase
1. Student enters name and USN/Roll No
2. Marks entered for 5 subjects (out of 100 each)
3. System calculates total and percentage

### Processing Phase
- **Total Marks**: Sum of all 5 subject marks (max 500)
- **Percentage**: (Total / 500) × 100
- **Grade Assignment**: Based on percentage brackets

### Output Phase
- Professional report card header
- Individual subject scores
- Total marks and percentage
- Final grade assignment

## Sample Execution
```
 Student Grade Calculator
-----------------------------------
Student Name: Aniket
USN / Roll No: 25BTRCC001

Enter marks out of 100:
  Subject 1: 92
  Subject 2: 88
  Subject 3: 95
  Subject 4: 87
  Subject 5: 90

========================================
       REPORT CARD: ANIKET
       USN: 25BTRCC001
========================================
Subject 1:                      92.00 / 100
Subject 2:                      88.00 / 100
Subject 3:                      95.00 / 100
Subject 4:                      87.00 / 100
Subject 5:                      90.00 / 100
----------------------------------------
Total Marks:              452.00 / 500
Percentage:                 90.40%
Final Grade:                  O (Outstanding)
========================================
```

## Technical Details
| Aspect | Details |
|--------|---------|
| **Language** | Python 3.x |
| **Subjects** | 5 (fixed) |
| **Max Marks per Subject** | 100 |
| **Total Marks** | 500 |
| **Calculation Method** | Average percentage |
| **Output Format** | Professional report card |

## Key Concepts Demonstrated
- Variables and user input
- Lists for data collection
- Loop iteration with enumerate()
- Multiple conditional branches (if-elif-else)
- String formatting with alignment
- Percentage calculations
- Grade logic implementation

## How to Run
```bash
python problem2_student_performance.py
```

## Testing Checklist
- [ ] Test boundary scores (90, 89, 80, 79, etc.)
- [ ] Verify all grade assignments
- [ ] Check formatting and alignment
- [ ] Test with different USN formats
- [ ] Verify percentage calculation accuracy
- [ ] Check decimal precision

## Edge Cases
- Minimum score (0) → RA grade
- Maximum score (500) → O grade
- Boundary values (e.g., exactly 90.00%)

## Files
- `problem2_student_performance.py` - Main program

## Author Notes
Lab 011 - Python Programming Assignment  
Focus: Arrays/Lists, Conditionals, String Formatting, Grade Calculation Logic

---
*Last Updated: 2026-08-08*
