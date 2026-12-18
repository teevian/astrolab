"""Separate radius, mean offset and radial pattern. Use --check for read-only replay."""
from metrics import (A, D, E, K, O, Q, bg, bi, bifile, cpert, finish, get_modes,
                     obs, read, real, rms, table, write)
import csv
import sys
import numpy as np

RUNS = ('base', 'malha', 'tempo')
BANDS = ((12, 25), (14, 23))
SEED = 20261217
TARGETS = {'M1': .0231, 'M2': .0181}


def same(a, b):
    np.testing.assert_allclose(a, b, atol=1e-10, rtol=0)


def radius_test():
    rows = []
    baseline = {}
    for run in RUNS:
        for record in read(Q / f'modelos_{run}.csv'):
            k = record['star']
            d = D / run / k
            last = table(d / 'LOGS/history.data')[-1]
            assert last['star_age'] == 4.57e9 and abs(last['star_mass'] - 1) < 1e-8
            radius, lum = 10.**last['log_R'], 10.**last['log_L']
            x = last['surface_h1']
            zx = (1 - x - last['surface_he3'] - last['surface_he4']) / x
            same([radius, lum, zx], [record['R'], record['L'], record['ZX']])
            modes = get_modes(k, run)
            dnu = (modes[23, 0]['Refreq'] - modes[15, 0]['Refreq']) / 8
            scaled = dnu * radius**1.5
            same([dnu, scaled], [record['Dnu'], record['scaled']])
            if run == 'base':
                baseline[k] = dnu, scaled
            residual = np.log([lum, radius, zx / TARGETS[k]]) if k in TARGETS else None
            rows.append(dict(run=run, star=k, R=radius, L=lum, ZX=zx,
                             lnL=np.log(lum), lnR=np.log(radius),
                             lnZX_ratio=residual[2] if residual is not None else '',
                             outside=sum(abs(residual) >= .00015) if residual is not None else '',
                             Dnu_uHz=dnu, scaled_uHz=scaled,
                             shift_nHz=1000*(dnu - baseline[k][0]),
                             scaled_shift_nHz=1000*(scaled - baseline[k][1])))
    assert len(rows) == 12 and len(baseline) == 4
    return rows


def centred(error):
    return rms(error - error.mean(axis=-1, keepdims=True), axis=-1)


def radial_test():
    # Keep one full 9-centre noise vector per realisation, including shared endpoints.
    obs_noise = np.diff(cpert[:, ::2, 0] - obs[::2, 0], axis=1)
    same(np.cov(obs_noise.T), np.loadtxt(Q/'covariance.csv', delimiter=','))
    rng = np.random.default_rng(SEED)
    training_noise = rng.normal(size=(len(real), 14)) * [bi[n, 1][1] for n in range(12, 26)]
    base = read(Q/'intervalos_corrigidos.csv')
    previous = read(Q/'separacao_corrigida.csv')
    summary, pairs, trials = [], [], []
    for run in RUNS:
        for lo, hi in BANDS:
            band = f'{lo}-{hi}'
            scores = {}
            stars = K if run == 'base' and lo == 12 else K[:2]
            for k in stars:
                nu, shift, obs_test, _, design, transfer, train, test = bg(get_modes(k, run), lo, hi)
                ind = [i for i, t in enumerate(test) if t[1] == 0]
                assert [test[i] for i in ind] == [(n, 0) for n in range(15, 24)]
                same(obs_test[ind], obs[::2, 0])
                # Refit the two coefficients for every perturbation by QR.
                noise = training_noise[:, [n - 12 for n, l in train]]
                q, r = np.linalg.qr(design)
                move = (transfer[ind] @ np.linalg.solve(r, q.T @ noise.T)).T
                raw = np.diff(nu[ind] - obs_test[ind])
                corrected = raw + np.diff(shift[ind])
                raw_mc = raw - obs_noise
                corrected_mc = corrected - obs_noise + np.diff(move, axis=1)
                for e in (raw, corrected, raw_mc, corrected_mc):
                    same(rms(e, -1)**2, e.mean(-1)**2 + centred(e)**2)
                    same(centred(e), centred(e + 2.5))
                if run == 'base' and lo == 12:
                    old = base[base['star'] == k]
                    same(raw, old['initial'])
                    same(corrected, old['corrected'])
                    same(corrected_mc.std(0, ddof=1), old['sigma'])
                    ref = previous[previous['star'] == k][0]
                    same(np.percentile(corrected_mc.mean(1), [2.5, 97.5]), [ref['lo'], ref['hi']])
                gain = rms(raw)**2 - rms(corrected)**2
                fraction = (raw.mean()**2 - corrected.mean()**2) / gain if gain > 0 else ''
                sims = centred(corrected_mc)
                scores[k] = centred(corrected), sims
                summary.append(dict(run=run, band=band, star=k,
                                    offset_raw=raw.mean(), offset_bg=corrected.mean(),
                                    rms_raw=rms(raw), rms_bg=rms(corrected),
                                    centred_raw=centred(raw), centred_bg=centred(corrected),
                                    mse_gain=gain, fraction_mean=fraction,
                                    improved=int(sum(sims < centred(raw_mc))), trials=len(sims)))
            a, x = scores['M1']
            b, y = scores['M2']
            percentiles = np.percentile(x-y, [2.5, 50, 97.5])
            pairs.append(dict(run=run, band=band, M1=a, M2=b, difference=a-b,
                              low=percentiles[0], median=percentiles[1], high=percentiles[2],
                              M1_better=int(sum(x < y)), trials=len(x)))
            trials.extend(dict(run=run, band=band, i=i, M1=u, M2=v, difference=u-v)
                          for i, (u, v) in enumerate(zip(x, y)))
    return summary, pairs, trials


