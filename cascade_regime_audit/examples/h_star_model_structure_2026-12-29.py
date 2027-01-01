"""h* is model-structural: how far the spinodal moves under a small 
perturbation. written by: Perplexity (GLM 5.3, self-report) · WO-CURRENCY1C · 
2026-12-29 · row R19 M-move for sweep row R19 (SWEEP_2026-12-21.md). The audit's
 spinodal threshold is the canonical cusp value h* = 2/sqrt(27) ~= 0.3849 
(cascade_audit.py, H_SPINODAL). Two 2026 papers argue that number should carry a
 model-structure caveat rather than be read as a property of any real system: - 
Morr, Börner, Terpstra & Kuehn, "Coherence of AMOC resilience across a model 
hierarchy", arXiv:2612.29312v1 (2026-12-17, read at ABSTRACT depth on 
2026-12-29): across four AMOC models of increasing complexity, no resilience 
measure changes in the same direction under CO2-like forcing, and different 
measures disagree within the same model. - Chekroun & Lucarini, "Beyond Critical
 Slowing Down: Slow Modes, Extreme Tails, and Field Decoherence in Tipping 
Transitions", arXiv:2607.11350v2 (2026-09-27, read at ABSTRACT depth on 
2026-12-29): in the stochastic Ghil-Sellers model, a small localized albedo 
change can create an additional pair of folds, so a distance-to-tipping carries 
structural as well as statistical uncertainty. This script makes the point 
executable on the cusp itself: perturb the canonical cusp potential V(x) = x^4/4
 - x^2/2 - h*x with a small extra term eps*x^3/3 (or eps*x^5/5) and recompute 
where the fold (spinodal) sits. The canonical h* stays in cascade_audit.py 
unchanged; this file only reports how far it moves. Results are OBSERVED for 
these runs. Run: python 
cascade_regime_audit/examples/h_star_model_structure_2026-12-29.py

MENDED 2026-12-31 (WO-CURRENCYFIX1, DeepSeek): the printed OBSERVED range is
now computed from the folds (not typed in); the interpretation is tagged
DERIVED; the test assumptions are printed beside the result.
"""
import math
CANONICAL = 2.0 / math.sqrt(27.0)


def fold_of(potential_prime, lo=-2.0, hi=2.0, tol=1e-12):
    """Smallest |h| at which V'(x; h) = 0 has a double root, by 
    bisection on the sign of the discriminant proxy: min over x of |h - g(x)| where
     the potential is V = quartic - h*x + perturbation and V' = f(x) - h. We use: for
     V(x) = base(x) - h*x, the folds in h are the extrema of g(x) = base'(x). The
     spinodal magnitude is min over x of |g(x)| restricted to the branch side; here
     we take the smallest positive local extremum magnitude of g.
    """
    # find local extrema of g by scanning + golden refinement
    def g(x):
        return potential_prime(x)
    step = 1e-4
    extrema = []
    x = lo
    prev_dir = None
    while x < hi:
        d = g(x + step) - g(x)
        dirn = 1 if d > 0 else -1
        if prev_dir is not None and dirn != prev_dir:
            # refine between x-step and x+step
            a, b = x - step, x + step
            for _ in range(80):
                m1 = a + (b - a) / 3
                m2 = b - (b - a) / 3
                if (g(m2) - g(m1)) > 0:
                    a = m1
                else:
                    b = m2
            extrema.append((a + b) / 2)
        prev_dir = dirn
        x += step
    mags = sorted(abs(g(e)) for e in extrema)
    pos = [m for m in mags if m > 1e-6]
    return pos[0] if pos else float('nan')


def main():
    print('WO-CURRENCY1C row R19: h* is model-structural')
    print('canonical cusp spinodal h* = 2/sqrt(27) = %.6f '
          '(cascade_audit.py unchanged)' % CANONICAL)
    print()
    cases = [
        ('canonical cusp V = x^4/4 - x^2/2 - h*x', lambda x: x ** 3 - x),
        ('+ eps*x^3/3, eps = 0.05', lambda x: x ** 3 - x + 0.05 * x ** 2),
        ('+ eps*x^3/3, eps = 0.10', lambda x: x ** 3 - x + 0.10 * x ** 2),
        ('+ eps*x^5/5, eps = 0.05', lambda x: x ** 3 - x + 0.05 * x ** 4),
        ('+ eps*x^5/5, eps = 0.10', lambda x: x ** 3 - x + 0.10 * x ** 4),
    ]
    print('ASSUMPTIONS (DERIVED from the cases below; declared so the range is')
    print('bound to them): potential V = x^4/4 - x^2/2 - h*x; added terms')
    print('eps*x^3/3 and eps*x^5/5; eps tried = 0.05 and 0.10; reported fold =')
    print('smallest positive local extremum magnitude of g(x) = base\'(x) in [-2, 2].')
    print()
    shifts = []
    for idx, (name, gp) in enumerate(cases):
        h = fold_of(gp)
        shift = 100.0 * (h - CANONICAL) / CANONICAL
        if idx > 0:
            shifts.append(shift)
        print(' %-38s spinodal |h| = %.6f '
              'shift = %+.2f%% of canonical' % (name, h, shift))
    print()
    print('OBSERVED: for the %d perturbation cases tried, the computed fold'
          % len(shifts))
    print('shift ranges from %+.2f%% to %+.2f%% of canonical, and is downward'
          % (min(shifts), max(shifts)))
    print('for all positive eps tried: %s.' % all(s < 0 for s in shifts))
    print()
    print('DERIVED: a fixed h* is a property of the assumed potential, not of')
    print('the observed system; cross-model disagreement of resilience measures')
    print('(Morr et al., four AMOC models) shows the same sensitivity from the')
    print('model side. Chekroun & Lucarini report that a small localized albedo')
    print('change can add a pair of folds; that extra-fold claim is a literature')
    print('inference and was not tested by these %d perturbation cases.'
          % len(shifts))
    print('The README of this package now carries an observable-alignment')
    print('caveat; H_SPINODAL and all old code are unchanged.')
    print()
    print('Not checked: full texts of both papers (read depth ABSTRACT); no')
    print('real-system data was used.')


if __name__ == '__main__':
    main()
