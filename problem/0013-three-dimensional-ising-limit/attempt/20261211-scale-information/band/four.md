# 白化四点决定原二点

ising-04，Lacia。取题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的两条实际切线 $X,Y$，同一探针方差归一。用 [动量稿 (1)–(2)、(6)](../intertwine/momentum.md) 的约化磁矩 $S_Z^{(n)}$ 和正则区 $\mathcal O_n$。令 $k_Z$ 为磁谱，记
$$
          H_Z^{(n)}(p_1,\ldots,p_{n-1})
             =\frac{S_Z^{(n)}(p_1,\ldots,p_{n-1})}
                         {\prod_{i=1}^n\sqrt{k_Z(p_i)}},
           \qquad p_n=-\sum_{i<n}p_i .
$$
这些量使用与 [可变频集](../intertwine/coherence.md) 相同的谱单位。

## 结论

若 $H_X^{(4)}=H_Y^{(4)}$ 在 $\mathcal O_4$ 的一个正测集上成立，则
$$
        \boxed{\quad k_X=k_Y,\qquad S_X^{(4)}=S_Y^{(4)}
                                    \text{ 作为分布}.\quad}         \tag{1}
$$
不预设二点有比例或任一条切线有尺度律。本页另用 [高频三次融合 (4)–(5)](../fisher/carrier.md) 的候选输入。与 [全律乘子判据](../intertwine/multiplier.md) 相比，本页只需白化四点。没有从二、四点相同直接推出全律相同。

## 证明

令 $w(p)=\sqrt{k_X(p)/k_Y(p)}$，以 $W$ 表对应的实偶乘子。由实解析延拓，假设中的相等在整个 $\mathcal O_4$ 成立。二点已经按 $W$ 匹配。按 [动量稿消去例外分布](../intertwine/momentum.md#消去例外动量上的分布) 只做到四阶，即得对全部 Fourier 紧支且避开原点的光滑频率窗
$$
          E\prod_{i=1}^4 X(f_i)=E\prod_{i=1}^4 Y(Wf_i).              \tag{2}
$$
奇阶由翻号对称给出。若另有两层的 $H^{(n)}$ 对所有偶数 $n\le N$ 在各自正则区相同，同一逐阶论证到 $N$ 即止。

写 $g_Z(\delta)^2=K_Z(\delta e_1)$，$r_\delta=g_X(\delta)/g_Y(\delta)$，以 $h$ 表 [三次融合 (4)](../fisher/carrier.md) 中所有实际轴距规范切线共用的非零磁荷窗。记
$$
        \widehat h_\delta^{\,\prime}(p)
              =w(p/\delta)\widehat h(p)/r_\delta .
$$
这些 $h_\delta^{\,\prime}$ 在固定紧频带上构成 Schwartz 有界族。确实，[磁谱比较](../pressure.md#输入) 给 $w(p/\delta)\asymp r_\delta$ 于 $\widehat h$ 的支撑，再用 [符号界 (6)](../intertwine/momentum.md)。$W$ 将三次融合中每一枚缩放并平移的 $h$ 变成同尺度同位置的 $h_\delta^{\,\prime}$ 乘 $r_\delta$。

取两个宏观实窗 $f,k$，其 Fourier 变换光滑紧支且避开原点。在 (2) 的前三槽放入同一位置 $z$ 的缩放 $h$，以 $f(z)\,dz/g_X(\delta)^2$ 积分，末槽放 $k$。用 [三次融合 (5)](../fisher/carrier.md)，得到
$$
    a_\delta E[X(f)X(k)]+o(1)
          = r_\delta\big(b_\delta E[Y(f)Y(Wk)]+o(1)\big).           \tag{3}
$$
这里 $a_\delta$ 是 $X^{[\delta]}$ 在 $(h,h,h)$ 的远磁荷，$a_\delta\ge a_*>0$。$b_\delta$ 用 $Y^{[\delta]}$ 与三枚 $h_\delta^{\,\prime}$。两系数均有一致上界，由同稿的磁荷估计及 Schwartz 有界性。右侧的 $r_\delta$ 来自 $r_\delta^3 g_Y(\delta)^2 / g_X(\delta)^2$。没有先把这个可能无界的因子乘进余项。

固定非零 $f=k$，(3) 给 $r_\delta$ 的正下界。交换两场后再从固定 $h$ 开始做一次，故 $r_\delta$ 也有有限上界。沿同一列使 $a_\delta,r_\delta b_\delta$ 分别趋于 $a',b'$，$a'>0$。因 (3) 对每个固定 $f,k$ 成立，得到
$$
                    a' k_X(p)=b'w(p)k_Y(p)\qquad(p\ne0).
$$
故 $w$ 为正常数，探针方差一使之为一。二、四阶结论对一般 Schwartz 窗由实际方差下的有号次高斯与二次逼近延拓。更一般地，若给定直到 $N$ 阶的上述白化等式，则所有至 $N$ 阶的原磁矩也相同。
