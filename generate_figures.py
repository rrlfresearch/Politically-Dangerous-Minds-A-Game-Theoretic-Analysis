"""
generate_figures.py  (revised)

Generates the six figures used in:
    Fairchild, R. R. L. (2026). Politically Dangerous Minds: A Game-Theoretic
    Analysis of Vygotsky, Luria, and the Socially Mediated Survival of Knowledge.
    Games.

All figures are ILLUSTRATIVE. Axes are in arbitrary units and the parameter
values below are chosento display the qualitative shape of each function;
calibration explained qualitatively (see Section 5.5). Each figure is saved as a
600 dpi PNG.

Figures:
    Figure 1 - Researcher utility function (U_r = alpha*T + beta*R - gamma*C)
    Figure 2 - State utility function (U_s = delta*I - epsilon*D; the reduced,
               fixed-enforcement form of Eq. 3, U_s(e) = delta*I(e) - epsilon*D(e) - kappa(e))
    Figure 3 - State enforcement decision: net utility of high enforcement
               (Delta U_s = U_s(H) - U_s(L) plotted against the destabilization-risk weight epsilon)
    Figure 4 - Replicator dynamics for theory survival over time
    Figure 5 - Phase diagram of the two-theory replicator equation (Stalinist case;
               illustrative payoffs pi_V = 0.5, pi_A = 1.5)
    Figure 6 - Bistable replicator phase line across three punishment regimes
               (Asch frequency-dependence)

Requirements:
    matplotlib >= 3.5
    numpy >= 1.20

Usage:
    python generate_figures.py
    (Saves six PNG files to the current directory.)
"""

import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------------------
# Shared styling so all figures match
# ---------------------------------------------------------------------------
plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 11,
    'axes.linewidth': 1.0,
    'figure.dpi': 600,
})


