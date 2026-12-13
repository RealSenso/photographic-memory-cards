"""Sticker drawings for ML notebook topics 1-6 -> figs_ml_a.js"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from figs_lib import *

F = {}
def lin(a0, a1, b0, b1):
    return lambda v: b0 + (v - a0) * (b1 - b0) / (a1 - a0)
def gauss(m, s):
    return lambda x: math.exp(-0.5 * ((x - m) / s) ** 2)
def beta(a, b):
    B = math.gamma(a) * math.gamma(b) / math.gamma(a + b)
    return lambda t: (t ** (a - 1)) * ((1 - t) ** (b - 1)) / B if 0 <= t <= 1 else 0
sig = lambda z: 1 / (1 + math.exp(-z))

# ---- topic 1
F[50101] = axes(xl='x₁', yl='x₂') + ''.join(plus(x, y) for x, y in [(70, 50), (95, 38), (60, 80), (110, 66)]) \
    + ''.join(minus(x, y) for x, y in [(175, 120), (200, 100), (160, 135), (215, 128)]) \
    + circle(140, 92, 11, 'shl') + text(140, 98, '?', anchor='middle', size=17)
F[50102] = ''.join(rect(25 + 42 * i, 60, 42, 42) for i in range(5)) \
    + ''.join(hrect(27 + 42 * i, 62, 38, 38, 'hb') for i in (1, 3)) \
    + ''.join(text(46 + 42 * i, 89, v, anchor='middle', size=20) for i, v in enumerate(['2', '0', '1', '0', '3'])) \
    + text(25, 48, '𝐱 = word counts', size=15) + text(130, 128, 'zero boxes shaded', anchor='middle', size=13)
X = lin(0, 10, 25, 240)
F[50103] = arrow(18, 100, 248, 100) + ''.join(line(X(v), 94, X(v), 106) + text(X(v), 124, str(v), anchor='middle') for v in range(0, 11, 1) if v in (0, 5, 10)) \
    + ''.join(dot(X(v), 100, 4) for v in (1, 2, 9)) \
    + arrow(X(4), 55, X(4), 92, 'ink') + text(X(4), 48, 'mean 4', anchor='middle') + hrect(X(4) - 3, 93, 6, 14, 'hp') \
    + arrow(X(2), 150, X(2), 110) + text(X(2), 165, 'median 2', anchor='middle') + hrect(X(2) - 3, 93, 6, 14, 'hb')
F[50104] = hrect(20, 70, 176, 34, 'hl') + hrect(196, 70, 22, 34, 'hb') + hrect(218, 70, 22, 34, 'hp') + rect(20, 70, 220, 34) \
    + line(196, 70, 196, 104) + line(218, 70, 218, 104) + text(108, 92, 'train 80 %', anchor='middle') \
    + text(207, 92, '10', anchor='middle', size=12) + text(229, 92, '10', anchor='middle', size=12) \
    + arrow(108, 145, 108, 108) + text(108, 162, 'fit', anchor='middle') \
    + arrow(190, 145, 205, 108) + text(175, 162, 'choose', anchor='middle') \
    + arrow(240, 40, 230, 68) + text(240, 32, 'report once', anchor='end')
X, Y = lin(0, 1, 30, 240), lin(0, 1, 150, 30)
bars = [0.05, 0.15, 0.45, 0.85, 1.0, 0.8, 0.4, 0.12, 0.04]
F[50105] = axes(xl='test error') + ''.join(hrect(60 + 18 * i, Y(b), 16, 150 - Y(b), 'hb') + rect(60 + 18 * i, Y(b), 16, 150 - Y(b), 'thin') for i, b in enumerate(bars)) \
    + line(141, 150, 141, 22, 'dash') + text(141, 166, 'ε', cls='m', anchor='middle', size=16)
X, Y = lin(0, 5, 30, 240), lin(0, 6, 150, 20)
pts = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]
F[50106] = axes(xl='x') + curve(lambda x: x, 0.6, 5, X, Y, 'ink') + curve(lambda x: x + 3 * math.sin(math.pi * x) * (1 if 2 < x < 3 else 0), 0.6, 5, X, Y, 'shp') \
    + curve(lambda x: x + 3 * math.sin(math.pi * x) * (1 if 2 < x < 3 else 0), 0.6, 5, X, Y, 'thin') \
    + ''.join(dot(X(a), Y(b), 3.5) for a, b in pts) + line(X(2.5), 150, X(2.5), 20, 'dash') + text(X(2.5), 168, '2.5', anchor='middle')

# ---- topic 2
F[50201] = axes(xl='x₁', yl='x₂') + ''.join(plus(x, y) for x, y in [(120, 70), (138, 95), (95, 60), (70, 110)]) \
    + ''.join(minus(x, y) for x, y in [(150, 72), (190, 120), (210, 60), (170, 140)]) \
    + circle(135, 82, 26, 'shl') + circle(135, 82, 26, 'thin') + dot(135, 82, 3.5) + text(141, 80, 'test', size=12) + text(135, 128, 'k = 3', anchor='middle')
c = (130, 95)
F[50202] = arrow(30, 95, 235, 95) + arrow(130, 170, 130, 12) \
    + path([(130, 45), (180, 95), (130, 145), (80, 95)], 'shp', close=True) + path([(130, 45), (180, 95), (130, 145), (80, 95)], 'ink', close=True) \
    + circle(130, 95, 50, 'ink') + rect(80, 45, 100, 100, 'shb') + rect(80, 45, 100, 100) \
    + text(186, 40, 'p = ∞', size=13) + text(176, 70, 'p = 2', size=13) + text(140, 120, 'p = 1', size=13)
X, Y = lin(-4, 4, 25, 240), lin(0, 1.1, 150, 30)
g1, g2 = gauss(-1, 1), gauss(1.2, 1)
F[50203] = axes(xl='x') + area(lambda x: min(g1(x), g2(x)), -4, 4, X, Y, 0, 'hp') + curve(g1, -4, 4, X, Y) + curve(g2, -4, 4, X, Y) \
    + text(X(-1), 26, 'class −', anchor='middle') + text(X(1.2), 26, 'class +', anchor='middle') + text(X(0.1), 136, 'Bayes error', anchor='middle', size=12)
F[50204] = hrect(30, 70, 190, 40, 'hl') + hrect(220, 70, 10, 40, 'hp') + rect(30, 70, 200, 40) + line(220, 70, 220, 110) \
    + text(125, 96, '190 sweet', anchor='middle') + text(232, 128, '10 sour', anchor='end', size=12) \
    + line(220, 40, 220, 150, 'dash') + text(216, 36, 'baseline 95 %', anchor='end')
F[50205] = circle(120, 95, 34, 'shl') + dot(115, 98, 4) + dot(127, 92, 4) + text(100, 112, 'x', cls='m') + text(130, 86, "x'", cls='m') \
    + text(40, 40, 'test point', size=14) + arrow(70, 45, 110, 92) + text(200, 40, 'nearest', anchor='middle', size=14) + arrow(200, 48, 130, 90) \
    + hrect(170, 130, 54, 10, 'hb') + hrect(224, 130, 6, 10, 'hp') + text(200, 160, '90 / 10 both', anchor='middle', size=13)
F[50206] = rect(20, 50, 90, 90) + hrect(58, 88, 9, 9, 'hp') + rect(58, 88, 9, 9, 'thin') + text(65, 160, 'edge 0.1', anchor='middle', size=13) \
    + rect(150, 70, 70, 70) + path([(150, 70), (175, 45), (245, 45), (220, 70)], 'ink') + path([(245, 45), (245, 115), (220, 140)], 'ink') \
    + hrect(155, 75, 60, 60, 'hl') + text(197, 160, 'inner cube ≈ all', anchor='middle', size=13)
F[50207] = path([(20, 130), (170, 130), (240, 80), (90, 80)], 'hb', close=True) + path([(20, 130), (170, 130), (240, 80), (90, 80)], 'ink', close=True) \
    + dot(70, 40) + line(70, 40, 70, 108, 'dash') + dot(70, 108, 2) + dot(200, 60) + line(200, 60, 200, 95, 'dash') + dot(200, 95, 2) \
    + line(70, 40, 200, 60, 'thin') + text(135, 40, 'far apart', anchor='middle', size=13) + text(30, 165, 'short drops to the plane', size=13)

# ---- topic 3
F[50301] = axes(xl='x₁', yl='x₂') + line(60, 160, 220, 25) + ''.join(plus(x, y) for x, y in [(175, 120), (200, 140), (215, 100), (160, 145)]) \
    + ''.join(minus(x, y) for x, y in [(70, 60), (100, 45), (60, 100), (120, 70)]) + arrow(140, 92, 178, 137, 'ink') + text(182, 135, '𝐰', size=17)
F[50302] = line(40, 165, 210, 15) + arrow(125, 90, 160, 125) + text(162, 136, '𝐰', size=16) \
    + plus(200, 120) + circle(200, 120, 10, 'shb') + text(200, 150, 'correct', anchor='middle', size=13) \
    + plus(70, 60) + circle(70, 60, 10, 'shp') + text(70, 36, 'stranded', anchor='middle', size=13)
F[50303] = axes(xl='x₁', yl='x₂') + plus(80, 60) + minus(190, 120) + line(40, 30, 220, 160, 'dash') + text(220, 150, '1', size=13) \
    + line(90, 160, 220, 40, 'shl') + line(90, 160, 220, 40) + text(226, 40, '2', size=13)
F[50304] = line(30, 160, 230, 30) + plus(170, 140) + plus(210, 120) + plus(120, 130) + ''.join(minus(x, y) for x, y in [(60, 60), (90, 40), (40, 100)]) \
    + dot(120, 130) + darrow(120, 130, 101, 101, 'ink') + text(96, 128, 'γ', cls='m', size=17) + line(116, 133, 96, 103, 'shl')
X, Y = lin(0, 30, 30, 240), lin(0, 6, 150, 20)
F[50305] = axes(xl='M') + curve(lambda m: 0.25 * m, 0, 24, X, Y) + curve(lambda m: math.sqrt(m), 0, 30, X, Y, 'shb') + curve(lambda m: math.sqrt(m), 0, 30, X, Y) \
    + line(X(16), 150, X(16), Y(4), 'dash') + text(X(16), 166, '1/γ²', anchor='middle', size=14) + text(X(24) + 2, Y(6) - 2, 'Mγ', size=13) + text(X(30), Y(5.5) + 14, '√M', anchor='end', size=13)
F[50306] = rect(70, 40, 110, 110) + plus(70, 40, 7) + plus(180, 150, 7) + minus(180, 40, 7) + minus(70, 150, 7) \
    + line(40, 120, 220, 70) + line(110, 85, 130, 105, 'shp') + line(130, 85, 110, 105, 'shp') + text(125, 172, 'no line works', anchor='middle', size=13)

# ---- topic 4
X, Y = lin(-4, 4, 15, 125), lin(0, 1.1, 150, 40)
X2, Y2 = lin(-4, 4, 140, 250), lin(0, 1, 150, 40)
F[50401] = line(15, 150, 125, 150) + area(gauss(-1, .9), -4, 4, X, Y, 0, 'hp') + curve(gauss(-1, .9), -4, 4, X, Y) + area(gauss(1.2, .9), -4, 4, X, Y, 0, 'hb') + curve(gauss(1.2, .9), -4, 4, X, Y) \
    + text(70, 30, 'generative', anchor='middle', size=13) + line(140, 150, 250, 150) + curve(lambda x: sig(1.8 * x), -4, 4, X2, Y2, 'shl') + curve(lambda x: sig(1.8 * x), -4, 4, X2, Y2) \
    + text(195, 30, 'discriminative', anchor='middle', size=13) + text(195, 168, 'P(+1 | x)', anchor='middle', size=12)
X, Y = lin(0, 1, 30, 240), lin(0, 0.0025, 150, 25)
L = lambda t: t ** 7 * (1 - t) ** 3
F[50402] = axes(xl='θ') + area(L, 0, 1, X, Y, 0, 'hl') + curve(L, 0, 1, X, Y) + line(X(.7), 150, X(.7), Y(L(.7)), 'dash') + dot(X(.7), Y(L(.7))) + text(X(.7), 166, '0.7', anchor='middle')
F[50403] = line(30, 150, 240, 150) + hrect(60, 40, 50, 110, 'hp') + rect(60, 40, 50, 110) + hrect(150, 55, 50, 95, 'hb') + rect(150, 55, 50, 95) \
    + text(85, 32, '1', anchor='middle') + text(175, 47, '0.86', anchor='middle') + text(85, 168, 'MLE', anchor='middle') + text(175, 168, 'smoothed', anchor='middle')
X, Y = lin(0, 1, 30, 240), lin(0, 2.4, 150, 25)
F[50404] = axes(xl='θ') + area(beta(2, 2), 0, 1, X, Y, 0, 'hb') + curve(beta(2, 2), 0, 1, X, Y) + area(beta(5, 3), 0, 1, X, Y, 0, 'hl') + curve(beta(5, 3), 0, 1, X, Y) \
    + text(X(.2), Y(1.1), 'prior', anchor='middle', size=13) + text(X(.72), Y(2.25), 'posterior', anchor='middle', size=13)
F[50405] = axes(xl='θ') + area(beta(5, 3), 0, 1, X, Y, 0, 'hl') + curve(beta(5, 3), 0, 1, X, Y) \
    + line(X(.667), 150, X(.667), Y(beta(5, 3)(.667)), 'ink') + line(X(.625), 150, X(.625), Y(beta(5, 3)(.625)), 'dash') \
    + text(X(.667) + 4, Y(2.3), 'MAP 0.667', size=12) + text(X(.625) - 4, 166, 'mean 0.625', anchor='end', size=12)
F[50406] = axes(xl='θ') + curve(beta(5, 3), 0, 1, X, Y) + ''.join(line(X(v), 142, X(v), 158, c) for v, c in [(.75, 'shp'), (.667, 'shl'), (.625, 'shb')]) \
    + text(X(.75) + 3, 128, 'MLE', size=12) + text(X(.667), 172, 'MAP', anchor='middle', size=12) + text(X(.625) - 6, 128, 'mean', anchor='end', size=12)
F[50407] = hrect(12, 60, 70, 60, 'hp') + rect(12, 60, 70, 60) + hrect(95, 60, 70, 60, 'hl') + rect(95, 60, 70, 60) + hrect(178, 60, 70, 60, 'hb') + rect(178, 60, 70, 60) \
    + text(47, 50, 'MLE', anchor='middle') + text(130, 50, 'MAP', anchor='middle') + text(213, 50, 'Bayes', anchor='middle') \
    + dot(47, 95, 4) + dot(130, 95, 4) + curve(lambda t: 0.3 * math.exp(-((t - .5) / .2) ** 2), 0, 1, lin(0, 1, 100, 160), lin(0, 1, 112, 52), 'thin') \
    + curve(lambda t: math.exp(-((t - .5) / .25) ** 2), 0, 1, lin(0, 1, 183, 243), lin(0, 1, 112, 72), 'ink') + text(130, 140, '+ prior', anchor='middle', size=12) + text(213, 140, 'average all θ', anchor='middle', size=12)

# ---- topic 5
F[50501] = ''.join(rect(30 + 20 * i, 25 + 20 * k, 20, 20, 'thin') for i in range(10) for k in range(7)) \
    + ''.join(hrect(30 + 20 * i + 1, 25 + 20 * k + 1, 18, 18, 'hl') + dot(40 + 20 * i, 35 + 20 * k, 2.5) for i, k in [(1, 1), (6, 2), (3, 5), (8, 4)]) \
    + text(130, 172, 'most cells empty', anchor='middle', size=13)
F[50502] = circle(130, 40, 18, 'shl') + circle(130, 40, 18) + text(130, 46, 'y', cls='m', anchor='middle', size=17) \
    + ''.join(circle(x, 135, 18) + text(x, 141, f'x{s}', cls='m', anchor='middle') + arrow(130 + (x - 130) * .2, 58, x + (130 - x) * .12, 116) for x, s in [(55, '₁'), (130, '₂'), (205, '₃')]) \
    + text(130, 176, 'no arrows between features', anchor='middle', size=12)
F[50503] = line(30, 150, 240, 150) + hrect(55, 145, 40, 5, 'hp') + rect(55, 145, 40, 5) + hrect(110, 60, 40, 90, 'hb') + rect(110, 60, 40, 90) + hrect(165, 90, 40, 60, 'hl') + rect(165, 90, 40, 60) \
    + text(75, 168, 'green', anchor='middle', size=13) + text(130, 168, 'yellow', anchor='middle', size=13) + text(185, 168, 'red', anchor='middle', size=13) \
    + arrow(75, 110, 75, 140) + text(75, 102, '+ smoothing', anchor='middle', size=12) + text(130, 30, 'within “sweet”', anchor='middle', size=14)
F[50504] = rect(25, 55, 90, 90) + hrect(27, 57, 86, 86, 'hp') + rect(145, 55, 90, 90) + hrect(147, 57, 86, 86, 'hb') \
    + text(70, 45, 'spam', anchor='middle') + text(190, 45, 'ham', anchor='middle') \
    + text(70, 95, 'free .3', anchor='middle', size=14) + text(70, 118, 'win .2', anchor='middle', size=14) + text(190, 95, 'meet .2', anchor='middle', size=14) + text(190, 118, 'notes .1', anchor='middle', size=14)
X, Y = lin(0, 10, 25, 240), lin(0, 1.1, 150, 30)
F[50505] = axes(xl='weight') + area(gauss(3.5, 1.1), 0, 10, X, Y, 0, 'hp') + curve(gauss(3.5, 1.1), 0, 10, X, Y) + area(gauss(6.5, 1.1), 0, 10, X, Y, 0, 'hb') + curve(gauss(6.5, 1.1), 0, 10, X, Y) \
    + line(X(3.5), 150, X(3.5), Y(1), 'dash') + line(X(6.5), 150, X(6.5), Y(1), 'dash') + text(X(3.5), 166, 'μ₋', anchor='middle', size=13) + text(X(6.5), 166, 'μ₊', anchor='middle', size=13)
F[50506] = circle(75, 110, 32, 'hp') + circle(185, 60, 32, 'hb') + ''.join(minus(x, y) for x, y in [(65, 100), (85, 118), (70, 125)]) + ''.join(plus(x, y) for x, y in [(180, 55), (195, 70), (175, 72)]) \
    + line(40, 30, 230, 150) + curve(lambda x: sig(2 * x), -3, 3, lin(-3, 3, 30, 240), lin(0, 1, 170, 120), 'shl') + text(240, 175, 'P(+1 | x)', anchor='end', size=12)

# ---- topic 6
X, Y = lin(-6, 6, 25, 240), lin(0, 1, 150, 25)
F[50601] = axes(xl='z') + line(X(-6), Y(1), X(6), Y(1), 'thin') + curve(sig, -6, 6, X, Y, 'shl') + curve(sig, -6, 6, X, Y) \
    + dot(X(0), Y(.5)) + text(X(0) - 6, Y(.5) - 4, '0.5', anchor='end', size=13) + dot(X(1.7), Y(sig(1.7))) + text(X(1.7) + 6, Y(sig(1.7)) + 14, '0.85 at 1.7', size=13)
X, Y = lin(-4, 4, 25, 240), lin(0, 4.5, 150, 20)
F[50602] = axes(xl='z = y𝐰ᵀ𝐱') + curve(lambda z: math.log(1 + math.exp(-z)), -4, 4, X, Y, 'shp') + curve(lambda z: math.log(1 + math.exp(-z)), -4, 4, X, Y) + line(X(0), 150, X(0), 20, 'thin') \
    + text(X(-2.5), 40, 'steep', anchor='middle', size=13) + text(X(2.8), 130, 'flat', anchor='middle', size=13)
X, Y = lin(0, 6, 30, 240), lin(0, 3, 150, 20)
F[50603] = axes(xl='w') + curve(lambda w: 2.6 * math.exp(-0.7 * w) + .1, 0, 6, X, Y) + curve(lambda w: 0.12 * (w - 2.6) ** 2 + 0.9, 0, 6, X, Y, 'shb') + curve(lambda w: 0.12 * (w - 2.6) ** 2 + 0.9, 0, 6, X, Y) \
    + dot(X(2.6), Y(.9)) + text(X(6), Y(.35), 'MLE', anchor='end', size=13) + text(X(6), Y(2.4), 'MAP', anchor='end', size=13)
X, Y = lin(-6, 6, 25, 240), lin(0, 1, 150, 25)
F[50604] = axes(xl='z') + curve(lambda z: sig(-z), -6, 6, X, Y, 'shl') + curve(lambda z: sig(-z), -6, 6, X, Y) + dot(X(0), Y(.5)) + text(X(0) + 6, Y(.5) - 4, '0.5', size=13) \
    + text(X(-5), Y(1) - 8, '≈ 1', size=13) + text(X(5), Y(0) - 8, '≈ 0', anchor='middle', size=13)
X, Y = lin(0, 10, 30, 240), lin(0, 1, 150, 20)
F[50605] = axes(xl='training-set size', yl='') + curve(lambda n: 0.25 + 0.5 * math.exp(-0.9 * n), 0.3, 10, X, Y, 'shp') + curve(lambda n: 0.25 + 0.5 * math.exp(-0.9 * n), 0.3, 10, X, Y) \
    + curve(lambda n: 0.12 + 0.75 * math.exp(-0.32 * n), 0.3, 10, X, Y, 'shb') + curve(lambda n: 0.12 + 0.75 * math.exp(-0.32 * n), 0.3, 10, X, Y) \
    + text(X(10), Y(.29) - 4, 'NB', anchor='end', size=13) + text(X(10), Y(.12) + 14, 'LR', anchor='end', size=13) + text(36, 22, 'test error', size=13)

write_js(os.path.join(os.path.dirname(__file__), '..', 'figs_ml_a.js'), 'figs_ml_a', F)
print(len(F), 'figures')
