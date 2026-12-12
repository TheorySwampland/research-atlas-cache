# 从红外磁测试检出非零极点系数

使用 [07 等虚度纪录 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)、[02 系数 (1)–(3) 及高阶接口](../../20261211-ising-c4-02-entropy/front/coefficient.md)、[单磁长度支撑 (1)–(2)](scalar.md)、06 [位置零集 (1)–(2)](../../20261211-c4-06-exterior-response/scalar/atom.md)及[零长度空间排除](../midpoint/exclude.md)的逐切线候选输入。与 02 同时考虑这项检验。单枚实际切线 $X$，记
$$
 \begin{gathered}
      A_q=\mu(\cos qx),\quad
      V_{q,j}=J[(1+m^2/q^2)^{-j}],\quad V_q=V_{q,1},\quad \Phi=J1,\\
      n_X(t)=K_X(1/t)/t,\quad L_X(t)=\langle V_t,\Phi\rangle\asymp n_X(t),
              \quad X^{[q]}=\sigma_{-\log q}X .
 \end{gathered}
$$
这里 $m$ 是输入磁质量，$\Lambda$ 是内部实际长度，$x$ 是内部实际位置。用 02 的编号 $j\ge1$，写 $h_j=1-c_j$，则每个 $h_j$ 是切线空间上的连续实函数，且
$$
     \frac{\langle V_t,(1-A_q)V_{q,j}\rangle}{L_X(t)}
          = h_j(X^{[q]})+O_j((t/q)^\epsilon),\qquad 0<t\le q.        \tag{1}
$$
下文无需知道 $O_j$ 的常数如何随 $j$ 增长。

## 单个长度窗

若对某个 $b_0>0$ 有
$$
          \liminf_{t\downarrow0}
          \frac{\|e^{-b_0\Lambda} V_t\|}{n_X(t)}<\infty ,
                                                                      \tag{2}
$$
则对每个充分大的 $q$，至少存在一个 $j\ge1$ 使 $h_j(X^{[q]})\ne0$。同一断言在 (2) 中将 $V_t$ 换成 $J e^{-m^2/(2t^2)}$ 仍成立。此处 $j$ 可以依赖 $q$。下面也给出只用单磁压缩的较弱前提。

先取 (2) 的一条列。沿子列设 $e^{-b_0\Lambda}V_t/L_X(t)$ 弱收敛到 $g$。对 $q>b_0$ 引入
$$
             B_q(z)=\langle g,A_q e^{b_0\Lambda}V_z\rangle ,
                           \qquad \Re z>b_0 .
$$
这是一枚全纯函数。事实上
$$
           \frac{z^2}{m^2+z^2}
                      =z\int_0^\infty e^{-zv}\cos(mv)\,dv .
$$
将 $v$ 以光滑窗分成零附近一段和正整数宽度的段。第 $l$ 段的质量函数在 $\Re z>b_0$ 的任一紧片上有 $C e^{-l\Re z}(1+m)^{-2}$ 上盖，零端用两次分部并保留边项。故其普通磁范数至多 $C'e^{-l\Re z}$，且长度支在 $[0,l+C]$。对零段可先将偶延拓的余弦原像用偶光滑紧支近似单位卷积，借质量累计界去近似。由此在指数图上局部一致求和，证明所需全纯性。$A_q$ 与长度强对易。

设 $q>b_0$ 且对这个 $q$ 的所有 $h_j(X^{[q]})$ 都为零。另有
$$
              \frac{\langle V_t,V_{q,j}\rangle}{L_X(t)}\to1 .
$$
确实 $V_t\,d\rho_X/L_X(t)$ 在这里指相应标量权重，给出集中到零的概率，由磁质量累计上盖和 $0<\delta_-\le\delta_+<1/4$ 直接分带即可。于是对 $s$ 在 $q^2$ 附近，
$$
     \frac{q^2}{s} B_q(\sqrt s)
        =\sum_{k\ge0}(1-s/q^2)^k
             \langle g,A_q e^{b_0\Lambda}V_{q,k+1}\rangle
        =\sum_{k\ge0}(1-s/q^2)^k .
$$
第一式的系数先在普通质量图求导，再用刚证的指数图全纯性识别。第二式逐个固定 $k$ 取弱极限并使用 (1)。故 $B_q(z)=1$ 在整个半平面成立。现在固定任一实 $z>b_0$。$A_q\rightharpoonup0$ 于 $q\to\infty$，因为位置零集稿给出逐向量的标量位置测度在零外绝对连续，零原子由 $\ker\Lambda=0$ 排除。实极化和复极化后用 Riemann–Lebesgue 即可。因此 $B_q(z)\to0$，与沿任一无界例外列恒一矛盾。

改取 Gaussian 时用 $\langle J e^{-m^2/(2t^2)},\Phi\rangle$ 作分母，仍与 $n_X(t)$ 可比。由 02 系数 (1) 在 $m\le t$ 及各 $m\asymp 2^l t$ 带上的上盖，配以 Gaussian 的快降得到 (1) 的同一极限。这里带投影实际在输出磁质量上读，因 $J$ 交织质量。其余步骤相同。

## 只要求压回磁腿的交叉测度有界

也可以在一列 $t\downarrow0$ 上直接要求对每份紧集 $B\Subset\{\Re z>b_0\}$ 存在 $C_B$，使
$$
       \gamma_t(z,dx)=\langle V_t,\mu(dx)V_z\rangle/L_X(t),
       \qquad \sup_{z\in B}\|\gamma_t(z,\cdot)\|_{\rm TV}\le C_B .
                                                                      \tag{3}
