"""
generate_figures.py

Generates the four figures used in:
    Fairchild, R. R. L. (2026). Politically Dangerous Minds: A Game-Theoretic
    Analysis of Vygotsky, Luria, and the Socially Mediated Survival of Knowledge.
    Games.

Each figure is saved as a 600 dpi PNG suitable for journal publication.

Figures:
    Figure 1 - Researcher utility function (U_r = αT + βR - γC)
    Figure 2 - State utility function (U_s = δI - εD)
    Figure 3 - Replicator dynamics for theory survival over time
    Figure 4 - Phase diagram of the two-theory replicator equation

Requirements:
    matplotlib >= 3.5
    numpy >= 1.20

Usage:
    python generate_figures.py
    (Saves four PNG files to the current directory.)
"""

import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------------------
# Shared styling so all four figures match
# ---------------------------------------------------------------------------
plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 11,
    'axes.linewidth': 1.0,
    'figure.dpi': 600,
})


# ---------------------------------------------------------------------------
# Figure 1: Researcher utility function
#   U_r = αT + βR - γC
#   Plotted against T for two regimes: liberal (low γ) and authoritarian (high γ)
# ---------------------------------------------------------------------------
def make_figure_1(filename='fig1_researcher_utility.png'):
    fig, ax = plt.subplots(figsize=(6, 4))

    # Parameter values for illustration
    alpha = 1.0
    beta = 1.0
    R = 2.0   # institutional rewards (held constant)
    C = 5.0   # ideological-punishment cost (held constant)

    # Range of empirical truth values
    T = np.linspace(0, 10, 200)

    # Liberal system: low punishment weight
    gamma_low = 0.2
    U_liberal = alpha * T + beta * R - gamma_low * C

    # Authoritarian system: high punishment weight
    gamma_high = 10.0
    U_authoritarian = alpha * T + beta * R - gamma_high * C

    ax.plot(T, U_liberal, 'b-', linewidth=2.2, label=r'Liberal System (Low $\gamma$)')
    ax.plot(T, U_authoritarian, 'r-', linewidth=2.2, label=r'Authoritarian System (High $\gamma$)')
    ax.axhline(y=0, color='gray', linestyle='--', linewidth=0.8)

    ax.set_xlabel(r'Empirical Truth / Scientific Value (T)')
    ax.set_ylabel(r'Total Utility ($U_r$)')
    ax.set_title(r'Researcher Utility ($U_r = \alpha T + \beta R - \gamma C$)')
    ax.legend(loc='center left', fontsize=9, framealpha=0.95)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Saved {filename}')


# ---------------------------------------------------------------------------
# Figure 2: State utility function
#   U_s = δI - εD
#   Plotted against I for three levels of destabilization risk D
# ---------------------------------------------------------------------------
def make_figure_2(filename='fig2_state_utility.png'):
    fig, ax = plt.subplots(figsize=(6, 4))

    # Parameter values for illustration
    delta = 1.5   # weight on ideological stability
    epsilon = 2.0  # weight on destabilization risk

    # Range of ideological stability values
    I = np.linspace(0, 10, 200)

    # Three destabilization risk levels
    for D, color, label in [(1, 'tab:blue', 'Destabilization Risk (D) = 1'),
                            (3, 'tab:orange', 'Destabilization Risk (D) = 3'),
                            (5, 'tab:green', 'Destabilization Risk (D) = 5')]:
        U_s = delta * I - epsilon * D
        ax.plot(I, U_s, color=color, linewidth=2.0, label=label)

    ax.axhline(y=0, color='gray', linestyle='--', linewidth=0.8)

    ax.set_xlabel(r'Ideological Stability (I)')
    ax.set_ylabel(r'State Utility ($U_s$)')
    ax.set_title(r'State Utility ($U_s = \delta I - \varepsilon D$)')
    ax.legend(loc='upper left', fontsize=9, framealpha=0.95)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Saved {filename}')


