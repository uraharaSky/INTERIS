# INTERIS — Architecture

**Interdependent Asset Intelligence / Relationship Discovery System**

> Discover, analyze, validate, and explain economically meaningful relationships between financial assets.

**Version:** 0.1.0  
**Status:** Foundation / Early Development

---

## 1. Overview

INTERIS is a financial relationship intelligence system designed to discover and validate dependencies and interrelationships between financial assets.

The primary objective is **not** to generate trading signals or maximize portfolio returns.

The primary objective is:

> **Determine whether a meaningful relationship exists between two financial entities, understand the mechanism and direction of that relationship, measure its statistical and temporal characteristics, and evaluate how stable that relationship is over time.**

INTERIS should distinguish between:

- correlation
- statistical dependence
- temporal dependence
- economic dependence
- predictability
- stability
- tradeability

These concepts must not be treated as interchangeable.

---

# 2. Design Philosophy

INTERIS follows several core principles.

## 2.1 Evidence before scoring

The system should collect observable evidence before producing any aggregate relationship score.

For example:

```text
Pearson correlation       0.82
Spearman correlation      0.79
Cointegration             TRUE
Best lag                  +20 days
Granger A → B             TRUE
Rolling stability         0.71
```

An aggregate confidence or relationship score may be introduced later, but it must be derived from interpretable evidence.

---

## 2.2 Correlation is not interdependency

Two assets moving together does not establish an economic relationship.

INTERIS therefore separates:

```text
Correlation
     ↓
Statistical dependence
     ↓
Temporal dependence
     ↓
Economic mechanism
     ↓
Relationship validation
```

A relationship should become stronger as independent forms of evidence support the same underlying hypothesis.

---

## 2.3 No premature trading layer

INTERIS is initially a **relationship discovery and validation system**.

Trading, portfolio construction, reinforcement learning, and profitability optimization are outside the first milestone.

The system should first answer:

> "Does this relationship actually exist?"

Only afterward should downstream systems ask:

> "Can this information be used?"

---

## 2.4 Reproducibility

Every analysis should be reproducible from:

- asset identifiers
- analysis period
- data source
- data timestamp
- methodology
- parameters
- evidence produced

Future versions should enforce timestamp-aware information sets to prevent look-ahead bias.

---

# 3. High-Level Architecture

```text
                         INTERIS
                            │
          ┌─────────────────┴─────────────────┐
          │                                   │
          ▼                                   ▼
   DATA FOUNDATION                    KNOWLEDGE LAYER
          │                                   │
     ┌────┼────┐                         ┌────┼────┐
     ▼    ▼    ▼                         ▼    ▼    ▼
   Market Fund. Macro                 Business Filings NLP
     │    │    │                         │    │    │
     └────┼────┘                         └────┼────┘
          │                                   │
          └─────────────────┬─────────────────┘
                            ▼
                  RELATIONSHIP ENGINE
                            │
             ┌──────────────┼──────────────┐
             ▼              ▼              ▼
       Statistical      Temporal        Economic
        Analysis        Analysis        Analysis
             │              │              │
             └──────────────┼──────────────┘
                            ▼
                   RELATIONSHIP GRAPH
                            │
                            ▼
                    VALIDATION ENGINE
                            │
                            ▼
                  RELATIONSHIP REPORT
```

The architecture is intentionally modular so that data acquisition, statistical analysis, economic interpretation, and validation can evolve independently.

---

# 4. Core Components

## 4.1 Data Foundation

The data foundation provides the raw and normalized observations required by the analytical system.

Initial data categories:

### Market data

- adjusted prices
- closing prices
- returns
- trading volume
- market indices

Initial provider:

- `yfinance`

The provider should eventually be abstracted behind a data-provider interface so INTERIS is not permanently coupled to a single source.

### Fundamental data

Future sources may include:

- revenue
- earnings
- margins
- assets
- liabilities
- capital expenditure
- debt
- cash flow
- segment information

### Macro data

Potential future variables:

- interest rates
- inflation
- exchange rates
- commodity prices
- GDP
- credit conditions
- volatility indices

---

# 5. Knowledge Layer

Statistical market data alone cannot fully establish economic interdependency.

The knowledge layer will eventually capture relationships derived from:

- company disclosures
- annual reports
- financial filings
- business descriptions
- supply-chain information
- industry relationships
- textual evidence

Examples:

```text
Supplier → Customer
Commodity → Company
Company → Commodity
Company → Competitor
Macro Variable → Sector
```

The knowledge layer is initially planned rather than implemented.

---

# 6. Domain Models

## 6.1 Asset

An `Asset` represents a financial entity that INTERIS can analyze.

Example:

```python
Asset(
    ticker="TCS",
    name="Tata Consultancy Services",
    exchange="NSE",
    asset_type="equity",
    currency="INR"
)
```

Current attributes include:

- ticker
- name
- exchange
- asset type
- analysis date range
- currency

---

## 6.2 Relationship