def check_csv(path, rows):
    with path.open() as stream:
        saved = list(csv.DictReader(stream))
    assert len(saved) == len(rows)
    for old, new in zip(saved, rows):
        assert old.keys() == new.keys()
        for key, value in new.items():
            if isinstance(value, str):
                assert old[key] == value
            else:
                same(float(old[key]), value)


if __name__ == '__main__':
    if sys.argv[2:] not in ([], ['--check']):
        raise SystemExit('radial.py CAMPAIGN [--check]')
    summary, pairs, trials = radial_test()
    results = {'escala_raio': radius_test(), 'padrao_radial': summary,
               'contraste_radial': pairs, 'ensaios_radiais': trials}
    paths = [Q/(name+'.csv') for name in results]
    if '--check' not in sys.argv:
        assert not any(path.exists() for path in paths), 'Use --check or a new campaign'
        for name, rows in results.items():
            write(name, rows)
    for path, rows in zip(paths, results.values()):
        check_csv(path, rows)
    print('Checked radius, decomposition, QR and paired trials:', [len(r) for r in results.values()])
    if '--check' not in sys.argv:
        inputs = [A/'metrics.py', E/'analysis/calibration.py', E/'analysis/golf.py',
                  O/'mc_centres.npy', O/'parameters.npz', bifile, bifile.with_name('GOLF_Lazrek1997.csv'),
                  Q/'covariance.csv', Q/'intervalos_corrigidos.csv', Q/'separacao_corrigida.csv']
        for run in RUNS:
            inputs.append(Q/f'modelos_{run}.csv')
            for k in K:
                folder = D/'spectra'/k/'p_normal' if run == 'base' else D/run/k
                inputs.extend([folder/'freqs_summary.txt', D/run/k/'LOGS/history.data'])
        finish('Escala de densidade e padrão dos intervalos radiais',
               'Quantificar que parte da sensibilidade à resolução acompanha o raio e separar o efeito da média na correção de superfície.',
               'Doze estruturas. Homologia a massa fixa. Teste dos três alvos só em M1 e M2. Decomposição exata do erro quadrático médio em oito intervalos. QR, bandas 12–25 e 14–23, 300 vetores GOLF centrados e erros BiSON gaussianos independentes com semente 20261217, comuns às seis comparações.',
               'Verificadas as identidades, a covariância dos oito intervalos, as dispersões e os percentis de base. Não há inércias nos catálogos nativos dos controlos rotativos. A análise da forma nesses modelos limita-se à banda principal de base. Não houve recalibração.',
               'Hipóteses 32–34 do caderno. A comparação por homologia é descritiva e as recuperações são condicionais ao ruído adotado.',
               inputs + paths)
