# 热扰动的两侧稳定性

假设[正场热导数](killed.md)所需的好半径无界。取任意实半径列 $R\to\infty$ 满足 $w_R\le K$，记号同[正场估计](../field/positive-field.md)。设 $T$ 固定，$|\beta-\beta_c|\le T/u_R$。以下比较用同一个临界方差归一化。

* $m_\beta(0+) = o(\sqrt{v_R})$。对任意固定 $t>0$，$m_\beta(t b_R)-m_{\beta_c}(t b_R)=o(\sqrt{v_R})$，实紧场强区间上的 $R^3[P_\beta(t b_R)-P_{\beta_c}(t b_R)]\to0$，压力各自扣除零场值。
* 在全空间临界自由态和温度 $\beta$ 的零场自由态、正相、负相或任意 Gibbs 态之间，各固定 Schwartz 窗的联合磁化律之差弱趋零，所有固定混合矩之差趋零。若考虑归一化磁场本身，各列沿相同子列有相同的场律聚点。

因此在方差归一二点唯一的分支上，采用 t13d 幂改进后，上述结论在**全部半径**成立。实际比较不要求二点唯一。在亚临界侧，旧稿[真实热流](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/thermal-operator-weight.md)已处理全部尺度的 $O((R^3B_R)^{-1/2})$；[接线窗](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-fk-geometry/work/thermal-wired-window.md)将小扰动延至有序侧时使用了接线臂上界。这里处理任意固定 $T$ 的有序侧，未用接线臂假设。

## 先加均匀场

先在任意足够大的周期环面计算，最后才取热力学极限。对每个固定 $R,t>0$，可令环面充分大，使 $m_{\beta_c}(2t b_R)\le C_K\sqrt{v_R}(t^{1/3}+t^{1/5})=:M$，见[单层估计 (1)](../field/positive-field.md)。以下 $m,\chi$ 暂指有限环面。令 $\varepsilon_R$ 为 $\partial_\beta m/(m\chi)$ 在上述温区及 $[t b_R,2t b_R]$ 上的上界，环面边长至少为 $R^2$ 且充分大。由[热导数 (1)](killed.md)，$\varepsilon_R\to0$。对 $\beta\ge\beta_c$，从场 $2t b_R$ 起，随 $\beta$ 以斜率 $-2\varepsilon_R M$ 下降，必要时略增 $\varepsilon_R$ 保证正数。场总降幅为 $o_t(b_R)$，因为 $\sqrt{v_R}/u_R=b_R$。在 $m\le M$ 期间沿路径磁化非增，故到终点仍有 $m\le M$。降到固定场 $t b_R$ 也有此界，冷侧直接用单调性。由 GHS，
$$
             \chi\le m/(t b_R)\le C_{t,K} u_R.
$$
在固定场下积分 $\partial_\beta m\le\varepsilon_R m\chi$ 得磁化差结论。先取热力学极限，再让 $R\to\infty$，最后由 $t\downarrow0$ 得自发磁化的界。通过对 $t$ 积分并用单调包络得到压力结论。

## 再比较磁窗的二阶矩

取任意非负偶概率权 $f$，$\|f\|_\infty\le C/R^3$。由 $Q=C+m^2$（此式 $C$ 表示截断二点）有
$$
 \sup_{j,z}\sum_b f(b-j)Q(z,b)\le m^2+\|f\|_\infty\chi
                   \lesssim_{t,K} v_R .
$$
故[热导数 (7)](killed.md)可取 $d=v_R$。用平移不变性，将热导数中对格键的求和移至物理第一端 $j$，余下三个指定方向的固定边。得到
$$
        0\le\partial_\beta\sum_z f(z)Q(0,z)=o_{t,K}(u_R v_R).
$$
这个小量在上述温区一致，反证只需选出一条违例序列。积分并传至热力学极限给出固定正场下加权二点之差 $o_{t,K}(v_R)$。

对每个温度，从零场自由态加至 $t b_R$，未截断二点增量由 GKS 和 GHS 夹在零与 $m_\beta(t b_R)^2$ 之间（先在有限自由盒中开场，再耗尽）。故先让 $R\to\infty$，再让 $t\downarrow0$，得到零场自由二点的同一 $o(v_R)$ 比较。正场热力学极限使用非零均匀场下的唯一性。测试 $f$ 可先取有限支撑再取极限，环面边长始终允许先按测试放大。

## 从二点传回场

给定非零光滑非负 Schwartz 权 $p$，用 $p(x/R)$ 的自相关（位移为 $z$ 时取 $\sum_x p(x/R)p((x+z)/R)$）除以权重和的平方作 $f$。此权满足上式，故以临界规范计算的方差差为 $o(1)$。对两种零场自由 FK 法作单调耦合，较热力学逆温大的分划合并较小者的簇。给每个父簇的最大 $p$ 质量子簇与父簇相同的公平符号，其余子簇独立赋号。若总质量为 $s$、最大子质量为 $a$，其余子簇质量为 $a_i$，则任意绝对值不超过 $p$ 的窗在此父簇上的条件均方误差至多
$$
          (s-a)^2+\sum_i a_i^2\le 2s(s-a)
             \le 2(s^2-a^2-\sum_i a_i^2).
$$
可先在有限盒使用，按总和的绝对可和性传到无限体。有限组测试取共同光滑正包络，得联合弱比较。自由态的矩一致可积由 Wick 上界得出。任意无限体 Gibbs 态同自由态皆被正负相夹住，单调耦合的归一平均绝对差至多 $C_p m_\beta(0+)/\sqrt{v_R}=o(1)$。正相在非负窗上的正指数矩由 GHS 沿非负源积分、用零场自由态方差及正相均值上盖；负参数由 GKS 或翻号处理。任意 Gibbs 态用夹逼和非负窗分解。共同紧性可用 $p(u)=(1+|u|^2)^{-3}$ 的二阶估计（卷积上界同样适用）及[Hermite 紧性论证](../../20261211-critical-magnetic-path/paper/field.tex)。以上控制的是同一半径在不同温度下的变化，仍须控制临界温度在不同半径下的变化。