A `Relationship` represents a discovered relationship between two assets.

Example:

```python
Relationship(
    source="TCS",
    target="INFY",
    relationship_type="market",
    direction="bidirectional",
    evidence={
        "pearson": 0.82,
        "spearman": 0.79,
        "cointegration": True
    },
    confidence=0.76
)
```

The relationship object stores evidence rather than enforcing a premature interpretation.

---

# 7. Relationship Types

INTERIS is designed to support multiple classes of relationships.

## 7.1 Business Dependency

Examples:

```text
Supplier → Customer
Distributor → Manufacturer
Competitor ↔ Competitor
```

---

## 7.2 Input Dependency

A company depends on an external input.

Example:

```text
Crude Oil → Refining Company
```

---

## 7.3 Output Dependency

A company's output influences another economic variable.

Example:

```text
Mining Company → Commodity Supply
```

---

## 7.4 Fundamental Dependency

Relationships between financial statement variables.

Examples:

```text
Revenue A → Revenue B
Capex A → Order Book B
Credit Growth → Bank Earnings
```

---

## 7.5 Market Dependency

Relationships observed in market data.

Examples:

```text
Return A ↔ Return B
Volatility A ↔ Volatility B
```

---

## 7.6 Temporal Dependency

A relationship where one variable may contain information about another at a later point in time.

```text
A(t) → B(t + k)
```

The system should explicitly measure lag rather than assuming contemporaneous relationships.

---

## 7.7 Regime Dependency

A relationship may behave differently under different market conditions.

Potential regimes include:

- bull markets
- bear markets
- high-volatility periods
- low-volatility periods
- inflationary periods
- recessionary periods
- commodity shocks
- interest-rate regimes

---

## 7.8 Stability

A relationship should be evaluated through time.

INTERIS should eventually identify:

- persistent relationships
- weakening relationships
- strengthening relationships
- structural breaks
- regime-dependent relationships

---

# 8. Analysis Layer

The analysis layer contains independent analytical modules.

Initial modules:

```text
analysis/
├── correlation.py
├── lead_lag.py
├── cointegration.py
├── granger.py
└── stability.py
```

Each module should perform one analytical responsibility.

The modules should **not** contain orchestration logic.

For example:

```text
correlation.py
    → correlation calculations

lead_lag.py
    → lead/lag analysis

cointegration.py
    → cointegration testing

granger.py
    → Granger causality testing

stability.py
    → rolling/stability analysis
```

---

# 9. Relationship Engine

The Relationship Engine will eventually orchestrate the analytical modules.

Conceptually:

```text
Asset A
   +
Asset B
   ↓
Market Data
   ↓
Data Cleaning
   ↓
Return Construction
   ↓
Correlation
   ↓
Lead/Lag
   ↓
Cointegration
   ↓
Granger
   ↓
Stability
   ↓
Relationship
```

The engine should coordinate analysis rather than reimplement individual statistical methods.

Planned location:

```text
src/interis/analysis/relationship_engine.py
```

---

# 10. Evidence Model

INTERIS should preserve raw evidence.

A future relationship analysis may produce:

```text
Statistical Evidence
─────────────────────
Pearson                  0.82
Spearman                 0.79
Cointegration            YES

Temporal Evidence
──────────────────
Best lag                 +20 days
Granger A → B            YES
Granger B → A            NO

Stability Evidence
───────────────────
Rolling correlation      0.71
Parameter stability      0.76
Structural break         NO
```

This evidence should remain accessible to downstream systems.

INTERIS should avoid reducing all evidence into one number too early.

---

# 11. Relationship Graph

The relationship graph is a central component of the eventual system.

Conceptually:

```text
             TCS
            /   \
           /     \
        INFY     HCLTECH
          \       /
           \     /
           WIPRO
```

Each edge represents a relationship.

A relationship edge may contain:

```json
{
  "source": "A",
  "target": "B",
  "relationship_type": "fundamental",
  "direction": "A_to_B",
  "strength": 0.72,
  "lag": "2 quarters",
  "stability": 0.81,
  "regime_dependence": 0.34,
  "confidence": 0.76,
  "evidence": []
}
```

The exact graph representation is subject to future implementation decisions.

---

# 12. Validation

INTERIS must distinguish between relationships that appear statistically strong and relationships that are genuinely meaningful.

Validation should eventually consider:

### Statistical validity

Does the relationship survive appropriate statistical testing?

### Temporal validity

Does the relationship persist across time?

### Economic validity

Is there a plausible economic mechanism?

### Regime validity

Does the relationship survive changes in market regime?

### Out-of-sample validity

Does the relationship remain observable outside the period used to discover it?

---

# 13. Initial Experimental Universe

The first experiments should use a small controlled universe rather than the entire market.

Initial target:

```text
50–100 liquid Indian equities
```

For 100 equities:

```text
100 × 99 / 2 = 4,950
```

possible unique pairs.