# ---------------------------------------------------------------------------
# Figure 1: Researcher utility function
#   U_r = alpha*T + beta*R - gamma*C
#   Illustrative parameters: alpha = beta = 1.0, R = 2.0, C = 5.0,
#   gamma_low = 0.2 (liberal), gamma_high = 10.0 (authoritarian).
# ---------------------------------------------------------------------------
def make_figure_1(filename='fig1_researcher_utility.png'):
    fig, ax = plt.subplots(figsize=(6, 4))

    alpha = 1.0
    beta = 1.0
    R = 2.0   # institutional rewards (held constant)
    C = 5.0   # ideological-punishment cost (held constant)

    T = np.linspace(0, 10, 200)

    gamma_low = 0.2
    U_liberal = alpha * T + beta * R - gamma_low * C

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
#   U_s = delta*I - epsilon*D  (reduced, fixed-enforcement form of Eq. 3;
#   the full state utility in the paper is U_s(e) = delta*I(e) - epsilon*D(e) - kappa(e))
#   Illustrative parameters: delta = 1.5, epsilon = 2.0, D in {1, 3, 5}.
# ---------------------------------------------------------------------------
def make_figure_2(filename='fig2_state_utility.png'):
    fig, ax = plt.subplots(figsize=(6, 4))

    delta = 1.5     # weight on ideological stability
    epsilon = 2.0   # weight on destabilization risk

    I = np.linspace(0, 10, 200)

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
# Figure 3: State enforcement decision -- net utility of high enforcement
#   Delta U_s(epsilon) = U_s(H) - U_s(L)
#                      = delta*[I(H)-I(L)] + epsilon*[D(L)-D(H)] - [kappa(H)-kappa(L)]
#   Plotted against epsilon, the weight the state places on destabilization risk.
#   High enforcement is utility-maximizing wherever Delta U_s > 0; the threshold
#   epsilon* = (Delta_kappa - delta*Delta_I) / Delta_D rises with enforcement cost.
#   Illustrative parameters: delta = 1.5, Delta_I = I(H)-I(L) = 1.0,
#   Delta_D = D(L)-D(H) = 1.0, with a low (Delta_kappa = 2.0) and a high
#   (Delta_kappa = 5.0) enforcement-cost regime (epsilon* = 0.5 and 3.5).
# ---------------------------------------------------------------------------
def make_figure_3(filename='fig3_enforcement_threshold.png'):
    fig, ax = plt.subplots(figsize=(6.5, 4.2))

    delta = 1.5        # state weight on ideological stability
    dI = 1.0           # stability gain from high enforcement, I(H) - I(L) >= 0
    dD = 1.0           # destabilization-risk reduction, D(L) - D(H) >= 0

    eps = np.linspace(0, 6, 200)

    regimes = [
        (2.0, 'tab:blue', r'Low enforcement cost ($\Delta\kappa = 2$)'),
        (5.0, 'tab:red',  r'High enforcement cost ($\Delta\kappa = 5$)'),
    ]

    # Shade the half-plane where high enforcement is the rational choice.
    ax.axhspan(0, 100, facecolor='tab:green', alpha=0.06)
    ax.axhspan(-100, 0, facecolor='gray', alpha=0.06)

    for dkappa, color, label in regimes:
        dU = delta * dI + eps * dD - dkappa
        ax.plot(eps, dU, color=color, linewidth=2.3, label=label)
        eps_star = (dkappa - delta * dI) / dD   # threshold where Delta U_s = 0
        ax.plot([eps_star, eps_star], [-100, 0], color=color,
                linestyle=':', linewidth=1.3)
        ax.plot(eps_star, 0, 'o', color=color, markerfacecolor='white',
                markeredgecolor=color, markeredgewidth=2.0, markersize=8, zorder=6)
        ax.annotate(rf'$\varepsilon^* = {eps_star:.1f}$',
                    xy=(eps_star, 0), xytext=(eps_star + 0.08, -1.7),
                    fontsize=9, color=color)

    ax.axhline(y=0, color='black', linestyle='--', linewidth=0.9)

    # Region labels in open space (legend is moved below the axes so the
    # top-left and bottom-right corners stay clear of the two lines).
    ax.text(0.2, 5.4, r'High enforcement optimal ($\Delta U_s > 0$)',
            fontsize=9, ha='left', va='center', color='green')
    ax.text(5.85, -3.7, r'Low enforcement optimal ($\Delta U_s < 0$)',
            fontsize=9, ha='right', va='center', color='dimgray')

    ax.set_xlabel(r'Weight on destabilization risk ($\varepsilon$)')
    ax.set_ylabel(r'Net utility of high enforcement ($\Delta U_s$)')
    ax.set_title(r'State Enforcement Threshold')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.16), ncol=2,
              fontsize=9, framealpha=0.95)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, 6)
    ax.set_ylim(-4.2, 6)

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Saved {filename}')


