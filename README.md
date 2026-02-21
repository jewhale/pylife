# PyLife

A Python implementation of **Elementary Cellular Automata** - one-dimensional cellular automaton systems popularized by Stephen Wolfram.

## About

Elementary Cellular Automata are the simplest class of one-dimensional cellular automata. Each cell looks at itself and its two neighbors (left and right) to determine its next state. With 3 cells each having 2 possible states, there are 2³ = 8 possible neighborhood patterns, and each can map to 0 or 1. This gives 2⁸ = 256 possible rules, numbered 0-255.

For example, **Rule 30** produces chaotic, pseudo-random patterns and is famously used by Wolfram|Alpha for random number generation.

## Project Structure

```
src/
├── game.py              # Main simulation loop
├── create_pattern.py    # Converts rule number to 8-bit pattern mapping
├── board_drawer.py      # Creates initial board state with single cell
├── pattern_recognizer.py # Converts cell patterns to binary strings
└── namespace.py         # Visual constants (█ for black, space for white)

examples/
├── rule_30.py           # Run a single rule (Rule 30)
└── all_rules.py         # Cycle through all 255 rules
```

## Usage

Run a specific rule (e.g., Rule 30):

```bash
python examples/rule_30.py
```

Cycle through all 255 rules:

```bash
python examples/all_rules.py
```

## Configuration

In the example scripts, you can adjust:

| Parameter    | Description                                      | Default    |
|--------------|--------------------------------------------------|------------|
| `rule`       | Rule number (0-255)                              | 30         |
| `board_size` | Width of the cellular automaton                  | 170        |
| `nrows`      | Number of generations to simulate                | 87         |
| `row_delay`  | Delay between rows in seconds                    | 0.02       |
| `alignment`  | Starting cell position: `left`, `center`, `right`| `center`   |

## How It Works

1. **Initial State**: A single white cell (space) is placed on a row of black cells (█)
2. **Rule Application**: Each generation, every cell looks at its 3-cell neighborhood
3. **Pattern Matching**: The neighborhood is converted to a binary pattern (e.g., `010`)
4. **State Update**: The rule determines if the cell becomes black (0) or white (1)
5. **Visualization**: Each row is printed to the console, creating a visual pattern

## Dependencies

No external dependencies required - uses only Python standard library (`time`, `math`).

## License

MIT License
