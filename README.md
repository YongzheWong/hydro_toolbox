# HydroToolbox

A Python toolbox for hydraulic and hydrologic engineering calculations.

## Overview

HydroToolbox is a lightweight Python package developed for studying and solving classical problems in hydraulic engineering and hydrology.

The project focuses on implementing commonly used hydraulic calculations from first principles, including critical depth, normal depth, gradually varied flow profiles, and open-channel flow analysis.

The long-term goal is to build a transparent and educational alternative to black-box hydraulic software while maintaining engineering practicality.

---

## Features

### Open Channel Flow

#### Critical Depth Calculation

- Rectangular channels
- Trapezoidal channels
- Numerical root finding
- Specific energy analysis

#### Normal Depth Calculation

- Manning equation
- Rectangular channels
- Trapezoidal channels
- Iterative numerical solution

#### Gradually Varied Flow (GVF)

- Direct Step Method
- Backwater curve computation
- Water surface profile generation
- Support for prismatic channels

### Planned Features

- Standard Step Method
- Adaptive step size
- Automatic profile classification (M1, M2, M3, S1, S2, S3)
- Hydraulic jump detection
- Water surface profile plotting

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YongzheWong/hydro_toolbox.git
cd hydro_toolbox
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Development Roadmap

### Phase 1

- [x] Critical depth calculation
- [x] Normal depth calculation
- [x] Trapezoidal channel geometry
- [x] Direct Step Method

### Phase 2

- [ ] Water surface profile plotting
- [ ] M1/M2/M3 profile classification
- [ ] S1/S2/S3 profile classification
- [ ] GVF result objects
- [ ] CSV and Excel export

### Phase 3

- [ ] Hydraulic jump analysis
- [ ] Non-prismatic channel support
- [ ] Unsteady flow modules

---

## Motivation

Most hydraulic software provides results but hides the underlying calculations.

HydroToolbox aims to provide:

- Transparent implementations
- Educational value
- Extensible architecture
- Reproducible engineering calculations

Every equation used in the package can be traced directly to classical hydraulic theory and engineering textbooks.

---

## Author

**Yongzhe Wong**

Collage of Hydrology and Water Resources, Hohai University

---

## License

MIT License