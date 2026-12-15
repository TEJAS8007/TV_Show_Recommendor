


# TV Show Explorer and Recommender

## Project Implementation Workflow

```mermaid
flowchart TD

    A([Start Project])

    A --> B["Step 1: Connect to API"]

    B --> C["Step 2: Fetch TV Shows using Pagination"]

    C --> D["Step 3: Save Raw JSON Data"]

    D --> E["Step 4: Fetch Episodes and Cast for Top 60 Shows"]

    E --> F["Step 5: Validate Data"]

    F --> G{Valid Record?}

    G -->|No| H["Save Rejected Record with Reason"]

    G -->|Yes| I["Step 6: Clean and Flatten Data"]

    I --> J["Step 7: Apply Business Rules"]

    J --> K["Step 8: Save CSV and JSON"]

    K --> L["Step 9: Generate Recommendations"]

    K --> M["Step 10: Perform Data Analysis"]

    L --> N["Step 11: Generate Final Report"]

    M --> N

    N --> O["Step 12: Testing and Reconciliation"]

    O --> P([Project Completed])
```