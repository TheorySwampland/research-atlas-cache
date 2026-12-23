# 从 33 枚 FK 簇的大小给原负四阶一个下界

把原自由盒的总磁化除以其零场标准差，得 \(Y\)，记 \(d_I=3-EY^4\)。将每枚 FK 簇的站数除以同一标准差，从大到小排成 \(a_1,a_2,\ldots\)。不足规定个数时补零。存在一个显式的固定函数 \(\psi\)，对每个有限零场铁磁 Ising 盒都有
\[
                   d_I\ \ge\ E\,\psi(a_1,\ldots,a_{33}).                       \tag{1}
\]
同一个函数在 \(L=128\) 的两批独立自由盒链上给出 \(0.0955\pm0.0241\) 与 \(0.1372\pm0.0259\)。不等式的输入只有 33 枚簇的大小和原二点给出的单位，函数的六个常数在边长 64 的首批链上选定。若在精确临界的一列可用尺度上证明右端大于某个固定的 \(c>0\)，原归一响应就满足 \(r_I(2)\le1-2c/9\)，也得到非高斯子列。这比要求预先识别全部簇的极限分布要弱。[Lee–Yang 单变量响应与无限格](terminal-response.md) · [固定函数和两批数据](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/fk-contact-frozen-result.json)

| \(L\) | 首批自由盒 | 独立自由盒，同一 \(\psi\) |
| ---: | ---: | ---: |
| 16 | \(0.1632\pm0.0085\) | \(0.1547\pm0.0033\) |
| 32 | \(0.1536\pm0.0089\) | \(0.1421\pm0.0126\) |
| 64 | \(0.1197\pm0.0045\) | \(0.1442\pm0.0132\) |
| 128 | \(0.0955\pm0.0241\) | \(0.1372\pm0.0259\) |

误差是删除独立整链并重算原二点单位所得的一倍标准误。每批每尺寸四条链，\(L=128\) 每链 2048 份记录，其余尺寸每链 8192 份，温度取 \(\beta=0.221654626\)。右栏的模拟种子、边抽取次序均与训练组独立。两列均条件于已选函数。数字是总体期望的估计。[零场原始采样](../script/fk-contact-sample.py) · [固定公式的复算](../script/fk-contact-frozen.py)

## 为什么可以舍去其它簇

在各站独立放置 Poisson 种子，一枚大小 \(a\) 的簇至少碰到一枚的概率为 \(q(a)=1-e^{-8a}\)。在真正修改端只给这些簇的号施场。其归一化负四阶下盖 \(d_I\)。条件于簇大小，是否碰到种子在不同簇间独立，着色也独立。因此修改端的负四阶是
\[
 E\sum_i(3q_i^2-q_i)a_i^4-3\operatorname{Var}\Big(\sum_iq_i a_i^2\Big).        \tag{2}
\]
选择最大的若干枚只用于估计这个已能回传的终点。[回传不等式及可配准余图二点的模型](fk-contact-return.md)

固定 \(k=32,\ b=a_{33},\ q=q(b)\)。以下量全由前 \(k+1\) 项决定，
\[
 S=\sum_{i\le k}a_i^2,\quad W=\sum_{i\le k}a_i^4,\quad
 u=\sum_{i\le k}q_i a_i^2,\quad f=\sum_{i\le k}(3q_i^2-q_i)a_i^4.
\]
以 \(R=\sum_{i>k}a_i^2\) 表示未知部分。它的均值 \(ER=1-ES\) 已由原二点给定。令 \(T=S+R\)。给定原簇的 \(T\) 就是 \(Y\) 的条件二阶矩，故 \(ET^4\le E Y^8\le105\)。原 Ising 的 \(d_I\ge0\) 与着色恒等式给 \(3(ET^2-1)\le2E\sum_i a_i^4\)，而尾部四次质量至多 \(b^2R\)。由此严格得到
\[
 E\{R^2+(2S-2b^2/3)R\}\le E[1+2W/3-S^2].                                \tag{3}
\]
这里只用原模型负四阶累积量的非负性。

取下列固定参数，次序是 \(m,c,\alpha,\gamma,\epsilon_1,\epsilon_2\)，
\[
                  (0.858,\ 0.334,\ 0.502,\ -0.523,\ 0.001,\ 0.00005).
\]
置 \(z=\min(q,c)\)，\(H=b^2+6(u-m)_+\)，\(v=zH-\alpha(2S-2b^2/3)-\gamma\)。所用函数是
\[
\begin{aligned}
 \psi={}&f-3(u-m)^2-\alpha(1+2W/3-S^2)-\gamma(1-S)\\
        &-\frac{(v_+)^2}{4(\alpha-3z^2)}
         -\frac{(q-z)^2H^2}{4\epsilon_1}
         -\frac{9(q^2-z^2)^2}{4\epsilon_2}
         -3\epsilon_1-105\epsilon_2.                                       \tag{4}
\end{aligned}
\]
证明只需付一次未知尾部。它对 (2) 中首项的负贡献至多 \(q b^2R\)，对条件方差的加数在 \([0,qR]\)。用围绕常数 \(m\) 的二阶矩上盖方差后，两项合计费用至多 \(E[qHR+3q^2R^2]\)。先把 \(q\) 取到 \(z\)。利用 (3) 和 \(ER=1-ES\)，剩余逐记录的最大费用至多
\[
 \sup_{R\ge0}\{vR-(\alpha-3z^2)R^2\}=(v_+)^2/[4(\alpha-3z^2)] .
\]
\(\alpha>3c^2\) 确保分母为正。换回完整 \(q\) 时付两项 Young 不等式，分别用 \(ER^2\le3\) 和 \(ER^4\le105\)。相减恰得 (4)。训练只用于挑这些常数，(1) 对给定常数是确定性推论。

在允许按各尺寸的总体矩另选上盖参数的对照中，\(L=128\) 首批只取 17 枚时得到 \(0.0198\pm0.0260\)，取 33 枚为 \(0.1045\pm0.0261\)，取 65 枚为 \(0.1367\pm0.0265\)。这同时显示了这次处理小簇所花的实际判别力。对统一的尺度命题，(4) 已把所有调参冻结。现有 \(3/2\) 结果给总磁化单位及选尺，尚未给出这些尺度上 (4) 的统一正均值。[各个截断的计算](../script/fk-contact-rank.py) · [首批结果](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/fk-contact-rank-result.json) · [另批结果](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/fk-contact-rank-confirm-result.json)

若在一列上最大归一簇质量趋于零（依概率），前 33 个质量一同趋零。由 (4) 及原磁化的 Wick 偶矩界可传递期望，此时右端趋于 \(\psi(0,\ldots,0)=-2.3320\)。因此沿旧的好尺度证明固定正均值还包含一个实际几何要求，要有宏观簇，并控制它与其它大簇的质量如何共同波动。[旧的大小簇分支](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/free-cluster-cut.md)
