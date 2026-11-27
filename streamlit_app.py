"""
GameTheoryX – Interactive Strategic Game & Decision Simulator
Streamlit web application built on top of Game_Theory_Simulator engine.
"""

import sys
import os
import random

import streamlit as st
import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Ensure the repo root is on the import path so game_theory_core is found
# regardless of how streamlit is launched.
# ---------------------------------------------------------------------------
_REPO_DIR = os.path.dirname(os.path.abspath(__file__))
if _REPO_DIR not in sys.path:
    sys.path.insert(0, _REPO_DIR)

from game_theory_core import NormalFormGame  # noqa: E402

# ===================================================================
# PAGE CONFIG
# ===================================================================
st.set_page_config(
    page_title="GameTheoryX",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ===================================================================
# CUSTOM CSS – keep it minimal; just enough for card-like containers
# ===================================================================
st.markdown(
    """
    <style>
    /* ---- Layout ---- */
    .block-container {padding-top: 1.5rem;}

    /* ---- Metric cards: light bg + dark text ---- */
    div[data-testid="stMetric"] {
        background: #f0f2f6;
        border-radius: 8px;
        padding: 12px 16px;
        border: 1px solid #d1d5db;
    }
    /* Metric LABEL (the small text above the value) */
    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] {
        color: #374151 !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] p,
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] span,
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] div {
        color: #374151 !important;
        opacity: 1 !important;
    }
    /* Metric VALUE (the big number/text) */
    div[data-testid="stMetric"] [data-testid="stMetricValue"],
    div[data-testid="stMetric"] [data-testid="stMetricValue"] div {
        color: #111827 !important;
        font-weight: 700 !important;
    }
    /* Metric DELTA (the small +/- below value) */
    div[data-testid="stMetric"] [data-testid="stMetricDelta"],
    div[data-testid="stMetric"] [data-testid="stMetricDelta"] div,
    div[data-testid="stMetric"] [data-testid="stMetricDelta"] span,
    div[data-testid="stMetric"] [data-testid="stMetricDelta"] svg {
        color: #1f2937 !important;
        fill: #1f2937 !important;
    }

    /* ---- Sidebar ---- */
    section[data-testid="stSidebar"] {
        background: #1e2130;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] div,
    section[data-testid="stSidebar"] .stMarkdown {
        color: #e5e7eb !important;
    }

    /* ---- Main content text ---- */
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
    .stMarkdown h4, .stMarkdown h5, .stMarkdown h6 {
        color: inherit;
    }
    .stMarkdown p, .stMarkdown li, .stMarkdown span {
        color: inherit;
    }

    /* ---- Tables (payoff matrix) ---- */
    div[data-testid="stTable"] th {
        background: #374151 !important;
        color: #f9fafb !important;
        font-weight: 700 !important;
    }
    div[data-testid="stTable"] td {
        background: #f9fafb !important;
        color: #111827 !important;
    }

    /* ---- Dataframes ---- */
    .stDataFrame [data-testid="StyledLinkIconContainer"] {
        color: inherit !important;
    }

    /* ---- Expander headers ---- */
    details summary span {
        color: inherit !important;
        font-weight: 600 !important;
    }

    /* ---- Bordered containers (game cards) ---- */
    div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #4b5563 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ===================================================================
# GAME DEFINITIONS  –  reusing the exact payoff matrices from the repo
# ===================================================================

def _make_prisoners_dilemma() -> NormalFormGame:
    """Prisoner's Dilemma – same payoffs as Interactive_CL.py"""
    A = np.array([[-1, -4], [0, -3]])
    B = np.array([[-1, 0], [-4, -3]])
    labels = (["Cooperate", "Defect"], ["Cooperate", "Defect"])
    return NormalFormGame(A, B, labels, "Prisoner's Dilemma")


def _make_matching_pennies() -> NormalFormGame:
    """Matching Pennies – same payoffs as Interactive_CL.py"""
    A = np.array([[1, -1], [-1, 1]])
    B = -A
    labels = (["Heads", "Tails"], ["Heads", "Tails"])
    return NormalFormGame(A, B, labels, "Matching Pennies")


def _make_battle_of_sexes() -> NormalFormGame:
    """Battle of the Sexes – same payoffs as Interactive_CL.py"""
    A = np.array([[2, 0], [0, 1]])
    B = np.array([[1, 0], [0, 2]])
    labels = (["Opera", "Football"], ["Opera", "Football"])
    return NormalFormGame(A, B, labels, "Battle of the Sexes")


def _make_rock_paper_scissors() -> NormalFormGame:
    """Rock-Paper-Scissors – standard zero-sum 3×3 game.
    Not in the original repo code, but uses the same NormalFormGame class."""
    A = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])
    B = -A
    labels = (["Rock", "Paper", "Scissors"], ["Rock", "Paper", "Scissors"])
    return NormalFormGame(A, B, labels, "Rock-Paper-Scissors")


