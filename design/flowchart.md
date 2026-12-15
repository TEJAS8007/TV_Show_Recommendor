# Rating Classification Flowchart

```mermaid
flowchart TD
    A([START]) --> B[/Input Rating/]
    B --> C{Rating missing?}

    C -->|Yes| D[Unrated]
    C -->|No| E{Outside 0-10?}

    E -->|Yes| F[Validation Error]
    E -->|No| G{Rating >= 8.5?}

    G -->|Yes| H[Must Watch]
    G -->|No| I{Rating >= 7.5?}

    I -->|Yes| J[Great]
    I -->|No| K{Rating >= 6.5?}

    K -->|Yes| L[Decent]
    K -->|No| M[Skip]

    D --> N([END])
    F --> N
    H --> N
    J --> N
    L --> N
    M --> N

    style A fill:#15803d,color:#fff
    style N fill:#15803d,color:#fff
    style D fill:#64748b,color:#fff
    style F fill:#dc2626,color:#fff
    style H fill:#16a34a,color:#fff
    style J fill:#2563eb,color:#fff
    style L fill:#eab308,color:#000
    style M fill:#ea580c,color:#fff
```