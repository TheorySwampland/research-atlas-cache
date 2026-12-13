# 有界两楔支撑上的振子严格下盖

Lacia，ising-max-02。使用 03 [排全一 (1)][exclude]（df1aa95e）、[两腿 (1)–(4)][both]（68873a29）、[正代表递推 (1)][iterate]（820b7969）、[全偶短带 (1)][even]（Git blob b34a895d542f）和[全奇短带 (1)](../glancing/uniform.md)（2442d899）。这些均取题定模型和其候选上游。本页的小改进在采用全自旋短带之后才可作，不拿它倒推短带。

## 单份正质量

写 $E(s)=\mathbf1_{0<M\le s}$，$L(r)=\mathbf1_{\Lambda\le r}$。存在 $\delta>0$、$C$ 对所有实际切线、正质量内部两翻号部一致，使
$$
                         \|E(s)L(r)\|\le C(rs)^\delta .             \tag{1}
$$
偶部由全偶短带，奇部由全奇稿的秩一项、余项及滑动下幂，$\delta$ 可取小于 $\delta_-$ 和 $1/2$ 的任一正数。令 $\varepsilon>0$ 充分小，使 $C\varepsilon^{2\delta}\le1/2$。在外变量 $b>0$ 纤维同时用 $s=\varepsilon\sqrt b,r=\varepsilon/\sqrt b$。对单位波 $z$，
$$
         \|(1-E(s))z\|+\|(1-L(r))z\|\ge 1/2 .
$$
因此在整个非真空空间上，写 $P_0=k/\sqrt b,\ X_0=\sqrt b\,Y,\ 2ab=M^2+k^2,\ Q=b(Y^2+\Lambda^2)$，有
$$
       a+Q/2\ \ge\ (P_0^2+X_0^2)/2+\varepsilon^2/16
                 \ \ge\ (1/2+\varepsilon^2/16)I.                   \tag{2}
$$
更有用的是它的**有界截断**版本。将第一式中 $M^2/b,\ b\Lambda^2$ 均取和 $\varepsilon^2$ 的较小值后同一余量仍成立，只须分别在两个高端投影上用 $\varepsilon^2$ 下盖。

## 在真二次荷的传递内保持严格余量

$X_i\to_\omega X$，$\mathcal T_n$ 取物理能量、真二次荷和纵推进各自谱紧部分，$P$ 为 03 两楔支撑。对 $z\in\mathcal T_n\ominus\mathcal H_X$，$b>0$，在极限型上有
$$
              \boxed{\quad h[z]\ge\|z\|^2+
                (\varepsilon^2/8)\|Pz\|^2,\qquad h=a+Q/2 .\quad}    \tag{3}
$$
$\ker P$ 部分用正代表递推稿 (1)。在 $P$ 部分取排全一稿证明中同一慢倍率、同一等距输出 $\zeta$。其 $a_\Sigma,Q_\Sigma$ 均谱紧，且 $h[z]\ge(a_\Sigma+Q_\Sigma/2)[\zeta]$。两份各自的原列真空投影均可删去。两腿稿 (3) 于每份只用了 $P_0^2,X_0^2$ 传入的外轴。现在在同一联合谱中，$2a_\Sigma$ 端可在两轴动量平方之外保留两份 $\min(M_i^2/b_i,\varepsilon^2)$，$Q_\Sigma$ 端同理保留两份 $\min(b_i\Lambda_i^2,\varepsilon^2)$。它们分别与所在一侧强对易。用连续有界的外轴截断，先取原列极限再增至全轴，每份内部两项和除二仍有 $\varepsilon^2/16$ 的余量，因它们从头到尾有界且 (2) 的截断版逐项成立。即使第二腿的 $b_i$ 趋零，这个余量不变。外轴按两腿稿的 Weyl 下盖各给 $1/2$，得 (3)。

因此在整个物理强副本外，任何取到一的振子波只能在 $\ker P$。此结论未将 03 [纵向分裂 (2)][split] 的两个测量轴当成两份原物理空间；那里的两个内部余量尚无 (1) 可引。

[exclude]: ../../20261211-ising-c4-03-even-channel/remote/exclude.md
[both]: ../../20261211-ising-c4-03-even-channel/remote/both.md
[iterate]: ../../20261211-ising-c4-03-even-channel/cone/iterate.md
[even]: ../../20261211-ising-c4-03-even-channel/cone/even.md
[split]: ../../20261211-ising-c4-03-even-channel/cone/split.md