Before large-scale discovery, INTERIS should be tested on known and deliberately uncertain relationships.

Example validation set:

```text
Known / likely:
TCS ↔ INFY

Weak / uncertain:
TCS ↔ HDFCBANK

Likely unrelated:
TCS ↔ ASIANPAINT
```

The purpose is not to prove these relationships beforehand.

The purpose is to determine whether INTERIS can produce sensible differentiation.

---

# 14. Baseline

The initial baseline should be simple correlation ranking.

```text
Baseline
    ↓
Correlation ranking

INTERIS
    ↓
Correlation
+ Lead/Lag
+ Cointegration
+ Granger
+ Stability
+ Economic evidence
```

A useful early benchmark is:

> Among the strongest relationships identified by INTERIS, what percentage can be independently supported as economically meaningful?

Profitability is not the first benchmark.

---

# 15. Research Evaluation

The core research question is:

> Can economically informed interdependency discovery identify statistically significant and temporally stable relationships between financial assets that are not adequately captured by conventional correlation-based methods?

A secondary question is:

> Do these relationships contain economically useful information for downstream relative-value or portfolio applications?

These questions should be evaluated using strict historical information sets and out-of-sample procedures.

---

# 16. Bias Controls

Financial research introduces several important sources of bias.

INTERIS should eventually account for:

- look-ahead bias
- survivorship bias
- selection bias
- data leakage
- multiple-testing problems
- structural breaks
- changing asset universes
- timestamp inconsistencies

Historical analysis must use information that would actually have been available at the relevant point in time.

---

# 17. Relationship Discovery vs Trading

INTERIS is intentionally separated from trading systems.

```text
INTERIS
   │
   │ discovers economic structure
   ▼
Relationship Intelligence
   │
   │ optional downstream consumer
   ▼
Portfolio / Forecasting / Trading Systems
```

INTERIS should not assume that a strong relationship is automatically profitable.

The distinction is:

```text
Relationship
     ≠
Prediction
     ≠
Trading Signal
     ≠
Profitability
```

---

# 18. Future Integration with ATLAS

ATLAS is a separate system focused on EA/RL-based market forecasting.

INTERIS may eventually provide ATLAS with structured relationship features such as:

```text
dependency_strength
relationship_type
lead_lag
stability
regime_dependence
```

Potential future experiment:

```text
ATLAS-0
RL + conventional market features

vs.

ATLAS-1
RL + conventional features + INTERIS features
```

The objective would be to determine whether explicit economic interdependency information improves forecasting or decision quality.

This integration is **not part of the current INTERIS implementation**.

---

# 19. Current Project Structure

Current architecture:

```text
INTERIS/
│
├── config/
│
├── docs/
│   └── architecture.md
│
├── src/
│   └── interis/
│       ├── __init__.py
│       │
│       ├── analysis/
│       │
│       ├── data/
│       │
│       ├── graph/
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   ├── asset.py
│       │   └── relationship.py
│       │
│       ├── reportings/
│       │
│       └── cli.py
│
├── test/
│   ├── test_asset.py
│   └── test_relationship.py
│
├── pyproject.toml
│
└── README.md
```

---

# 20. Implementation Status

### Completed

- [x] Python package structure
- [x] `src/interis` package configuration
- [x] `Asset` domain model
- [x] `Relationship` domain model
- [x] Unit tests for domain models
- [x] Editable package installation
- [x] Initial test suite

### In progress

- [ ] Market data layer
- [ ] Data normalization
- [ ] Correlation analysis
- [ ] Lead/lag analysis
- [ ] Cointegration analysis
- [ ] Granger causality analysis
- [ ] Stability analysis
- [ ] Relationship Engine
- [ ] Relationship reporting

### Future

- [ ] Fundamental data layer
- [ ] Business relationship extraction
- [ ] Filing/NLP evidence
- [ ] Relationship graph
- [ ] Regime analysis
- [ ] Large-scale pair discovery
- [ ] Out-of-sample validation
- [ ] ATLAS integration

---

# 21. Development Strategy

INTERIS will be developed incrementally.

Each component should follow:

```text
Design
  ↓
Implementation
  ↓
Unit Tests
  ↓
Integration Test
  ↓
Real-world Experiment
  ↓
Commit
```

The project should avoid building large amounts of functionality before validating the underlying abstractions.

The first objective is a reliable **pair analyzer**.

Once the pair analyzer is validated, the system can scale from:

```text
1 pair
  ↓
10 pairs
  ↓
100 pairs
  ↓
4,950 pairs
  ↓
Market-wide relationship graph
```

---

# 22. Immediate Next Step

The next implementation milestone is the market data layer:

```text
src/interis/data/market.py
```

Its initial responsibility is to retrieve and normalize historical market data for individual assets and asset pairs.

The analytical layer will consume this normalized data.

The first end-to-end experiment will eventually be:

```text
TCS ↔ INFY
```

with the objective of producing a complete evidence profile for the relationship.