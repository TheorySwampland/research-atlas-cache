# 极限样本原子方向的能量没有逃逸

Lacia，ising-06。采用[高质量测试 (1)–(7)](gradient.md)。另用 07 的[比值密度 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/slope.md)（Git blob `9c685f55`）和[两种迭代极限 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/iterated.md)（`92979ecf`）。仍取伸缩不变概率及上述候选前提。这里的迭代仅用先增大调和参数、再增大调制参数的一种次序，且只在有限质量比中取极限。

同一原子消去也见 07 [逃逸导子 (8)](../../20261211-ising-c4-07-radial-comparison/commutator/escape.md)。本页给出按样本函数选取位置小窗的证明，随后把结论用于[移动入射波的分位数相位](quantile.md)。

## 结论

沿用 (1) 的 $\omega$。记
$$
       z(\eta,x)=\eta(\{x\}),\qquad a(\eta,x)=\mathbf1_{z(\eta,x)>0}.
$$
零样本上 $z=a=0$。$z$ 为可测函数，可用逐渐缩小的连续位置窗读取。则[梯度压缩 (6)](gradient.md#局部化)满足
$$
        \boxed{\qquad \mathcal D(a V)=0\qquad(V\in L^2(\omega)).\qquad} \tag{1}
$$
这里的原子属于极限测度 $\eta$。$\eta$ 无须是纯原子的，也无须有确定的正原子下界。特别允许一次读数的余量 $d$ 非零。

## 一份辅助调制

令 $g\in C_c^\infty(E)$ 实，$k>0$。在此节最后令 $k$ 沿与 $r_n$ 相同的实数列趋于无穷。下面对每个固定的 $k$ 先用 $r_n\to\infty$，等价地先取所选超极限。写
$$
        P_k(\eta)=\eta(e^{ikx}g),\qquad
        P_{k,b}(\eta)=\int e^{ikx}g(x)b(\eta,x)\,\eta(dx),
$$
其中 $b(\eta,x)=\sum_{l=1}^m F_l(\eta)b_l(x)$ 实，各 $F_l$ 是[可用乘子](gradient.md#高质量测试)，$b_l$ 光滑紧支。按实、虚两份柱函数在复化的梯度空间中有
$$
    k^{-1}\partial P_{k,b}
               =i e^{ikx}g(x)b(\eta,x)+O_{L^2(\omega),b,g}(k^{-1}).
                                                                    \tag{2}
$$
确实对 $b_l,g$ 的导数只用 $\beta_1$，对 $F_l$ 的导数另乘 $\eta(e^{ikx}g b_l)$，模由大窗读数支配。固定多次矩即够。

取 $D>1$，$0\le l_D\le1$ 为光滑函数，支在 $[0,D]$，在 $[0,D/2]$ 上为一。定义
$$
     Q_{n,k,D}=k^{-1}A_n^{1/2}l_D(A_n^{1/2}/k),\qquad
     I_D=\int_{z>0}|g(x)|^2 l_D(z^{-1/2})^2\,d\omega .
$$
由 07 迭代稿 (1) 得
$$
     \lim_{k\to\infty}\lim_{n\to\infty}
     \sum_{P\in\{\Re P_k,\Im P_k\}}\|Q_{n,k,D} P(\eta_n) Z_n\|^2
                = I_D.                                               \tag{3}
$$
具体地，两份实读数的平方和等于正负调制的两份平方范数的平均。$A_n^{1/2}/k$ 与 $M/(kr_n)$ 的差至多 $1/k$，对整个有界连续窗 $s^2l_D(s)^2$ 作此替换时，模连续性和普通范数一致有界使误差趋零。若保留 $A_n$ 中的一，则固定 $k$ 用同一稿的第一层公式代入 $s\mapsto\sqrt{s^2+k^{-2}}$ 即有内层极限。外层对 $k$ 取上述共同子列。迭代稿的标记测度是 $(x,z)_*\omega$，普通权多一份 $z$，测试中的 $s^2=z^{-1}$ 将之消掉。这里没有使用单个符号下的质量二次矩极限。

## 以样本权选取相应的能量

对固定 $b,k$，普通范数中的替换误差为
$$
 \begin{aligned}
  &\lim_n \sum_{P\in\{\Re(P_k-P_{k,b}),\Im(P_k-P_{k,b})\}}
                           \|P(\eta_n) Z_n\|^2\\
  &\hspace{12mm}=\int\left|\int e^{ikx}g(x)(1-b(\eta,x))\,\eta(dx)\right|^2
                                                    d\Pi(\eta) .
 \end{aligned}
$$
由大窗平方加权的弱收敛即可，因为权至多为固定二次且在样本零附近可先截去小质量。$k\to\infty$ 时右边趋于
$$
             J_b=\int |g(x)|^2 z\,|1-b(\eta,x)|^2\,d\omega .        \tag{4}
$$
确实展开后在 $x\ne y$ 的部分由固定紧集内的 $C_{g,b}\beta_2$ 支配。根据 07 比值稿 (1)–(2)，该部分对二维 Lebesgue 测度绝对连续，沿 $x-y$ 的 Fourier 积分趋零。对角直接给 (4)。

对 $P_{k,b}$ 的两份实读数分别用[高质量测试 (4)](gradient.md#高质量测试)，在有限段扣去 $k^2 Q_{n,k,D}^2$。以 $k^2$ 除后，结合 (2)–(4) 与 $\|Q_{n,k,D}\|\le D$，得到
$$
   \limsup_{k\to\infty}
        \|\mathcal D(e^{ikx}g b)\|^2
       \le \int |g b|^2 d\omega
                      -\big(\sqrt{I_D}-D\sqrt{J_b}\big)_+^2 .        \tag{5}
$$
这里每次的 $k,D$ 相对于 $n$ 是固定的，故所扣谱段在 (4) 的允许范围内。

在 $g$ 支撑上，$(1+z)d\omega$ 为有限测度，因为 $z$ 部分的质量由 $\beta_2$ 的对角给出。上列张量 $b$ 在此空间的 $L^2$ 中稠密，由位置紧支逼近及可用乘子生成样本 Borel 代数得到。取 $b\to a$，则 $J_b\to0$，且 (5) 左边的范数误差对 $k$ 一致至多 $\|g(b-a)\|_\omega$。故先固定 $D$ 作此逼近，再送 $D\to\infty$，得
$$
     \lim_{k\to\infty}\|\mathcal D(e^{ikx}g a)\|=0 .                 \tag{6}
$$
此处右边两项相消所需的等式是 $\lim_D I_D=\int |g|^2 a\,d\omega$。靠近零标记的那一项没有放入等式任一侧。按同一压缩性，(6) 对任意紧支有界 Borel 位置函数 $g$ 成立。

## 移除辅助相位

只允许在 $\mathcal D$ 外提取依赖 $\eta$ 的系数。为此，取一个有界离零区间 $I$。在其内选取一枚可测原子 $x_*(\eta)$，允许在某个样本事件外不作选择。可以按原子质量二幂段和位置顺序作可数张这样的表，因为每个固定正质量下界在紧集上仅留下有限多枚。记所选事件为 $H$。对 $g$ 如 (6)，取细胞直径至多 $\delta$ 的有限 Borel 分割 $I=\bigsqcup_j I_j$，考察
$$
      V_{k,\delta}(\eta,x)
        =\sum_j\mathbf1_{H,\ x_*\in I_j}e^{-ik x_*}
                    e^{ikx}g(x)\mathbf1_{I_j}(x)a(\eta,x).
$$
由[梯度压缩 (6)](gradient.md#局部化)最后一式及 (6)，对每个固定分割都有 $\|\mathcal D(V_{k,\delta})\|\to0$。另一方面 $V_{k,\delta}$ 与 $\mathbf1_H\mathbf1_{x=x_*}g(x)$ 的差，模至多 $\|g\|_\infty\mathbf1_{H,\,0<|x-x_*|\le\delta,\,x\in I}$，按 $\omega$ 的二次范数随 $\delta\downarrow0$ 一致趋零。故 $\mathcal D$ 消去每份这样的单原子读数。再用样本乘子、可数分割和 $L^2$ 逼近，得到 (1)。

**范围。** (1) 只消去原子方向。即使 $\mathcal D$ 在这部分为零，也没有把样本无原子部分和 $d$ 排除。下一步的[分位数](quantile.md)只在需要的标记上求相位，保留这一限制。
