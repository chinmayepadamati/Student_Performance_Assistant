 # Student Performance Insight Assistant - Test Log

## Testing Results

| Test No. | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Upload valid CSV | CSV uploaded successfully | Successful | PASS |
| 2 | Upload empty CSV | Error message displayed | Error message displayed | PASS |
| 3 | Upload wrong CSV columns | Error message displayed | Error message displayed | PASS |
| 4 | Select a student | Student marks displayed | Successful | PASS |
| 5 | Calculate average marks | Correct average displayed | Successful | PASS |
| 6 | Find weakest subject | Weakest subject displayed | Successful | PASS |
| 7 | Display performance chart | Chart displayed | Successful | PASS |
| 8 | Generate AI study plan | Four-week plan displayed | Successful | PASS |
| 9 | Download study plan | CSV file downloaded | Successful | PASS |
| 10 | Missing marks | Validation error displayed | Error message displayed | PASS |

## Manual Verification

- Check the average marks using a calculator.
- Check the weakest subject using the uploaded CSV.
- Verify the generated study plan matches the student's weak subject.

## Conclusion

The application successfully analyzes student performance and generates personalized AI study plans.
 