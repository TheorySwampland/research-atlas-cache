# 线性质量调制的首矩与整锥压力相等

本端 ising-c2-08，Lacia。使用[实时间辐射 (1)–(3)](radiation.md)、02 [内部传播 (1)](../../20261211-ising-c4-02-entropy/heat.md#内部传播)、03 [内部模期望 (1)–(4)](../../20261211-ising-c4-03-even-channel/action.md)、[实质量窗 (3)](../../20261211-ising-c4-03-even-channel/support/current.md#任意单磁窗)及各自候选输入。最后的充分条件用 03 [任意预定质量窗 (1)](../../20261211-ising-c4-03-even-channel/support/window.md)。与 02 [余弦调制](../../20261211-ising-c4-02-entropy/glide/cosine.md)比较，这里使用同一实振幅的两正交相位，得到逐半径极限。

## 结论

固定单位距归一的一枚实际磁切线。任取实 $f\in C_c^\infty(0,\infty)$，记 $v_R=e^{iRM}J_X f$。按 03 规范，
$$
       \ell_X[g]=\lim_{s\to\infty}\frac1{4s}\left(
          \int |(e^{-ism^2}g)'|^2\,d\rho_X
                      -\|\Lambda J_X(e^{-ism^2}g)\|^2\right).
$$
则下列极限在 $\mathbb R\cup\{+\infty\}$ 中均存在且有等式
$$
   \boxed{\begin{aligned}
      \ell_X[f/\sqrt m]
       &=\lim_{R\to\infty}\Big(
            R\|f\|_{L^2(\rho_X)}^2-\langle v_R,\Lambda v_R\rangle\Big)\\
       &=\lim_{R\to\infty}\frac1{2R}\Big(
                 R^2\|f\|_{L^2(\rho_X)}^2-\|\Lambda v_R\|^2\Big).
   \end{aligned}}                                                     \tag{1}
$$
第二行也可在括号内加上 $\int |f'|^2d\rho_X$，成为磁差型。因实结构，两行把 $R$ 相位号改负也成立。另一种读法是取 $\cos(Rm)f$、$\sin(Rm)f$ 各自相应的二次量后相加。只用单个余弦时，不能直接删除反向载波的交叉项。

因此任选同一枚非零 $f$，只要对每条实际切线各有一列 $R\to\infty$ 使
$$
            \langle v_R,\Lambda v_R\rangle
                   \ge R\|f\|_{L^2(\rho_X)}^2-o(1)
                                                                    \tag{2}
$$
就得**完整 Comparator C**。这里的误差为绝对量，未预设该切线在 $f$ 的支撑上有标准磁谱。尚未证明 (2)。

## 半波的单侧尾控制

以 $\nu_R$ 表 $\Lambda-R$ 在 $v_R$ 上的测度，$n=\|J_X f\|^2$。记 $T_f=\mathcal T(f,0)$，按实时间辐射稿，
$$
    \nu_R((l,\infty))\longrightarrow
                       \int_l^\infty\|T_f(x)\|^2dx
                               \qquad(l\in\mathbb R).               \tag{3}
$$
右边的总质量 $n_{\rm s}=\int |f|^2d\rho_{\rm s}$ 可小于 $n$。下文处理 (3) 单独不能控制的一阶矩。

先有对每个 $N$ 一致于 $R\ge0,\ d\ge1$ 的
$$
                  \nu_R((d,\infty))\le C_{N,f}d^{-N}.               \tag{4}
$$
确实将 $e^{iRm}f(m)$ 作偶延拓。其 Fourier 变换为两枚固定 Schwartz 函数在 $\pm R$ 的平移之和。在 $|\xi|\le R+d$ 内光滑截断，留出的尾逆变换由 $C_{N,k,f}d^{-N}(1+m)^{-k}$ 上盖，因为频率微分仍只作用于两枚平移函数及固定宽度的截断。用[单磁支撑 (2)](../../20261211-conformal-locality/light/scalar.md#长度支撑)及磁谱增长即得 (4)。

另有对所有 $S\ge R\ge0$、$L\ge0$、$d\ge1$ 的
$$
        \boxed{\quad
          \nu_R((-\infty,-L-d])
                 \le \nu_S((-\infty,-L])+C_{N,f}d^{-N}.
        \quad}                                                       \tag{5}
$$
取实偶光滑紧支 $\eta$，在 $f$ 支撑为一、近零为零，$0\le\eta\le1$。考虑
$$
                   m\mapsto \eta(m)e^{i(S-R)|m|}.
$$
其 Fourier 变换同样是两枚固定 Schwartz 函数的平移，截到半径 $S-R+d$ 后算子范数误差至多 $C_N d^{-N}$，截后算子范数至多 $1+C_N d^{-N}$。由 02 热核传播及 07 [热核转余弦](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#质量波的有限速度)中对两个谱带的同一反演，$\cos(tM)$ 在长度变量的传播半径至多 $|t|$。即对 $a\ge0$，
$\mathbf1_{\Lambda>a+|t|}\cos(tM)\mathbf1_{\Lambda\le a}=0$。此处只用 02 热核上盖代替 07 该节的带间上盖，不要求 $\eta$ 是物理位置乘子。因此截后算子将 $v_R$ 中 $\Lambda\le R-L-d$ 的部分送入 $\Lambda\le S-L$。若初始门槛为负则 (5) 已平凡。对未截算子作用得 $v_S$，故
$$
    \|\mathbf1_{\Lambda>S-L}v_S\|
       \le(1+C_Nd^{-N})\|\mathbf1_{\Lambda>R-L-d}v_R\|
                                  +C_Nd^{-N}\|v_R\|.
$$
两端总质量相同，平方即得 (5)。这一估计对任意大的 $S$ 一致，未假设整个半波群有严格有限传播。

## 质量测度的首矩

记
$$
          \mathcal D_f=
          \begin{cases}
              -\displaystyle\int_{\mathbb R} l\|T_f(l)\|^2dl,
                                  & n_{\rm s}=n,\\
              +\infty,            & n_{\rm s}<n.
          \end{cases}
$$
由 (4)，上式中 $l>0$ 的任意次矩有限，只有 $l<0$ 的一阶量可能为无穷。若 $\mathcal D_f$ 有限，在 (5) 送 $S\to\infty$ 并取 $d=L\ge1$，得
$$
         \nu_R((-\infty,-2L])
             \le \int_{-\infty}^{-L}\|T_f(l)\|^2dl+C_{N,f}L^{-N}.
                                                                    \tag{6}
$$
右端对于 $L\ge1$ 可积，故左尾的一阶矩一致可积。例如 $x\mathbf1_{x>2A}\le 2(x-A)_+$ 可直接用来控制截断误差。结合 (3)–(4)，$\int -l\,d\nu_R\to\mathcal D_f$。若 $\mathcal D_f=+\infty$，用 (3) 在负半轴的尾积分先截在有限 $L$，再送 $L\to\infty$，缺少的总质量 $n-n_{\rm s}$ 在每个负尾中都保留，故同样得到扩展极限。

第二行的被积量是 $-l-l^2/(2R)$。在 $l\in[-R,0]$ 上介于 $|l|/2$ 与 $|l|$ 之间，紧段上一致趋于 $-l$，正尾由 (4) 控制。由上段的同一截断或发散论证，第二行也趋于 $\mathcal D_f$。

## 与对数质量导数的换元

令 $g(m)=f(m)/\sqrt m$。由 03 的内部模期望，$\ell_X[g]$ 有限恰在 $J_Xg$ 全在标准部分且属内部模生成元的绝对值平方根域。前者等价于 $n_{\rm s}=n$。标准部分用 $x=\log m$ 坐标，向量为
$$
                 G(x)=a_0(x)g(e^x)
$$
而生成元是 $-i\partial_x$，后者等价于 $G\in H^{1/2}(\mathbb R;\mathcal N)$。此时 $\ell_X[g]=\langle G,-i\partial_x G\rangle$ 按型读。

另一方面 $T_f$ 是
$$
           F(m)=e^{-i\pi/4} a_\pi(\log m)g(m)
              =-i e^{-i\pi/4}\mathfrak c G(\log m)
$$
在正轴上的酉 Fourier 变换，$F$ 在负轴补零。$G$ 有紧支，换元只涉及质量正紧段，故 $F\in H^{1/2}$ 等价于 $G\in H^{1/2}$。例如在稍大的正紧段内用双积分半范数及两坐标的双 Lipschitz 性，远段只要二次范数。因 (4) 控制正频尾，$F\notin H^{1/2}$ 就意味着 $\mathcal D_f=+\infty$。处于半阶域时，先作紧支光滑逼近，以 $dm\,\partial_m=dx\,\partial_x$ 并用共轭反转一次动量，得到
$$
       -\int l\,\|T_f(l)\|^2dl
             =-\langle F,-i\partial_m F\rangle
             = \langle G,-i\partial_x G\rangle .
$$
两边都在半阶范数连续，故对实际向量成立。证毕 (1)。将 $g$ 用于所引任意预定质量窗即得 (2) 的条件推论。