# ---------------------------------------------------------------------------
# Figure 4: Replicator dynamics for theory survival over time
#   x_dot_i = x_i (pi_i - pi_bar)
#   Illustrative payoffs: pi_high = 1.5, pi_avg = 1.0, pi_low = 0.5.
#   All three theories start from the SAME share (1/3) so that divergence is
#   driven by payoff, not by initial position.
# ---------------------------------------------------------------------------
def make_figure_4(filename='fig4_evolutionary_selection.png'):
    fig, ax = plt.subplots(figsize=(6, 4))

    t_end = 14
    n_steps = 700
    dt = t_end / n_steps
    t = np.linspace(0, t_end, n_steps + 1)

    pi_high = 1.5    # above-average payoff -> Activity Theory (ideologically aligned)
    pi_avg = 1.0     # at-average payoff    -> ideologically neutral competitor
    pi_low = 0.5     # below-average payoff -> Vygotskian work (ideologically threatening)

    x_high = np.zeros(n_steps + 1)
    x_avg = np.zeros(n_steps + 1)
    x_low = np.zeros(n_steps + 1)

    # Equal initial shares
    x_high[0] = 1/3
    x_avg[0] = 1/3
    x_low[0] = 1/3

    for k in range(n_steps):
        pi_bar = (x_high[k] * pi_high
                  + x_avg[k] * pi_avg
                  + x_low[k] * pi_low)
        x_high[k + 1] = x_high[k] + dt * x_high[k] * (pi_high - pi_bar)
        x_avg[k + 1] = x_avg[k] + dt * x_avg[k] * (pi_avg - pi_bar)
        x_low[k + 1] = x_low[k] + dt * x_low[k] * (pi_low - pi_bar)

    ax.plot(t, x_high, color='green', linewidth=2.4,
            label=r'Aligned theory, $\pi_i > \bar{\pi}$ (e.g. Activity Theory)')
    ax.plot(t, x_avg, color='gray', linewidth=2.0, linestyle='--',
            label=r'Neutral theory, $\pi_i \approx \bar{\pi}$')
    ax.plot(t, x_low, color='red', linewidth=2.4,
            label=r'Threatening theory, $\pi_i < \bar{\pi}$ (e.g. Vygotskian)')

    ax.set_xlabel(r'Time (academic / political cycles)')
    ax.set_ylabel(r'Share of institutional support ($x_i$)')
    ax.set_title(r'Institutional Selection: Theory Survival over Time')
    ax.legend(loc='center right', fontsize=8.5, framealpha=0.95)
    ax.grid(True, alpha=0.3)
    ax.set_ylim(-0.05, 1.05)

    ax.plot(0, 1/3, 'ko', markersize=4, zorder=5)
    ax.annotate('equal initial share', xy=(0, 1/3), xytext=(1.2, 0.45),
                fontsize=8, color='black',
                arrowprops=dict(arrowstyle='->', color='black', lw=0.9))

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Saved {filename}')


# ---------------------------------------------------------------------------
# Figure 5: Phase diagram of the two-theory replicator equation (Stalinist case)
#   x_dot = x(1-x)(pi_V - pi_A).
#   Illustrative payoffs (matching the manuscript caption and Figure 4):
#       pi_V = 0.5 (Vygotskian, threatening), pi_A = 1.5 (Activity Theory, aligned),
#   so pi_V - pi_A = -1.0 < 0 and the unique stable fixed point is x* = 0.
# ---------------------------------------------------------------------------
def make_figure_5(filename='fig5_replicator_phase.png'):
    fig, ax = plt.subplots(figsize=(6.5, 4.2))

    pi_V = 0.5   # threatening (Vygotskian) institutional payoff
    pi_A = 1.5   # aligned (Activity Theory) institutional payoff
    k = pi_A - pi_V  # = 1.0; pi_A - pi_V > 0
    x = np.linspace(0, 1, 400)
    xdot = (pi_V - pi_A) * x * (1 - x)  # = -k * x * (1 - x)

    ax.plot(x, xdot, 'b-', linewidth=2.2,
            label=r'$\dot{x} = x(1-x)(\pi_V - \pi_A)$')
    ax.axhline(y=0, color='gray', linestyle='--', linewidth=0.8)

    ax.plot(0, 0, 'o', color='green', markersize=11,
            markerfacecolor='green', markeredgecolor='green',
            zorder=5, label=r'Stable fixed point ($x^* = 0$)')
    ax.plot(1, 0, 'o', color='red', markersize=11,
            markerfacecolor='white', markeredgecolor='red',
            markeredgewidth=2.2, zorder=5,
            label=r'Unstable fixed point ($x^* = 1$)')

    arrow_y = 0.06
    for xp in [0.15, 0.30, 0.45]:
        ax.annotate('', xy=(xp - 0.06, arrow_y), xytext=(xp + 0.06, arrow_y),
                    arrowprops=dict(arrowstyle='->', color='black', lw=1.6), zorder=4)

    ax.set_xlabel(r'Share of institutions supporting Vygotskian theory ($x$)')
    ax.set_ylabel(r'Rate of change ($\dot{x}$)')
    ax.set_title(r'Replicator Phase Diagram: Two-Theory Selection ($\pi_A > \pi_V$)')
    ax.set_xlim(-0.03, 1.03)
    ax.set_ylim(-0.32, 0.18)
    ax.legend(loc='upper right', fontsize=9, framealpha=0.95)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Saved {filename}')


