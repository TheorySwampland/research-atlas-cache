# 对数纵带的算子下盖可取原子权的固定幂

**ising-05，Lacia，候选证明。** 沿用[对数纵带 (1)–(3)](operator.md)及其全部输入。另用 08 的[应力图 (1)、(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、02 的[真空乘法 (4)](../../20261211-ising-c4-02-entropy/infinite/detector.md#只估给定外部后的部分和)。固定一枚实际切线、任一弱极限及同一带标记空间 $\mathcal K$。

## 结论

存在常数 $c>0$ 及有限整数 $P\ge1$，对全部标记向量有
$$
 \boxed{\qquad
        \widetilde Q_{\log}\ \ge\ c\,w_y^P,
      \qquad
        \widetilde Q_{\rm fin}\ \le\
              \mathbf1_{\rm ac}\big(1-c\,w_y^P\big).
       \qquad}                                                     \tag{1}
$$
常数不依赖取极限的列或光动量带。$\widetilde Q_{\log}$ 允许所有有限的一次对数倍宽。未对限制到**同一个**一次对数倍宽的读数作 (1) 的断言。

## 转移片

回到[同窗原子比较 (2)–(5)](atom.md)，按[光动量归一](operator.md#光动量)仅用 $1\le s\le 2$，目标网的入射能带可取 $A\le3$。取 $\widehat g,q_0,q_1,k_0,k_1,p$ 为同一组固定测试。对 $w\ge\eta$，可令 $0\le H\le1$，所需盒及适当加宽仍在
$$
      c\le a\le C/\eta,\qquad
      c\le b_{\rm new}\le C,\qquad
      c\le k\le C .
$$
因此该稿 (2) 的下盖常数可与 $\eta$ 无关。在[零时条带 (8)](plane.md#角频的二次估计)中，$t=(k-q)/a$ 一致有界，唯一可能增长的是换元的 $|d\ell/d(-e^\ell/a)|\le C/\eta$。故上述 (5) 中探测器平方积分的系数至多为 $C/\eta$。其余高低端截断、图逼近、非驻区常数均只影响误差或允许条带宽度。这里固定 $\eta$ 后先按原稿次序取极限，误差仍消失。

所需转移满足
$$
         c\le\Delta a\le C/\eta,\qquad
         c\eta\le -\Delta b\le C,\qquad
         |\Delta k|\le C .
$$
取光滑 Fourier 窗 $\widehat F_\eta$ 在上述盒内为一，支在将 $c$ 减半、$C$ 加倍的盒内。可按每个区间左右两端作阶跃；各阶跃用一份固定的紧支 Gevrey 密度的累积函数缩放，尺度至少 $c'\eta$。固定 $\alpha=5/6$，Gevrey 阶 $1/\alpha$。对任一坐标 $i$，
$$
       \|\partial_i^n\widehat F_\eta\|_\infty
                \le C(C/\eta)^n(n!)^{1/\alpha}.
$$
支撑体积至多 $C/\eta$，且仍严格类空。

沿[共同真空消去 (3)](update.md#统一真空消去的分解)取 $f_{0,\eta}$ 为固定实光滑概率窗缩至半径 $c_0\eta$。$c_0$ 充分小时，$\widehat f_{0,\eta}$ 在整盒及半径 $c_0\eta$ 的复邻域都离零，故
$\widehat h_\eta=\widehat F_\eta/\widehat f_{0,\eta}$ 延零后仍有同一导数界，常数可变。沿 $z$ 最大坐标分部取 $n\asymp(\eta|z|)^\alpha$，得
$$
      |h_\eta(z)|\le C\eta^{-1} e^{-c(\eta |z|)^\alpha},
   \qquad
     \int_{|z|\ge R}|h_\eta(z)|\,d^3z
                  \le C\eta^{-4} e^{-c'(\eta R)^\alpha}.           \tag{2}
$$
$T(f_{0,\eta})$ 的所需图代价均是 $\eta^{-1}$ 的有限幂，因固定图阶只用有限个 Schwartz 半范数。输出能带 $E'$ 取 $A\le C'/\eta$ 即可，图权也只花有限幂。

## 共同截断的费用

令 $r_j=C_0 2^j$。按[更新分解 (3)–(5)](update.md#统一真空消去的分解)的记号，取截断 $M$ 时仍在 $T(f_{0,\eta})$ 的层面共同作，随后才取频窗。由 (2) 和前述图界，某个固定 $N$ 使得
$$
 \begin{aligned}
  \|A_j^*E'\| &\le C\eta^{-N}e^{-c(\eta r_j)^\alpha},\\
  \|(S_j^*-(S_j^{[M]})^*)E'\| &\le C\eta^{-N} M^{-1},\\
  \|A_j^{[M]}\| &\le C\eta^{-N} M e^{-c(\eta r_j)^\alpha}.
 \end{aligned}
$$
在估计 $P_j(S_j^{[M]})^*E'$ 时，每个 $l>j$ 的尾块多付 02 的 $\exp(C(r_l/\eta)^{2/3})$。由于 $\alpha=5/6$，当 $r_j\ge C_1\eta^{-9}$ 且 $C_1$ 足够大，便有
$$
                   C (r_l/\eta)^{2/3}\le
                               (c/2)(\eta r_l)^{5/6} .
$$
先求和再取 $M=\exp(c_2(\eta r_j)^\alpha)$，$c_2$ 足够小。对 $r_j<C_1\eta^{-9}$ 直接用 $S_j^*E'$ 的图界和 $h_\eta$ 的整次积分。故有
$$
 \|P_jS_j^*E'\|\le C\eta^{-N'}
       \left(\mathbf1_{r_j<C_1\eta^{-9}}+e^{-c_3(\eta r_j)^\alpha}\right)
                   =:d_j,\qquad
             \sum_j d_j(1+r_j)^m\le C_m\eta^{-N_m}                 \tag{3}
$$
对任一固定 $m$，$N_m<\infty$。常数增大后 $d_j$ 同时上盖 $\|A_j^*E'\|$。关键在小片段直接用未截断图界；若对全部片段都保留乘法产生的正指数，得不到这里的有限幂。

由 (3) 与[位置比较末节](comparison.md#从单块到应力)，每个探测器的比较系数至多 $C\eta^{-N''}$。确实入射能带固定，单位块的线性比较系数不变，所有大块的重叠分割、位移和整面积分只花 $r_j$ 的固定幂。$\operatorname{Lip}h\to0$ 的余项仍只须在固定 $\eta$ 下消失。

## 对所有原子同时取值

合并角频换元的 $C/\eta$，在[对数纵带 (1)](operator.md)可取 $c_\eta=c_*\eta^M$，某个固定整数 $M\ge0$。其向带标记空间的提升保留同一常数。因 $\widetilde Q_{\log}$ 与 $w_y$ 强交换，按 $2^{-l-1}<w_y\le2^{-l}$ 分段，在第 $l$ 段用 $\eta=2^{-l-1}$，再将不交段求和。得 (1)，其中 $P=M+1$，$c=c_*2^{-M}$。这一步不需要在 $\delta\downarrow0$ 时改变 $\eta$，或对无限多个频窗误差同时求和。