# ---------------------------------------------------------------------------
# Figure 3: Replicator dynamics for theory survival over time
#   x_dot_i = x_i (π_i - π_bar)
#   Three trajectories: high, average, and low institutional payoff
# ---------------------------------------------------------------------------
def make_figure_3(filename='fig3_evolutionary_selection.png'):
    fig, ax = plt.subplots(figsize=(6, 4))

    # Simulation parameters
    t_end = 10
    n_steps = 500
    dt = t_end / n_steps
    t = np.linspace(0, t_end, n_steps + 1)

    # Three theories with fixed payoffs
    pi_high = 1.5    # above-average payoff
    pi_avg = 1.0     # at-average payoff
    pi_low = 0.5     # below-average payoff

    # Initial shares
    x_high = np.zeros(n_steps + 1)
    x_avg = np.zeros(n_steps + 1)
    x_low = np.zeros(n_steps + 1)

    x_high[0] = 0.10
    x_avg[0] = 0.80
    x_low[0] = 0.10

    # Euler integration of replicator equation
    for k in range(n_steps):
        pi_bar = (x_high[k] * pi_high
                  + x_avg[k] * pi_avg
                  + x_low[k] * pi_low)
        x_high[k + 1] = x_high[k] + dt * x_high[k] * (pi_high - pi_bar)
        x_avg[k + 1] = x_avg[k] + dt * x_avg[k] * (pi_avg - pi_bar)
        x_low[k + 1] = x_low[k] + dt * x_low[k] * (pi_low - pi_bar)

    ax.plot(t, x_high, color='green', linewidth=2.4,
            label=r'High Institutional Payoff ($\pi_i > \bar{\pi}$)')
    ax.plot(t, x_avg, color='gray', linewidth=2.0, linestyle='--',
            label=r'Average Institutional Payoff ($\pi_i$)')
    ax.plot(t, x_low, color='red', linewidth=2.4,
            label=r'Low Institutional Payoff ($\pi_i < \bar{\pi}$)')

    ax.set_xlabel(r'Time (Academic/Political Cycles)')
    ax.set_ylabel(r'Proportion of Institutional Support ($x_i$)')
    ax.set_title(r'Institutional Selection: Theory Survival over Time')
    ax.legend(loc='center left', fontsize=9, framealpha=0.95)
    ax.grid(True, alpha=0.3)
    ax.set_ylim(-0.05, 1.05)

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Saved {filename}')


# ---------------------------------------------------------------------------
# Figure 4: Phase diagram of the two-theory replicator equation
#   ẋ = x (1 - x) (π_V - π_A)
#   Under Stalinist parameters (π_A > π_V), the system has a stable fixed point
#   at x* = 0 (Vygotskian extinction) and an unstable fixed point at x* = 1.
# ---------------------------------------------------------------------------
def make_figure_4(filename='fig4_replicator_phase.png'):
    fig, ax = plt.subplots(figsize=(6.5, 4.2))

    # Set k = π_V - π_A < 0 to model π_A > π_V. Use k = -1 for illustration.
    k = 1.0
    x = np.linspace(0, 1, 400)
    xdot = -k * x * (1 - x)

    # Plot ẋ vs x — the phase function
    ax.plot(x, xdot, 'b-', linewidth=2.2,
            label=r'$\dot{x} = x(1-x)(\pi_V - \pi_A)$')
    ax.axhline(y=0, color='gray', linestyle='--', linewidth=0.8)

    # Mark fixed points: stable (filled green) at x* = 0, unstable (open red) at x* = 1
    ax.plot(0, 0, 'o', color='green', markersize=11,
            markerfacecolor='green', markeredgecolor='green',
            zorder=5, label=r'Stable fixed point ($x^* = 0$)')
    ax.plot(1, 0, 'o', color='red', markersize=11,
            markerfacecolor='white', markeredgecolor='red',
            markeredgewidth=2.2, zorder=5,
            label=r'Unstable fixed point ($x^* = 1$)')

    # Flow arrows indicating leftward motion toward x* = 0
    arrow_y = 0.06
    arrow_positions = [0.15, 0.30, 0.45]
    for xp in arrow_positions:
        ax.annotate('',
                    xy=(xp - 0.06, arrow_y),
                    xytext=(xp + 0.06, arrow_y),
                    arrowprops=dict(arrowstyle='->', color='black', lw=1.6),
                    zorder=4)

    ax.set_xlabel(r'Share of institutions supporting Vygotskian theory ($x$)')
    ax.set_ylabel(r'Rate of change ($\dot{x}$)')
    ax.set_title(r'Replicator Phase Diagram: Two-Theory Selection ($\pi_A > \pi_V$)')

    # Legend in upper-right, away from the dipping curve
    ax.set_xlim(-0.03, 1.03)
    ax.set_ylim(-0.32, 0.18)
    ax.legend(loc='upper right', fontsize=9, framealpha=0.95)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Saved {filename}')


# ---------------------------------------------------------------------------
# Run all four
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    make_figure_1()
    make_figure_2()
    make_figure_3()
    make_figure_4()
    print('\nDone. All four figures saved to current directory at 600 dpi.')