# ---------------------------------------------------------------------------
# Figure 6: Bistable replicator phase line (Asch frequency-dependence)
#   Delta-pi(x) = (b - beta*rho) + 2*beta*rho*x,  x_dot = x(1-x)*Delta-pi(x)
#   with conformity strength normalized to beta*rho = 1 and three values of the
#   frequency-independent payoff gap b illustrating the three regimes:
#       b = +1.5 (low punishment, V prevails),
#       b =  0.0 (moderate, bistable; interior unstable threshold at x* = 0.5),
#       b = -1.5 (high punishment, extinction of V).
# ---------------------------------------------------------------------------
def make_figure_6(filename='fig6_bistability.png'):
    fig, ax = plt.subplots(figsize=(6.5, 5.2))

    x = np.linspace(0, 1, 400)
    beta_rho = 1.0  # normalized conformity strength

    regimes = [
        ( 1.5, 'tab:green',  r'Low punishment: $V$ prevails ($b>\beta\rho$)'),
        ( 0.0, 'tab:orange', r'Moderate: bistable, tipping threshold ($|b|<\beta\rho$)'),
        (-1.5, 'tab:red',    r'High punishment: extinction of $V$ ($b<-\beta\rho$)'),
    ]

    for b, color, label in regimes:
        dpi = (b - beta_rho) + 2 * beta_rho * x
        xdot = x * (1 - x) * dpi
        ax.plot(x, xdot, color=color, linewidth=2.3, label=label)

    ax.axhline(y=0, color='gray', linestyle='--', linewidth=0.8)

    # Interior unstable threshold for the moderate (bistable) regime: x* = (1-b)/2 = 0.5
    ax.plot(0.5, 0, 'o', color='tab:orange', markersize=10,
            markerfacecolor='white', markeredgecolor='tab:orange',
            markeredgewidth=2.2, zorder=6)
    ax.annotate('unstable threshold $x^*$\n(basin boundary)',
                xy=(0.5, 0), xytext=(0.55, 0.16),
                fontsize=8.5, color='tab:orange',
                arrowprops=dict(arrowstyle='->', color='tab:orange', lw=1.0))

    ax.plot(0, 0, 'ko', markersize=6, zorder=6)
    ax.plot(1, 0, 'ko', markersize=6, zorder=6)
    ax.annotate('$x^*=0$ (suppression)', xy=(0, 0), xytext=(0.015, 0.44),
                fontsize=8.5, color='black')
    ax.annotate('$x^*=1$ (adoption)', xy=(1, 0), xytext=(0.70, 0.44),
                fontsize=8.5, color='black')

    ax.set_xlabel(r'Share of institutions supporting Vygotskian theory ($x$)')
    ax.set_ylabel(r'Rate of change ($\dot{x}$)')
    ax.set_title(r'Bistability and the Punishment-Driven Transition')
    ax.grid(True, alpha=0.3)
    ax.set_xlim(-0.03, 1.03)
    ax.set_ylim(-0.50, 0.50)

    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.13),
              fontsize=8.6, framealpha=0.95, ncol=1)

    plt.tight_layout()
    plt.savefig(filename, dpi=600, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Saved {filename}')


# ---------------------------------------------------------------------------
# Run all six
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    make_figure_1()
    make_figure_2()
    make_figure_3()
    make_figure_4()
    make_figure_5()
    make_figure_6()
    print('\nDone. All six figures saved to current directory at 600 dpi.')
