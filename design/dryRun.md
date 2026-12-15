## Rating Classification — Dry Run

| Condition | Input 9.2 | Input 7.5 | Input NULL |
| :--- | :---: | :---: | :---: |
| Missing? | ❌ False | ❌ False | ✅ True |
| Outside 0–10? | ❌ False | ❌ False | — |
| Rating ≥ 8.5? | ✅ True | ❌ False | — |
| Rating ≥ 7.5? | — | ✅ True | — |
| Rating ≥ 6.5? | — | — | — |
| **Final Output** | **Must Watch** | **Great** | **Unrated** |

> **Boundary Testing:** 7.5 is the exact boundary value.
> It satisfies the condition Rating ≥ 7.5.