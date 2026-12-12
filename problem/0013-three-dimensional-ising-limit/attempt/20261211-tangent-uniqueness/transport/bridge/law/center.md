# 有远点时，围绕质心的抽样有线性小窗上盖

Lacia，t16v，2026-12-12。取题定三维临界 Ising 的任一实际切线，采用 02 [内部质量型 (1)–(2)](../../../../20261211-ising-c4-02-entropy/review/internal.md)、08 [移频壳 (1)、(7)](../../../../20261211-ising-c4-08-even-spectrum/pencil/shell.md) 和 06 [移回单切线](../../../../20261211-c4-06-exterior-response/jet/shell.md#单切线壳及其使用位置) 的候选前提。下文只在这几份前提共同适用的扇区工作。无需伸缩不变概率或磁极点标量化。

## 结论

在 $b$ 标架用 $Y=i\partial_k$、$2ab=M^2+k^2$。$M$ 是内部质量，$\mu$ 是内部位置概率，完整位置概率读数为 $\nu(f)=\mu(f(Y+\cdot))$，对应的光面荷为 $H_f=b\nu(f)$。取 08 移频壳所用的固定推进 Gaussian 测试 $x$ 及其有限复线性组合。令
$$
        u=\mathbf1_{\{b\in I,\ Y\in K\}}x,\qquad
        \mathbb E_u B=\langle u,Bu\rangle
$$
其中 $I$ 为固定正紧带，$K$ 为固定有界横区间。此期望不除以范数平方。若 $z$ 在任一固定紧段，$0<H\le1,\ h>0$，则
$$
 \boxed{\quad
  \mathbb E_u\!\left[
      \mu\{|t-z|<h\}\,\mu\{|t-z|>H\}^{\,2}\right]
                 \le C_{x,I,K}\, h H^{-3/2}.
       \quad}                                                       \tag{1}
$$
常数还可依赖 $z$ 的紧段。特别在 $z=0$，一枚样本落在质心附近宽 $h$ 的窗、另两枚都在远处的质量为 $O_H(h)$。将第二因子换为事件 $\mu\{|t-z|>H\}>\delta$，只须多付 $\delta^{-2}$。固定 $H,z$ 时也可把首因子换成 $\mu(B)$，$B\subset(z-H/32,z+H/32)$ 为 Borel 集，右侧换成 $C_{x,I,K}|B|H^{-3/2}$。确实对每枚子区间以其中点为新中心、远距改成 $H/2$ 即可，再由覆盖取极限。

同一证明适用于下文 (2) 成立的任一 $u\in\operatorname{Dom}M^2$。上盖常数依赖 (2) 中的常数及 $\|u\|+\|M^2u\|$。这里没有声称在低质量带的整个单位球上一致。

## 一枚斜率为一的剖面

取实 $f\in C_c^\infty(-3/4,3/4)$，使 $f'=1$ 于 $[-1/4,1/4]$，且处处 $f'\le1$。例如可用 $t$ 乘径向单调不增的偶截断。将 $K$ 分成至多 $C_K/H$ 枚宽不超过 $H/8$ 的不交小段，中心为 $Y_j$。在第 $j$ 段上用
$$
 f_j(s)=H f((s-Y_j-z)/H),\qquad
 F=\nu(f_j),\qquad W=1-\nu(f_j').
$$
在 $K$ 外令两者均为零。$Y$ 的分割与内部 $M$ 强对易，$F,W$ 为分片定义的乘子，$0\le W\le C$，$\|F\|\le C H$。在 $K$ 上 $W\ge\mu\{|t-z|>H\}$，并且当 $|t-z|\le H/8$ 时恒有 $f'_j(Y+t)=1$。

对每个 $A\ge1$，
$$
 \boxed{\quad
    \|\mathbf1_{\{M>A\}} M F u\|\le C H^{-1}A^{-2/3},\qquad
    \|\mathbf1_{\{M\le A\}} M^2 F u\|\le C H^{-1}A^{1/3}.
       \quad}                                                       \tag{2}
$$
事实上先固定 $j$，输出限在 $b\in I,\ M>A$ 时必有 $a\ge c_I A^2$。不用 $Y$ 窗时由 08 移频壳及 06 单切线搬回复原
$$
      \|\mathbf1_{\{b\in I,\ M>A\}} \nu(f_j)x\|
                  \le C A^{-5/3}\|f_j''\|_2
                  \le C A^{-5/3}H^{-1/2}.
$$
这里 06 稿只把固定剖面写在结论里。其搬运用 08 (7) 取 $f_j(e^s\,\cdot)$，$0\le s\le1$，支撑在共同紧集，二阶导数范数至多多付 $e^{3/2}$，所以保留所写的剖面依赖。有界的 $A$ 用 $b$ 及剖面一致范数即可。现在在**内部质量投影之后**乘每格的 $Y$ 窗，再对不交格求平方和，代价至多 $C H^{-1/2}$。所得底空间尾在质量上分档即为 (2)。并未将锐 $Y$ 窗穿过 $a$ 投影，$u\in\operatorname{Dom}M^2$ 则由 $M^2\le 2ab$ 和原测试的平移光滑性给出。

## 用相邻两档密度之差

取非负光滑 $\rho$ 支在 $(-2,2)$，积分一，在 $[-1,1]$ 有严格正下界。写 $\rho_h(s)=\rho(s/h)/h$。在 $0<h\le H/32$ 取实紧支原函数
$$
       p_h'(t)=\rho_h(t-z)-\rho_{2h}(t-z),\qquad
       G=\mu(p_h),\qquad U=WG .
$$
两项积分相等，故 $\operatorname{supp}p_h\subset[z-4h,z+4h]$ 且 $\|p_h\|_\infty\le C$。记 $T_d=\mu\{|t-z|\le d\}$，
$$
        m(d)=\mathbb E_u[W^2 T_d],\qquad
        B(d)=\mathbb E_u[W^2\mu(\rho_d(\,\cdot-z))].
$$
有 $m(d)\le C d B(d)$。按内部质量型记 $\Gamma(F,G)=[F,[M^2,G]]/2$，并以单字母表示对角。对每个 $Y$ 段分别用内部协方差及乘积法则。因 $p_h'$ 的支撑上 $f_j'(Y+t)=1$，
$$
 \Gamma(F,U)=W^2\mu(p_h')+G\Gamma(F,W),\qquad
 |\Gamma(F,W)|\le C H^{-1}W,\qquad
 \Gamma(W)\le C H^{-2}W .
$$
后两项用 $\operatorname{Var}_\mu f_j'\le C W$ 以及
$|f_j''|^2\le C H^{-2}(1-f_j')$。最后的不等式由非负函数 $1-f'$ 的有界二阶导数和 Taylor 公式得出。又 $|G|\le C T_{4h}$，$\Gamma(G)\le C h^{-2}T_{4h}$，所以
$$
 \begin{aligned}
    \|Uu\| &\le C\sqrt{m(4h)},\\
    \|M Uu\| &\le C\big(h^{-1}\sqrt{m(4h)}+H^{-1}\big).
 \end{aligned}                                                       \tag{3}
$$
确实 $\Gamma(U)\le2W^2\Gamma(G)+2G^2\Gamma(W)$，而
$\|MUu\|^2=\mathbb E_u\Gamma(U)+\Re\langle M^2u,U^2u\rangle$。所有乘子只须保持一阶图，乘积法则由二重对易子展开，分片后直接积分。

混合型给出
$$
 \begin{aligned}
   |B(h)-B(2h)|\le {}&
       |\langle M F u,M Uu\rangle|
         + |\langle M^2u,F Uu\rangle|
         + C H^{-1}\sqrt{m(4h)} .
 \end{aligned}
$$
最后一项用了 $\mathbb E_u[T_{4h} W]\le \|u\|\sqrt{m(4h)}$。在第一项用 $M=1/h$ 分界，低带两次 $M$ 都放在 $F u$，高带用一阶图。由 (2)–(3) 得
$$
    \boxed{\quad
      |B(h)-B(2h)|
         \le C H^{-1} h^{-1/3}\sqrt{m(4h)}
                     + C H^{-2} h^{2/3}.
       \quad}                                                       \tag{4}
$$
这里选择相邻密度之差是为了让原函数完全支在小窗中。若只取一枚非负窗的原函数，(3) 的第一行会失去小窗质量。

## 收束

取 $h_0=H^{3/2}/64$，$\epsilon\in(0,h_0)$，$L_\epsilon=\sup_{d\ge\epsilon} B(d)$。它有限，因为 $B(d)\le C/d$。对 $\epsilon\le h<h_0$，由 $m(4h)\le C h L_\epsilon$，(4) 右边至多
$$
           C H^{-1}h^{1/6}\sqrt{L_\epsilon}+C H^{-2}h^{2/3}.
$$
每个 $h$ 翻倍至首个不小于 $h_0$ 的尺度，沿途为两份几何级数。连同 $d\ge h_0$ 的粗界即得
$$
       L_\epsilon\le C h_0^{-1}
               + C H^{-1}h_0^{1/6}\sqrt{L_\epsilon}
               + C H^{-2} h_0^{2/3}
           \le C H^{-3/2}+C H^{-3/4}\sqrt{L_\epsilon}.
$$
解二次不等式且送 $\epsilon\downarrow0$ 即得 (1)。

**边界。** (1) 允许围绕质心的整团收缩，此时 $W$ 可为零。它还只适用于固定的中心偏移 $z$，不能把 $z$ 换成同一份概率抽得的另一点。06 [同号异点 (2)–(3)](../../../../20261211-c4-06-exterior-response/invariant/annulus.md) 所需的是后一情形的界。若在 $G$ 的自变量里直接扣去同一团的经验均值，计算 $\Gamma(F,G)$ 时会额外扣去均值导数，在 $f_j'$ 平台完全覆盖该团时恰相消。