$$
另要求某个实 $z_*>b_0$ 上 $\gamma_t(z_*,dx)$ 的总变差在 $x=0$ 附近一致消失，即
$\lim_{r\downarrow0}\limsup_t|\gamma_t(z_*,\cdot)|([-r,r])=0$。
则至少在任意长尾 $q>Q$ 的某个 $q$ 和某个 $j$ 有 $h_j(X^{[q]})\ne0$。

确实，对每个固定 $q>b_0$，把 $\int\cos(qx)\gamma_t(z,dx)$ 看作全纯函数列，(3) 给正规性。若所有 $j$ 的 $h_j$ 为零，上节的 Taylor 系数证明每份子列极限恒一，故在 $z_*$ 沿整条所取列趋于一。若所有 $q>Q$ 都如此，固定 $R>\max(Q,b_0)$，先对 $[R,2R]$ 上的 $q$ 作归一积分再取列极限，答案仍为一。原积分模至多
$$
          |\gamma_t(z_*,\cdot)|([-r,r])+2C_B/(Rr).
$$
先使第一项的上极限小，再送 $R\to\infty$ 即矛盾。式 (2) 蕴含这些条件，因指数图给 (3)，在零附近的变差可用
$\|e^{-b_0\Lambda}V_t\|\cdot\|\mu([-r,r])^{1/2}e^{b_0\Lambda}V_{z_*}\|/L_X(t)$
上盖。反向不需要。本节容许在全内部图失控时先用磁预解交叉读数。

## 磁权上的短长度检验

取任意非空紧伸缩不变集 $K$。在其上取 02 [磁权概率 (1)–(2)](../../20261211-ising-c4-02-entropy/weight.md) $\pi$，指数 $d=1/2+\delta$。在相应直积分中 $\mathcal J$ 表共同磁质量嵌入，令 $v=\mathcal J[e^{-m^2/2}]$。若
$$
          \boxed{\qquad
                \|\mathbf1_{\Lambda\le r}v\|^2=O(r^{2\delta})
                                      \quad(r\downarrow0),
          \qquad}                                                    \tag{4}
$$
则 $K$ 上有某个 $h_j$ 不恒零。与 [02 短长度阈值 (1)](../../20261211-ising-c4-02-entropy/loss/threshold.md)相比，此处只需量级上盖，结论也相应较弱。

确实 $\int n_X(t)\,d\pi=t^{2\delta}$，而 $\mathcal J[e^{-m^2/(2t^2)}]$ 在同一换元下等于 $t^\delta$ 乘长度放大 $1/t$ 倍的 $v$。故由 (4)，
$$
       \|e^{-b_0\Lambda}\mathcal J[e^{-m^2/(2t^2)}]\|^2
             =t^{2\delta}\|e^{-b_0\Lambda/t}v\|^2
             \le C_{b_0} t^{4\delta} .
$$
分母取相应的磁质量积分，恰为常数乘 $t^{2\delta}$。若所有 $h_j$ 在 $K$ 为零，逐切线的 Gaussian 版 (1) 在积分后仍有 $O_j((t/q)^\epsilon)$ 误差。第一节的证明在直积分照用即给矛盾。取极限时不需要任何一条中心轨道有正测度。

特别，若 $K$ 中有一枚整场尺度固定点，可以在该单点上取磁权。此时如[固定点系数 (1)](fixed.md)所证，真实长度与参考磁长度完全交织，(4) 直接由参考 Gaussian 的长度密度 $C r^{2\delta-1}e^{-r^2}$ 得到，且首阶已足够。这里只知单向长度支撑时仅得下界。

## 回到线段

对一条内段缺陷不为零的 $X$，设 $K$ 为其短距聚点集。若 $K$ 含有满足 (2) 或 (3) 及其零点条件的切线，或其某份磁权满足 (4)，则存在一个固定 $j$ 及 $q_i\to\infty$ 使 $|h_j(X^{[q_i]})|\ge c>0$。因为 $K$ 伸缩不变，上一结论给出其内一枚 $h_j\ne0$ 的中心，用连续性即可。由 06 [严格异点 (1)–(3)](../../20261211-c4-06-exterior-response/invariant/annulus.md)即得每对该稿允许的长度窗和同号位置窗上的下界
$$
       \int_{\Lambda\in L}e^{-c_1 q_i Q(\mu)}D_{q_i}(\mu)\,d\tau
                                 \ \ge\ c_2\, n_X(q_i)^{-2}.        \tag{5}
$$
$Q$ 是单位方差形状到指定两点族的二次 Wasserstein 距离，$D_q$ 是该稿的异点核，$\tau$ 是接触波平方谱。若 (4) 在 $K$ 的某个**极小**不变子集上成立，这一步仍只给所选序列。若 $K$ 自身极小，则流的有限多个固定平移将 $|h_j|>c$ 的开集拉回后覆盖 $K$，给每个大 $q$ 一个有界倍率内的可用频率。要求所有大 $q$ 用相同 $j$ 在原频率检出则更强。

式 (2)–(4) 尚未由一般实际切线推出。若所有阶系数都等于一，(4) 的反面是对每份磁权都有无界的短长度归一上极限。即便已有 (5)，仍需独立的反向上盖；例如同号严格异点距离在零附近累积为 $O(r)$ 就会矛盾，因 $4\delta_+<1$。
