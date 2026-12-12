# 从反向零旋转到静止自旋

采用[反向旋转](rotation.md)的记号及[任意自旋稿](../global/angle.md#内部表示)的正质量诱导表示。记 $G=bY$ 是保持 $u$ 的零旋转，此处 $G$ 不带剖面下标，$B$ 为推进。静止系 $SO(2)$ 的自旋算子记作 $S$，本页可取两个转向之一。置
$$
                         J=MS .
$$
在非正质量部分将 $J$ 取零。本页只使用正质量上的公式。所有谱投影及函数 $T(J,M)$ 与正时向连通 Poincaré 群强对易。

## 半阶估计

若 $\psi,b\psi\in\operatorname{Dom}|N|^{1/2}$，$\psi$ 在 $B,k,G$ 域，$\psi,G\psi$ 在 $\sqrt a$ 域，且 $\psi\in\operatorname{Dom} b$，则
$$
 \boxed{\quad
    \||J|^{1/2}\psi\|^2
    \le \||N|^{1/2}b\psi\|\,\||N|^{1/2}\psi\|
         +\|k\psi\|\,\|B\psi\|+
                 \|\sqrt a\psi\|\,\|\sqrt a G\psi\| .\quad}          \tag{1}
$$
其中
$$
     \||J|^{1/2}\psi\|^2=
       \sum_j |j|\int M\,\|\psi_j(b,k,M)\|^2\,\frac{db}{b}\,dk\,dM .
$$
无需把 $S$ 或 $J$ 的一阶域作为输入。

**核验。** 在适配坐标中 $B=-i b\partial_b$、$G=i b\partial_k$，$N$ 的轨道部分为 $i(k\partial_b+a\partial_k)$。确认内部部分可直接取 Pauli–Lubanski 标量
$$
                     J=bN+kB-aG .                                  \tag{2}
$$
其轨道导数相消。该线性组合在动量 $p$ 的无穷小作用固定 $p$，在静止点 $k=0,b=a=M/\sqrt2$ 时为 $M$ 倍的空间旋转。一般点由保持第一根零轴的推进与剪切搬运，组合的系数随动量按相同方式搬运。具体地，推进将 $b,k,a$ 变为 $e^s b,k,e^{-s}a$，$N,B,G$ 变为 $e^{-s}N,B,e^sG$。剪切 $e^{itG}$ 将 $b,k,a$ 变为 $b,k-tb,a-tk+t^2 b/2$，$N,B,G$ 变为 $N+t B-t^2 G/2,B-tG,G$，逐项代入保持 (2)。由此 (2) 是取相应转向的 $MS$。公式先在质量、动量紧支、有限自旋的光滑波上使用，伴随顺序无额外项，因为 $[N,b]=ik,\ [B,k]=0,\ [G,a]=ik$。另一转向只差总号，不改变 (1)。

取 $P=\mathbf1_{M\ge\epsilon}\mathbf1_{|J|\le L}\operatorname{sgn}J$，再用光滑实截断 $\chi_R=\chi((a+b)/R)$，$\chi$ 在零附近为一，紧支于有限能段。令 $\eta=\chi_R P\psi$。则
$$
 \langle JP\chi_R\psi,\psi\rangle
   =\langle b\eta,N\psi\rangle+\langle k\eta,B\psi\rangle
                       -\langle\sqrt a\eta,\sqrt a G\psi\rangle .    \tag{3}
$$
第一项用 $N$ 的半阶配对。事实上 $\eta$ 的 $b$ 与 $M$ 有正下界，各动量有上界，自旋有界。$B,G$ 域使它的 $b,k$ 局部一阶弱导数二次可积，因而可在该紧区稍微扩大后用 $b,k$ 光滑化，将 (2) 以伴随顺序移到 (3) 的第一槽。此处 $N$ 只需 (2) 在有限自旋上的一阶微分式。对能量截断有 $\|[N,\chi_R]\|\le C$，因为 $|k|\le a+b$。故 $\chi_R$ 在 $N$ 图范数上统一有界且强趋恒等，插值再用稠密性得半阶图中也强趋恒等。先令 $R\to\infty$，再用 $P$ 在所有上述图域上都是压缩，得左侧的截断自旋矩受 (1) 右端控制。送 $L\to\infty,\epsilon\downarrow0$ 即得 (1)。

## 用于紧支剖面

对[反向旋转 (1)](rotation.md) 的具体测试 $x$ 和紧支光滑 $f$，取 $\psi=H_f x$。因 $bH_f x=H_f b x$，而 $b x$ 仍由紧局域平移导数和带固定指数的推进 Gaussian 给出，两个 $N$ 半阶条件成立。$G$ 强对易 $H_f$，且 $Gx$ 同样是上述测试，故 $\sqrt a$ 的条件由 [02 的图估计](../../20261211-ising-c4-02-entropy/audit/disjoint.md#输入的形式) 成立。横移与推进共轭给 $[k,H_f]=-iH_{f'}$，$i[B,H_f]=H_f$，故其余域条件也成立。因此
$$
             \sum_j |j|\int M\|(H_f x)_j(b,k,M)\|^2
                                \frac{db}{b}\,dk\,dM<\infty.        \tag{4}
$$
这只在所列具体测试族上给出。若把 $f$ 换成二次剖面或把 $x$ 换成非平方可积的调和波，须另取估计，不能由 (4) 直接断言 [调和内积稿 (6)](../wave/gram.md)。