# Catalogue used throughout the app.
GAME_CATALOGUE = {
    "prisoners_dilemma": {
        "name": "Prisoner's Dilemma",
        "icon": "🔒",
        "concept": "Dominant Strategy & Nash Equilibrium",
        "description": "Two suspects must independently choose to cooperate or defect. "
                       "Individual rationality leads to a collectively worse outcome.",
        "make": _make_prisoners_dilemma,
    },
    "matching_pennies": {
        "name": "Matching Pennies",
        "icon": "🪙",
        "concept": "Zero-Sum Game & Mixed Strategy NE",
        "description": "A zero-sum game with no pure Nash equilibrium. "
                       "The only equilibrium is in mixed strategies (50-50).",
        "make": _make_matching_pennies,
    },
    "battle_of_sexes": {
        "name": "Battle of the Sexes",
        "icon": "💑",
        "concept": "Coordination & Multiple Equilibria",
        "description": "Two players want to coordinate but prefer different outcomes. "
                       "Has two pure and one mixed Nash equilibrium.",
        "make": _make_battle_of_sexes,
    },
    "rock_paper_scissors": {
        "name": "Rock-Paper-Scissors",
        "icon": "✊",
        "concept": "Cyclic Dominance & Mixed Strategy",
        "description": "Classic cyclic game where each strategy beats exactly one other. "
                       "Only mixed strategy Nash equilibrium exists (⅓, ⅓, ⅓).",
        "make": _make_rock_paper_scissors,
    },
}

# ===================================================================
# SESSION-STATE HELPERS
# ===================================================================

