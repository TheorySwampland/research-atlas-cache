# 磁荷与探针的二阶矩阵正谱

ising-01 · Lacia。候选。与 05 [负支积分][negative]讨论，推广[负水平 (1)–(5)](level.md)到所有实水平。核心是把**虚角协方差减真空值**和**实场协方差损失**接成同一个非负有理函数，再作一次标量因式分解。本稿的矩阵只针对固定两枚标记，不要求许多探针共用同一个相位。

## 结论

在有限连通零场二体铁磁 Ising 图上取非负非零窗 $v$ 和两枚非负非零标记 $b,f$。按[负水平稿](level.md)的原格与实际磁切线口径，也可取 $b$ 为无穷远磁标，$v,f$ 为非负非零有限站表或有界紧支体窗。$M(u)=E e^{iX(u)}$，$q_f=-D_f\log M$，有限标记取 $J=q_b$，无穷远标记取 $J=H/M$。置 $m=D_fJ(0)$，$p=D_vJ(0)$，$s=z^2$，
$$
 \begin{aligned}
  L(s)&=J(zv)/z,\qquad Q(s)=q_f(zv)/z,\\
  h(z)&=D_fJ(zv),\qquad R(s)=(h(z)-m)/s .
 \end{aligned}
$$
零点按连续性补。三份均为 $s$ 的亚纯函数。存在复函数 $B$ 及支在 $[0,F(v)^2]$ 的有限非负 Hermitian 矩阵测度 $\Sigma$，使
$$
 \boxed{\quad
  \begin{pmatrix}L(s)& B(s)\\ B^\#(s)&Q(s)\end{pmatrix}
       =\int\frac{d\Sigma(t)}{1-st},\qquad
            B(s) B^\#(s)=R(s),\qquad B^\#(s)=\overline{B(\bar s)} .
 \quad}                                                           \tag{1}
$$
每个 $t>0$ 处的权矩阵秩至多一。$B$ 未必唯一。这里的 $R$ 是单一交叉读数，(1) 没有把任意实角下的整张协方差减真空矩阵判作半正定。

因此对每个 $c\in\mathbb R$，
$$
     \boxed{\qquad P_c(s)=Q(s)-\frac{R(s)}{L(s)-c}
             \quad\text{为上半平面的 Pick 函数。}\qquad}          \tag{2}
