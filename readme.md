# 🎮 GameTheoryX – Project Implementation & Analysis Report

**GameTheoryX** is an interactive Game Theory simulator with a Streamlit web interface and a mathematical game theory backend.

This report documents **strictly what is actually implemented and working** in the application.

---

## 📌 Executive Summary

- **Total Games Implemented in App**: **Exactly 4 games**
  1. **Prisoner's Dilemma**
  2. **Matching Pennies**
  3. **Battle of the Sexes**
  4. **Rock-Paper-Scissors**
- **Architecture**: 2-Tier
  - **Backend (`game_theory_core.py`)**: `NormalFormGame` mathematical engine.
  - **Frontend (`streamlit_app.py`)**: Streamlit web dashboard.
- **Game Modes**:
  1. 👤 **Human vs AI**
  2. 🤖 **AI vs AI** (Rounds: 5, 10, 25)
- **AI Strategy Types**: `Random`, `Tit-for-Tat`, `Best Response`
- **Game Theory Analysis**: Live mathematical calculation of Pure Nash Equilibrium, Mixed Nash Equilibrium, Dominated Strategies, Rationalizable Strategies, and Best Responses.

---

## 🎮 The 4 Implemented Games & Exact Matrices

Every game in the app uses the `NormalFormGame` class.

### 1. Prisoner's Dilemma
* **Concept**: Dominant Strategy & Nash Equilibrium
* **Strategies**: Cooperate, Defect
* **Payoff Matrices**:
  * Player 1 ($A$):
    $$\begin{pmatrix} -1 & -4 \\ 0 & -3 \end{pmatrix}$$
  * Player 2 ($B$):
    $$\begin{pmatrix} -1 & 0 \\ -4 & -3 \end{pmatrix}$$
* **Mathematical Properties**:
  * **Pure Nash Equilibrium**: `(Defect, Defect)` with payoffs `(-3.00, -3.00)`
  * **Strictly Dominated Strategy**: `Cooperate` is strictly dominated for both players
  * **Rationalizable Strategy**: `{Defect}` for both players

---

### 2. Matching Pennies
* **Concept**: Zero-Sum Game & Mixed Strategy Nash Equilibrium
* **Strategies**: Heads, Tails
* **Payoff Matrices**:
  * Player 1 ($A$):
    $$\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$$
  * Player 2 ($B$): $B = -A$ (Zero-sum)
    $$\begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}$$
* **Mathematical Properties**:
  * **Pure Nash Equilibrium**: None
  * **Mixed Nash Equilibrium**: 50% Heads, 50% Tails for both players
  * **Expected Payoff**: `(0.00, 0.00)`
  * **Dominated Strategies**: None

---

### 3. Battle of the Sexes
* **Concept**: Coordination & Multiple Equilibria
* **Strategies**: Opera, Football
* **Payoff Matrices**:
  * Player 1 ($A$):
    $$\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$$
  * Player 2 ($B$):
    $$\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$$
* **Mathematical Properties**:
  * **Pure Nash Equilibria**: 
    1. `(Opera, Opera)` with payoffs `(2.00, 1.00)`
    2. `(Football, Football)` with payoffs `(1.00, 2.00)`
  * **Mixed Nash Equilibrium**: Player 1 plays `[Opera: 0.6667, Football: 0.3333]`, Player 2 plays `[Opera: 0.3333, Football: 0.6667]`
  * **Dominated Strategies**: None

---

### 4. Rock-Paper-Scissors
* **Concept**: Cyclic Dominance & Symmetric Zero-Sum Game
* **Strategies**: Rock, Paper, Scissors
* **Payoff Matrices**:
  * Player 1 ($A$):
    $$\begin{pmatrix} 0 & -1 & 1 \\ 1 & 0 & -1 \\ -1 & 1 & 0 \end{pmatrix}$$
  * Player 2 ($B$): $B = -A$ (Zero-sum)
* **Mathematical Properties**:
  * **Pure Nash Equilibrium**: None
  * **Mixed Nash Equilibrium**: 33.33% Rock, 33.33% Paper, 33.33% Scissors for both players
  * **Expected Payoff**: `(0.00, 0.00)`
  * **Dominated Strategies**: None

---

## 🛠️ Code Architecture & Verification

### 1. Frontend: `streamlit_app.py`
The UI consists of 5 pages wired through `st.session_state`:
- **🏠 Home (`page_home`)**: Project title, introduction, quick action cards.
- **🎮 Games (`page_games`)**: 4 game selection cards with icons, concepts, and descriptions.
- **📖 How to Play (`page_how_to_play`)**: Live payoff table formatted via Pandas/Streamlit, rules, and mode selection buttons.
- **▶ Play (`page_play`)**:
  - **Human vs AI (`_play_human_vs_ai`)**: Radio button selection, payoff evaluation, scoreboard metrics, and round history table.
  - **AI vs AI (`_play_ai_vs_ai`)**: Strategy selection dropdowns, round slider (5, 10, 25 rounds), automated execution, and performance visualization.
- **📊 Results (`page_results`)**: Aggregated scoreboard metrics, win rates, round history, and real-time mathematical game theory analysis.

### 2. Live Engine Methods Called by the App
The Streamlit app calls these exact methods from `game_theory_core.py`:
- `game.pure_nash_equilibria()`: Evaluates pure Nash equilibria.
- `game.support_enumeration_mixed_nash()`: Evaluates mixed Nash equilibria.
- `game.expected_payoffs(sig0, sig1)`: Computes expected utility for mixed strategies.
- `game.best_response(player, opponent_strategy)`: Computes best responses against pure strategies.
- `game.strictly_dominated_pure(player)`: Identifies strictly dominated strategies.
- `game.weakly_dominated_pure(player)`: Identifies weakly dominated strategies.
- `game.rationalizable_strategies()`: Performs iterative elimination to find rationalizable strategies.

### 3. AI Strategies Implemented in the App
- **`Random`**: Picks an action uniformly at random.
- **`Tit-for-Tat`**: Selects cooperating/action 0 first, then mirrors the opponent's previous move.
- **`Best Response`**: Calculates the opponent's empirical move distribution from past rounds and plays the mathematical best response using `game.best_response()`.

---

## 🚀 How to Run in VS Code

### Step 1: Open VS Code Terminal
Ensure your working directory is the project folder:
```powershell
cd C:\Users\YASH\.gemini\antigravity\scratch\Game_Theory_Simulator
```

### Step 2: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 3: Run the Streamlit Application
```powershell
python -m streamlit run streamlit_app.py
```
Open **`http://localhost:8501`** in your browser.

*(Optional)* The original CLI still works independently:
```powershell
python Interactive_CL.py
```

---

## 📊 Summary Comparison of Implemented Games

| Game | Dimensions | Pure NE | Mixed NE | Dominated Strategies |
| :--- | :---: | :---: | :---: | :---: |
| **Prisoner's Dilemma** | $2 \times 2$ | 1 `(Defect, Defect)` | 1 (same as pure) | Cooperate (Strict) |
| **Matching Pennies** | $2 \times 2$ | None | 1 $(0.5, 0.5)$ | None |
| **Battle of the Sexes** | $2 \times 2$ | 2 `(Opera, Opera)`, `(Football, Football)` | 3 (2 pure + 1 mixed) | None |
| **Rock-Paper-Scissors** | $3 \times 3$ | None | 1 $(\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$ | None |
