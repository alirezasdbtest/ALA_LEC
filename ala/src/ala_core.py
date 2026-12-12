import numpy as np, math

def rastrigin2d(P, c=(1.6, -1.1)):
    P = np.atleast_2d(P)
    x = P - np.array(c)
    return 20 + np.sum(x**2 - 10*np.cos(2*np.pi*x), axis=1)

BETA = 1.5
SIGMA = (math.gamma(1+BETA)*math.sin(math.pi*BETA/2) /
         (math.gamma((1+BETA)/2)*BETA*2**((BETA-1)/2)))**(1/BETA)

def levy(rng, D):
    u = rng.random(D); v = rng.random(D)
    return 0.01*u*SIGMA/np.abs(v)**(1/BETA)

def ala(f, lb, ub, N=30, T=120, D=2, seed=1, prob=0.3):
    rng = np.random.default_rng(seed)
    Z = lb + rng.random((N, D))*(ub-lb)
    fit = f(Z)
    hist = [Z.copy()]; kinds = [np.zeros(N, int)]; best_hist = [fit.min()]
    for t in range(1, T+1):
        ib = np.argmin(fit); Zb = Z[ib].copy()
        kind = np.zeros(N, int)
        for i in range(N):
            E = 4*math.atan(1 - t/T)*math.log(1/max(rng.random(), 1e-12))
            F = 1 if rng.random() < 0.5 else -1
            if E > 1:
                if rng.random() < prob:      # migration
                    a = rng.integers(N); R = 2*rng.random(D)-1
                    BM = rng.standard_normal(D)
                    new = Zb + F*BM*(R*(Zb-Z[i]) + (1-R)*(Z[i]-Z[a])); kind[i] = 1
                else:                         # digging
                    b = rng.integers(N); L = rng.random()*(1+math.sin(t/2))
                    new = Z[i] + F*L*(Zb-Z[b]); kind[i] = 2
            else:
                if rng.random() < 0.5:        # foraging
                    radius = np.linalg.norm(Zb-Z[i])
                    sp = radius*(math.sin(2*math.pi*rng.random())+math.cos(2*math.pi*rng.random()))
                    new = Zb + F*sp*rng.random()*Z[i]; kind[i] = 3
                else:                         # evading
                    G = 2*(1-t/T)
                    new = Zb + F*G*levy(rng, D)*(Zb-Z[i]); kind[i] = 4
            new = np.clip(new, lb, ub)
            fn = f(new)[0]
            if fn < fit[i]:
                Z[i] = new; fit[i] = fn
        hist.append(Z.copy()); kinds.append(kind); best_hist.append(fit.min())
    return hist, kinds, best_hist