$$
$c\le0$ 时 $P_c=U_{-c}(z)/z$，与[原正谱](level.md#固定两窗)一致。对 $c>0$，以 $s_1=F(v)^{-2}$ 记正首根的平方，取 $s_0<s_1$ 为唯一满足 $L(s_0)=c$ 的点。则
$$
 \boxed{\quad P_c(s)=
        \frac{R(s_0)}{L'(s_0)(s_0-s)}
          +\sum_{\substack{\lambda>s_1\\ L(\lambda)=c}}
                 \frac{R(\lambda)}{L'(\lambda)(\lambda-s)} .
        \quad}                                                    \tag{3}
$$
全部权重非负，逐项漏掉零权。若 $0<c<p$，则 $s_0<0$，首项仅需实场，写 $r=\sqrt{-s_0}$ 即 $R(s_0)=(m-h(i r))/r^2$。若 $c=p$ 则 $s_0=0$。其余 $c>p$ 有 $0<s_0<s_1$。所有 $\lambda>s_1$ 的项只用 $J(\sqrt\lambda v)=c\sqrt\lambda$ 的真读数。对于 $s$ 落在极点处按亚纯式理解。

## 同时保住实、虚两轴

有限图取偶整数 $N$，定义
$$
  W_N(z)=\prod_i(1+i z v_i\sigma_i/N)^N,\qquad M_N=E W_N .
$$
$L_N,Q_N$ 用 $-i E[X(b)W_N]/M_N$、$-i E[X(f)W_N]/M_N$ 分别除以 $z$。$h_N$ 为按 $W_N$ 归一的 $X(b),X(f)$ 截断协方差，$R_N=(h_N-m)/s$。特别地，探针仍是直接插入的格自旋线性组合，未把 $W_N$ 对 $v$ 的导数当成探针。

由[稳定近似](block.md#二元实稳定近似)，$M_N$ 只有实根且为偶函数。对实 $z$，这等价于原图加角 $w_i=N\arctan(zv_i/N)$，配分乘一正因子。$w_i'$ 在支撑上严格正，按[严格法向](../angle/tube.md#关于正图的基本事实)根单纯，两枚标记在每个正根的倒差系数都严格正。故 $L_N,Q_N$ 作为 $s$ 的函数具有相同的一阶极点 $\lambda>0$，各自在 $\lambda-s$ 分母上的系数 $l_\lambda,q_\lambda$ 都严格正。无多项式部分，因为偶次幂使最高次项不读自旋，$L_N,Q_N=O(1/s)$ 于无穷远。

关键是
$$
             R_N(s)\ge0\quad(s\in\mathbb R\ \text{非极点}).
                                                                    \tag{4}
$$
正 $s$ 用 09 [任意角下盖 (7)][min]，即任意实角处的协方差逐项不小于真空二点。负 $s$ 取 $z=i r$、$r>0$，单站权是 $(1-rv_i\sigma_i/N)^N$。因 $N$ 为偶数，这两项非负，给负自旋的权不小于给正自旋的权，即一份同号实场，允许钉负。即使 $rv_i>N$ 也保持此序。翻号和 GHS 给 $h_N\le m$。这就证明了 (4)。

## 逐个极点分解

在每个 $\lambda$ 处，$R_N-L_N Q_N$ 至多一阶极点，因为这份差恰是未截断二点减 $m$ 再除以 $s$。又在无穷远 $h_N\to m$，作为有理函数有 $R_N=O(1/s^2)$。因此将 $R_N$ 乘 $\prod_\lambda(\lambda-s)^2$，得整个实轴非负的实多项式。实零点偶重，非实零点共轭成对。实根取半数，每个共轭对取一侧，正首项系数取平方根，除回 $\prod_\lambda(\lambda-s)$，得到
$$
      R_N=B_N B_N^\#,\qquad
      B_N(s)=\sum_\lambda b_\lambda/(\lambda-s),\qquad
                         |b_\lambda|^2=l_\lambda q_\lambda .
$$
前述次数保证 $B_N$ 无多项式项。于是 (1) 对近似成立，在 $t=1/\lambda$ 处的权为
$$
        \lambda^{-1}
        \begin{pmatrix} l_\lambda&b_\lambda\\
                         \overline{b_\lambda}&q_\lambda
        \end{pmatrix}\succeq0 .
$$
对角总质量恰为 $p,G(v,f)$，故非对角全变差有界。$N\to\infty$ 时首根收敛，取矩阵测度弱极限。用原点邻域的复紧收敛得到乘积恒等式，再解析延拓。原格先自由耗尽，$b$ 可用一枚远站除以到原点的二点。送远及传格胞极限按[磁标 (1)–(2)][marker]的分子及带导数传递，矩阵测度逐次取弱极限即可。固定有界紧支体窗用共同密度上盖的正磨光及二点可积性。同一上盖传递时只保留固定 $v,f$，不需逼近误差跨窗一致。

正 $t$ 上对角谱只在离散极点的倒数处有质量，非对角测度由半正定性也有同一支撑限制。有限图、原格和上述远标体窗各自的配分实根单纯且磁分子不消，见[负水平中 (3) 的证明](level.md#固定两窗)。因此 $R-LQ$ 在每个极点至多一阶，再比较二阶项，即得极限的秩一性，允许一份对角权为零。

## 跨越首根的水平

取 $\Im s>0$。矩阵 (1) 的虚部按 Hermitian 序非负。$L$ 非常数，$\Im L>0$。把左上角改成 $L-c$ 不改虚部，用列向量 $(-B/(L-c),1)$ 作二次型即得 (2)。在 $L$ 的极点，$R-LQ$ 至多一阶，故 $P_c$ 可去。$L$ 在各个实正极点之间严格递增。它在 $s_1$ 左方从零增到正无穷，因 $L(-t^2)$ 为实荷除以 $t$，有限图直接有界磁化，远标用[实荷上盖 (1)][odd]。由 (1) 的原子表示及乘积，$R$ 在实轴的每个正则点非负，得到 (3) 的留数和唯一例外点的位置。

最后 $Q(-t^2)\to0$，格上用磁化有界，体窗用[等温线 (1)][real]与[全尺度平方泡][bubble]，把内窗实场按最大密度以齐次场上盖再除以 $t$。由 (1) 有 $0\le R(-t^2)\le L(-t^2)Q(-t^2)$，故 $P_c(-t^2)\to0$ 对 $c>0$ 成立。将 $P_c$ 的 Herglotz 表示在两个小于 $s_0$ 的实点相减，较小一点送负无穷。各差项非负且单调，排除线性项，并由单调收敛得到恰为 (3) 的无扣除和。

## 与原窗谱的夹角

由 (1) 取一份正算子 $0\le K\le F(v)^2$ 与向量 $u,w$，使矩阵为两向量对 $(1-sK)^{-1}$ 的配对。只需在每个原子放权矩阵的平方根，并把 $K$ 取为乘以原子位置。在任一实 $s<s_1$，
$$
 \boxed{\quad
       P_0(s)=\inf_{\xi\in\mathbb C}
            \|(1-sK)^{-1/2}(w-\xi u)\|^2 .
       \quad}                                                       \tag{5}
$$
因此 $\nu_0$ 可取为 $w$ 在 $u^\perp$ 投影对压缩算子 $\Pi K|_{u^\perp}$ 的谱，$\Pi$ 为相应正交投影。证明与[内窗受限逆 (2)](inside.md#压掉内窗的磁标)相同。这次是平方倒根算子，去掉磁标后的迹误差恰为零。特别地，若 $F(v)<1$，则
$$
   \left(
    \sqrt{(h(1)-m)/L(1)}
           -\sqrt{R(0)}\sqrt{L(1)}/p
   \right)^2
      \le \frac{L_*}{1-F(v)^2}.                                    \tag{6}
$$
这里 $R(0)=[z^2]h(z)$，$L_*=P_0(0)=G(v,f)-R(0)/p$。确实用 $\xi=B(0)/p$，在加权内积中作 Cauchy，再以 $|B(s)|^2=R(s)$ 取模差。此式只用于检验近一谱权，(5) 仍允许在极窄薄层内有很大的读数。未取得此层的普适消失率。

[min]: ../../20261211-ising-c4-09/coefficient/minimum.md
[marker]: ../polar/marker.md
[negative]: ../../20261211-ising-c4-05/zero/negative.md
[odd]: ../../20261211-scale-information/gap/odd.md
[real]: ../../20261211-tangent-uniqueness/field/positive-field.md
[bubble]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