def _init_state():
    """Ensure all required session-state keys exist."""
    defaults = {
        "page": "home",
        "selected_game_key": None,
        "game_mode": None,         # "human_vs_ai" | "ai_vs_ai"
        "rounds_to_play": 5,
        # per-round results  (list of dicts)
        "round_results": [],
        # AI vs AI strategy selections
        "ai1_strategy_type": "Random",
        "ai2_strategy_type": "Random",
        # Latest completed simulation snapshot for Results page
        "last_simulation": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

_init_state()


def _navigate(page: str):
    st.session_state["page"] = page


def _select_game(key: str):
    st.session_state["selected_game_key"] = key
    st.session_state["round_results"] = []
    st.session_state["game_mode"] = None
    _navigate("how_to_play")


def _reset_game():
    st.session_state["round_results"] = []


def _get_game() -> NormalFormGame | None:
    key = st.session_state.get("selected_game_key")
    if key and key in GAME_CATALOGUE:
        return GAME_CATALOGUE[key]["make"]()
    return None

# ===================================================================
# AI STRATEGY HELPERS
# ===================================================================

def _ai_random(game: NormalFormGame, player: int, _history=None):
    """Pick a uniformly random pure strategy."""
    n = game.m if player == 0 else game.n
    return random.randint(0, n - 1)


def _ai_tit_for_tat(game: NormalFormGame, player: int, history: list):
    """Tit-for-Tat: cooperate first, then mirror opponent's last move.
    Falls back to random when the game has >2 strategies."""
    n = game.m if player == 0 else game.n
    if n != 2 or not history:
        return random.randint(0, n - 1)
    # Mirror opponent's last choice
    opp_key = "p2_idx" if player == 0 else "p1_idx"
    return history[-1][opp_key]


def _ai_best_response_pure(game: NormalFormGame, player: int, history: list):
    """Best-Response to opponent's empirical frequency so far.
    Uses the engine's best_response() method."""
    opp_n = game.n if player == 0 else game.m
    if not history:
        return random.randint(0, (game.m if player == 0 else game.n) - 1)
    # Build empirical distribution of opponent
    opp_key = "p2_idx" if player == 0 else "p1_idx"
    counts = np.zeros(opp_n)
    for r in history:
        counts[r[opp_key]] += 1
    freq = counts / counts.sum()
    brs = game.best_response(player, freq)
    return random.choice(brs)


AI_STRATEGIES = {
    "Random": _ai_random,
    "Tit-for-Tat": _ai_tit_for_tat,
    "Best Response": _ai_best_response_pure,
}

# ===================================================================
# PAYOFF MATRIX DISPLAY  (reuses game.A, game.B directly)
# ===================================================================

def _render_payoff_matrix(game: NormalFormGame):
    """Show the payoff matrix as a nicely formatted Streamlit table."""
    rows = []
    for i in range(game.m):
        row = {}
        row["Player 1 \\ Player 2"] = game.labels[0][i]
        for j in range(game.n):
            row[game.labels[1][j]] = f"({game.A[i,j]:.0f} , {game.B[i,j]:.0f})"
        rows.append(row)
    df = pd.DataFrame(rows).set_index("Player 1 \\ Player 2")
    st.table(df)

# ===================================================================
# GAME-THEORY ANALYSIS  (calls real engine methods)
# ===================================================================

def _render_analysis(game: NormalFormGame, simulation_results: list | None = None):
    """Run and display automatic game-theory analysis using the existing engine."""

    st.markdown("---")
    st.header("📐 Game Theory Analysis")
    st.caption("All results below are calculated by the mathematical engine — nothing is hard-coded.")

    # ---- Payoff Matrix ----
    with st.expander("📋 Payoff Matrix", expanded=True):
        _render_payoff_matrix(game)

    # ---- Pure Nash Equilibria ----
    with st.expander("⚖️ Pure Strategy Nash Equilibria", expanded=True):
        try:
            pure_ne = game.pure_nash_equilibria()
            if pure_ne:
                for i, j in pure_ne:
                    st.markdown(
                        f"- **({game.labels[0][i]}, {game.labels[1][j]})** → "
                        f"Payoffs ({game.A[i,j]:.2f}, {game.B[i,j]:.2f})"
                    )
            else:
                st.info("No pure strategy Nash equilibrium exists for this game.")
        except Exception as e:
            st.error(f"Could not compute pure NE: {e}")

    # ---- Mixed Nash Equilibria ----
    with st.expander("🎲 Mixed Strategy Nash Equilibria", expanded=True):
        try:
            mixed_ne = game.support_enumeration_mixed_nash()
            if mixed_ne:
                for idx, (sig0, sig1) in enumerate(mixed_ne, 1):
                    st.markdown(f"**Equilibrium {idx}:**")
                    p0_dict = {game.labels[0][k]: round(float(v), 4) for k, v in enumerate(sig0) if v > 1e-6}
                    p1_dict = {game.labels[1][k]: round(float(v), 4) for k, v in enumerate(sig1) if v > 1e-6}
                    c1, c2 = st.columns(2)
                    c1.write(f"Player 1: {p0_dict}")
                    c2.write(f"Player 2: {p1_dict}")
                    u0, u1 = game.expected_payoffs(sig0, sig1)
                    st.write(f"Expected payoffs: ({u0:.4f}, {u1:.4f})")
            else:
                st.info("No additional mixed Nash equilibria found beyond pure strategies.")
        except Exception as e:
            st.error(f"Could not compute mixed NE: {e}")

    # ---- Best Responses ----
    with st.expander("🎯 Best Responses to Pure Strategies", expanded=False):
        try:
            st.markdown("**Player 1's Best Responses:**")
            for j in range(game.n):
                opp = [1 if k == j else 0 for k in range(game.n)]
                brs = game.best_response(0, opp)
                br_labels = [game.labels[0][i] for i in brs]
                st.write(f"vs *{game.labels[1][j]}*  →  {', '.join(br_labels)}")

            st.markdown("**Player 2's Best Responses:**")
            for i in range(game.m):
                opp = [1 if k == i else 0 for k in range(game.m)]
                brs = game.best_response(1, opp)
                br_labels = [game.labels[1][j] for j in brs]
                st.write(f"vs *{game.labels[0][i]}*  →  {', '.join(br_labels)}")
        except Exception as e:
            st.error(f"Could not compute best responses: {e}")

    # ---- Dominated Strategies ----
    with st.expander("🚫 Dominated Strategies", expanded=False):
        try:
            dom0_s = game.strictly_dominated_pure(0)
            dom1_s = game.strictly_dominated_pure(1)
            dom0_w = game.weakly_dominated_pure(0)
            dom1_w = game.weakly_dominated_pure(1)

            has_any = False
            if dom0_s:
                st.write(f"Player 1 strictly dominated: {[game.labels[0][i] for i in dom0_s]}")
                has_any = True
            if dom1_s:
                st.write(f"Player 2 strictly dominated: {[game.labels[1][j] for j in dom1_s]}")
                has_any = True
            if dom0_w:
                st.write(f"Player 1 weakly dominated: {[game.labels[0][i] for i in dom0_w]}")
                has_any = True
            if dom1_w:
                st.write(f"Player 2 weakly dominated: {[game.labels[1][j] for j in dom1_w]}")
                has_any = True
            if not has_any:
                st.info("No dominated strategies found.")
        except Exception as e:
            st.error(f"Could not compute dominated strategies: {e}")

    # ---- Rationalizable Strategies ----
    with st.expander("🧠 Rationalizable Strategies", expanded=False):
        try:
            rat0, rat1 = game.rationalizable_strategies()
            st.write(f"Player 1: {[game.labels[0][i] for i in rat0]}")
            st.write(f"Player 2: {[game.labels[1][j] for j in rat1]}")
        except Exception as e:
            st.error(f"Could not compute rationalizable strategies: {e}")

    # ---- Simulation vs Equilibrium Comparison ----
    if simulation_results:
        with st.expander("🔄 Simulation vs Mathematical Equilibrium", expanded=True):
            try:
                pure_ne = game.pure_nash_equilibria()
                if pure_ne:
                    ne_labels = [f"({game.labels[0][i]}, {game.labels[1][j]})" for i, j in pure_ne]
                    st.markdown(f"**Mathematical Nash Equilibrium:** {', '.join(ne_labels)}")
                else:
                    st.markdown("**Mathematical Nash Equilibrium:** None in pure strategies")

                # Most frequent simulation outcome
                from collections import Counter
                outcomes = [(r["p1_strategy"], r["p2_strategy"]) for r in simulation_results]
                most_common = Counter(outcomes).most_common(1)[0]
                st.markdown(
                    f"**Most Frequent Simulation Outcome:** "
                    f"({most_common[0][0]}, {most_common[0][1]}) — "
                    f"{most_common[1]}/{len(simulation_results)} rounds"
                )
            except Exception:
                pass


# ===================================================================
# PAGES
# ===================================================================

def page_home():
    st.markdown("# 🎮 GameTheoryX")
    st.markdown("### Interactive Strategic Game & Decision Simulator")
    st.markdown("---")

    st.markdown(
        "Welcome! **GameTheoryX** lets you play classic strategic games, "
        "simulate AI matchups, and explore the mathematics of Game Theory — "
        "all from your browser."
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("#### 🎯 Play Games")
        st.markdown("Choose from 4 classic games and compete against the AI or watch two AIs battle it out.")
    with col2:
        st.markdown("#### 📐 Learn Theory")
        st.markdown("Every game comes with automatic Nash Equilibrium, Best Response, and Dominance analysis.")
    with col3:
        st.markdown("#### 📊 Track Results")
        st.markdown("See round-by-round scores, win rates, and compare your play to the mathematical equilibrium.")

    st.markdown("---")
    if st.button("🎮 Start Playing", type="primary", use_container_width=True):
        _navigate("games")
        st.rerun()


def page_games():
    st.markdown("# 🎮 Select a Game")
    st.markdown("Choose a game to learn about, play, and analyse.")
    st.markdown("---")

    cols = st.columns(2)
    for idx, (key, info) in enumerate(GAME_CATALOGUE.items()):
        with cols[idx % 2]:
            with st.container(border=True):
                st.subheader(f"{info['icon']} {info['name']}")
                st.caption(f"**Concept:** {info['concept']}")
                st.write(info["description"])
                if st.button("▶ Play", key=f"play_{key}", use_container_width=True):
                    _select_game(key)
                    st.rerun()


def page_how_to_play():
    key = st.session_state["selected_game_key"]
    info = GAME_CATALOGUE[key]
    game = info["make"]()

    st.markdown(f"# {info['icon']} {info['name']}")
    st.markdown(f"**Game Theory Concept:** {info['concept']}")
    st.markdown("---")

    # Objective & strategies
    st.subheader("📖 How to Play")
    st.write(info["description"])

    st.markdown("**Players:** Player 1 and Player 2")
    st.markdown(f"**Player 1 strategies:** {', '.join(game.labels[0])}")
    st.markdown(f"**Player 2 strategies:** {', '.join(game.labels[1])}")

    st.subheader("📋 Payoff Matrix")
    st.caption("Each cell shows (Player 1 payoff, Player 2 payoff).")
    _render_payoff_matrix(game)

    st.markdown("---")
    st.subheader("Choose Game Mode")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("👤 Human vs AI", use_container_width=True, type="primary"):
            st.session_state["game_mode"] = "human_vs_ai"
            st.session_state["round_results"] = []
            _navigate("play")
            st.rerun()
    with c2:
        if st.button("🤖 AI vs AI", use_container_width=True):
            st.session_state["game_mode"] = "ai_vs_ai"
            st.session_state["round_results"] = []
            _navigate("play")
            st.rerun()

    st.markdown("---")
    if st.button("⬅ Back to Games"):
        _navigate("games")
        st.rerun()


# ------------------------------------------------------------------
#  PLAY PAGE
# ------------------------------------------------------------------

def _determine_winner(p1_payoff: float, p2_payoff: float) -> str:
    if p1_payoff > p2_payoff:
        return "Player 1"
    elif p2_payoff > p1_payoff:
        return "Player 2"
    return "Draw"


def _aggregate_stats(results: list) -> dict:
    if not results:
        return {}
    p1_total = sum(r["p1_payoff"] for r in results)
    p2_total = sum(r["p2_payoff"] for r in results)
    n = len(results)
    p1_wins = sum(1 for r in results if r["winner"] == "Player 1")
    p2_wins = sum(1 for r in results if r["winner"] == "Player 2")
    draws = sum(1 for r in results if r["winner"] == "Draw")
    return {
        "rounds": n,
        "p1_total": p1_total,
        "p2_total": p2_total,
        "p1_avg": p1_total / n,
        "p2_avg": p2_total / n,
        "p1_wins": p1_wins,
        "p2_wins": p2_wins,
        "draws": draws,
        "p1_win_rate": p1_wins / n * 100,
        "p2_win_rate": p2_wins / n * 100,
        "overall_winner": "Player 1" if p1_total > p2_total else ("Player 2" if p2_total > p1_total else "Draw"),
    }


def _render_round_result(r: dict, round_num: int):
    """Show a single round result."""
    winner_emoji = {"Player 1": "🟢", "Player 2": "🔴", "Draw": "🟡"}.get(r["winner"], "")
    st.markdown(f"**Round {round_num}** — {winner_emoji} {r['winner']}")
    c1, c2, c3 = st.columns(3)
    c1.metric("Player 1", r["p1_strategy"], f"{r['p1_payoff']:+.0f}")
    c2.metric("Player 2", r["p2_strategy"], f"{r['p2_payoff']:+.0f}")
    c3.metric("Winner", r["winner"])


def _render_aggregate(stats: dict):
    """Render aggregate stats and chart."""
    st.subheader("📊 Scoreboard")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Rounds", stats["rounds"])
    c2.metric("Overall Winner", stats["overall_winner"])
    c3.metric("P1 Win Rate", f"{stats['p1_win_rate']:.0f}%")
    c4.metric("P2 Win Rate", f"{stats['p2_win_rate']:.0f}%")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("P1 Total Score", f"{stats['p1_total']:.1f}")
    c2.metric("P2 Total Score", f"{stats['p2_total']:.1f}")
    c3.metric("P1 Avg Payoff", f"{stats['p1_avg']:.2f}")
    c4.metric("P2 Avg Payoff", f"{stats['p2_avg']:.2f}")

    # Bar chart
    chart_df = pd.DataFrame({
        "Metric": ["Wins", "Wins", "Draws", "Draws", "Total Score", "Total Score"],
        "Player": ["Player 1", "Player 2", "Player 1", "Player 2", "Player 1", "Player 2"],
        "Value": [stats["p1_wins"], stats["p2_wins"], stats["draws"], stats["draws"],
                  stats["p1_total"], stats["p2_total"]],
    })
    # Simple grouped chart
    score_df = pd.DataFrame({
        "Player 1": [stats["p1_wins"], stats["draws"], stats["p1_total"]],
        "Player 2": [stats["p2_wins"], stats["draws"], stats["p2_total"]],
    }, index=["Wins", "Draws", "Total Score"])
    st.bar_chart(score_df)


def page_play():
    key = st.session_state["selected_game_key"]
    if key is None:
        _navigate("games")
        st.rerun()
        return

    info = GAME_CATALOGUE[key]
    game = info["make"]()
    mode = st.session_state["game_mode"]

    st.markdown(f"# {info['icon']} {info['name']}")

    if mode == "human_vs_ai":
        _play_human_vs_ai(game, info)
    elif mode == "ai_vs_ai":
        _play_ai_vs_ai(game, info)
    else:
        st.warning("No mode selected.")
        if st.button("⬅ Back"):
            _navigate("how_to_play")
            st.rerun()


def _play_human_vs_ai(game: NormalFormGame, info: dict):
    st.markdown("### 👤 Human vs 🤖 AI")
    st.caption("You are **Player 1**. The AI is **Player 2**.")
    st.markdown("---")

    # Strategy selection
    st.subheader("Choose Your Strategy")
    user_choice = st.radio(
        "Your move:",
        game.labels[0],
        horizontal=True,
        key="human_move",
    )

    col_play, col_reset, col_back = st.columns([2, 1, 1])
    play_pressed = col_play.button("⚡ Play Round", type="primary", use_container_width=True)
    reset_pressed = col_reset.button("🔄 Reset Game", use_container_width=True)
    back_pressed = col_back.button("⬅ Back", use_container_width=True)

    if back_pressed:
        _navigate("how_to_play")
        st.rerun()
    if reset_pressed:
        _reset_game()
        st.rerun()

    if play_pressed:
        p1_idx = game.labels[0].index(user_choice)
        p2_idx = _ai_random(game, 1)
        p1_payoff = float(game.A[p1_idx, p2_idx])
        p2_payoff = float(game.B[p1_idx, p2_idx])
        winner = _determine_winner(p1_payoff, p2_payoff)
        result = {
            "p1_strategy": game.labels[0][p1_idx],
            "p2_strategy": game.labels[1][p2_idx],
            "p1_idx": p1_idx,
            "p2_idx": p2_idx,
            "p1_payoff": p1_payoff,
            "p2_payoff": p2_payoff,
            "winner": winner,
        }
        st.session_state["round_results"].append(result)

    # Show results
    results = st.session_state["round_results"]
    if results:
        st.markdown("---")
        # Show latest round
        _render_round_result(results[-1], len(results))

        # Show running totals
        if len(results) > 1:
            stats = _aggregate_stats(results)
            _render_aggregate(stats)

        # Round history table
        with st.expander("📜 Round History", expanded=False):
            hist_df = pd.DataFrame([{
                "Round": i + 1,
                "Player 1": r["p1_strategy"],
                "Player 2 (AI)": r["p2_strategy"],
                "P1 Payoff": r["p1_payoff"],
                "P2 Payoff": r["p2_payoff"],
                "Winner": r["winner"],
            } for i, r in enumerate(results)])
            st.dataframe(hist_df, use_container_width=True, hide_index=True)

        # Finish & Analyse
        st.markdown("---")
        if st.button("📐 Finish & Show Analysis", type="primary", use_container_width=True):
            stats = _aggregate_stats(results)
            st.session_state["last_simulation"] = {
                "game_key": st.session_state["selected_game_key"],
                "game_name": info["name"],
                "mode": "Human vs AI",
                "results": list(results),
                "stats": stats,
            }
            _navigate("results")
            st.rerun()


def _play_ai_vs_ai(game: NormalFormGame, info: dict):
    st.markdown("### 🤖 AI vs 🤖 AI")
    st.markdown("---")

    c1, c2 = st.columns(2)
    with c1:
        ai1_type = st.selectbox("AI Player 1 Strategy", list(AI_STRATEGIES.keys()), key="ai1_sel")
    with c2:
        ai2_type = st.selectbox("AI Player 2 Strategy", list(AI_STRATEGIES.keys()), key="ai2_sel")

    num_rounds = st.select_slider("Number of Rounds", options=[5, 10, 25], value=5, key="num_rounds_slider")

    col_sim, col_reset, col_back = st.columns([2, 1, 1])
    simulate_pressed = col_sim.button("🚀 Run Simulation", type="primary", use_container_width=True)
    reset_pressed = col_reset.button("🔄 Reset", use_container_width=True)
    back_pressed = col_back.button("⬅ Back", use_container_width=True)

    if back_pressed:
        _navigate("how_to_play")
        st.rerun()
    if reset_pressed:
        _reset_game()
        st.rerun()

    if simulate_pressed:
        ai1_fn = AI_STRATEGIES[ai1_type]
        ai2_fn = AI_STRATEGIES[ai2_type]
        results = []
        for _ in range(num_rounds):
            p1_idx = ai1_fn(game, 0, results)
            p2_idx = ai2_fn(game, 1, results)
            p1_payoff = float(game.A[p1_idx, p2_idx])
            p2_payoff = float(game.B[p1_idx, p2_idx])
            winner = _determine_winner(p1_payoff, p2_payoff)
            results.append({
                "p1_strategy": game.labels[0][p1_idx],
                "p2_strategy": game.labels[1][p2_idx],
                "p1_idx": p1_idx,
                "p2_idx": p2_idx,
                "p1_payoff": p1_payoff,
                "p2_payoff": p2_payoff,
                "winner": winner,
            })
        st.session_state["round_results"] = results

    # Display results
    results = st.session_state["round_results"]
    if results:
        st.markdown("---")
        st.subheader("Round-by-Round Results")
        hist_df = pd.DataFrame([{
            "Round": i + 1,
            "AI 1 Strategy": r["p1_strategy"],
            "AI 2 Strategy": r["p2_strategy"],
            "AI 1 Payoff": r["p1_payoff"],
            "AI 2 Payoff": r["p2_payoff"],
            "Winner": r["winner"],
        } for i, r in enumerate(results)])
        st.dataframe(hist_df, use_container_width=True, hide_index=True)

        stats = _aggregate_stats(results)
        _render_aggregate(stats)

        st.markdown("---")
        if st.button("📐 Finish & Show Analysis", type="primary", use_container_width=True):
            st.session_state["last_simulation"] = {
                "game_key": st.session_state["selected_game_key"],
                "game_name": info["name"],
                "mode": "AI vs AI",
                "results": list(results),
                "stats": stats,
            }
            _navigate("results")
            st.rerun()


# ------------------------------------------------------------------
#  RESULTS PAGE
# ------------------------------------------------------------------

def page_results():
    sim = st.session_state.get("last_simulation")
    if not sim:
        st.info("No simulation results yet. Go play a game first!")
        if st.button("🎮 Go to Games"):
            _navigate("games")
            st.rerun()
        return

    info = GAME_CATALOGUE.get(sim["game_key"], {})
    game = GAME_CATALOGUE[sim["game_key"]]["make"]() if sim["game_key"] in GAME_CATALOGUE else None

    st.markdown("# 📊 Simulation Results")
    st.markdown("---")

    # Summary metrics
    stats = sim["stats"]
    c1, c2, c3 = st.columns(3)
    c1.metric("Game", sim["game_name"])
    c2.metric("Mode", sim["mode"])
    c3.metric("Rounds", stats["rounds"])

    st.markdown("---")
    _render_aggregate(stats)

    # Round history
    with st.expander("📜 Full Round History"):
        hist_df = pd.DataFrame([{
            "Round": i + 1,
            "Player 1": r["p1_strategy"],
            "Player 2": r["p2_strategy"],
            "P1 Payoff": r["p1_payoff"],
            "P2 Payoff": r["p2_payoff"],
            "Winner": r["winner"],
        } for i, r in enumerate(sim["results"])])
        st.dataframe(hist_df, use_container_width=True, hide_index=True)

    # Game theory analysis
    if game:
        _render_analysis(game, sim["results"])

    # Navigation buttons
    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🔄 Play Again", use_container_width=True, type="primary"):
            _reset_game()
            _navigate("play")
            st.rerun()
    with c2:
        if st.button("🎮 Choose Another Game", use_container_width=True):
            _navigate("games")
            st.rerun()


# ===================================================================
# SIDEBAR + ROUTING
# ===================================================================

def _sidebar():
    with st.sidebar:
        st.markdown("## 🎮 GameTheoryX")
        st.caption("Strategic Game & Decision Simulator")
        st.markdown("---")

        if st.button("🏠 Home", use_container_width=True):
            _navigate("home")
            st.rerun()
        if st.button("🎮 Games", use_container_width=True):
            _navigate("games")
            st.rerun()

        # Show Play button only when a game is selected
        if st.session_state.get("selected_game_key"):
            game_name = GAME_CATALOGUE[st.session_state["selected_game_key"]]["name"]
            st.markdown(f"**Selected:** {game_name}")
            if st.button("▶ Play", use_container_width=True):
                _navigate("play")
                st.rerun()

        if st.button("📊 Results", use_container_width=True):
            _navigate("results")
            st.rerun()

        st.markdown("---")
        st.caption("Built for Game Theory coursework")


def main():
    _sidebar()

    page = st.session_state.get("page", "home")

    if page == "home":
        page_home()
    elif page == "games":
        page_games()
    elif page == "how_to_play":
        page_how_to_play()
    elif page == "play":
        page_play()
    elif page == "results":
        page_results()
    else:
        page_home()


if __name__ == "__main__":
    main()
