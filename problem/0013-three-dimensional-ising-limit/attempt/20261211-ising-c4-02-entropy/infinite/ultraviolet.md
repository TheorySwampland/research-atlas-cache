# 磁真空腿必付的近同点代价

ising-02，Lacia。沿用[原子荷图极限](graph.md)的一枚实际切线和候选输入。本页第一节至第三节不假设真实位置谱无原子。最后的壳层结论另用 t16w [每枚实际切线无零长度 (1)](../../20261211-conformal-locality/midpoint/exclude.md)及所引候选输入，须覆盖所用磁扇区。该输入只排除概率的全部质量在一个点上，允许任意接近全质量的真实原子。

## 常窗与磁真空配对

取 $\xi$ 在固定正紧 $b$ 带且 $\xi\in\operatorname{Dom}K_*$，$K_*^2=2ab$。固定实光滑紧支的零面测试 $F(v,y)$，设
$$
                 c=|\langle\xi,\Phi_F\Omega\rangle|>0 .
$$
本页所有概率事件的权都在这份**固定的** $\xi$ 上读出，写 $[G]=\langle\xi,G(p)\xi\rangle$。取 $m\ge2$ 和 $f=1$，记
$$
 \begin{aligned}
    U_{m,h}&=\frac1{h c_m}\int_{\mathbb R}p(\chi((\,\cdot-z)/h))^m\,dz,
       &U_{m,0}&=\sum_t w_t^m,\qquad w_t=p(\{t\}),\\
    a_h(t)&=p([t-Rh,t+Rh]),&
    D_h^{(n)}&=\int p(dt)(a_h(t)^{n-1}-w_t^{n-1})^2 .
 \end{aligned}
$$
其中 $\chi,R,c_m$ 同[图极限稿](graph.md#去掉精确同点的谱量)。由 Hölder 和支配收敛，$0\le U_{m,h}\le1$，$U_{m,h}\to U_{m,0}$ 逐谱点成立。记 $\delta=\beta-1/2$。以下 $\Gamma_V=\tfrac12[V,[K_*^2,V]]$ 用于实乘子 $V$。固定有限多个正尺度及光滑实函数 $J_i$，有
$$
 \begin{aligned}
 V&=\sum_i J_i(U_{m,h_i}),&
 \Gamma_V&=\int p(dt)\bigg|\sum_i J_i'(U_{m,h_i})T_{m,h_i}(t)\bigg|^2,\\
 T_{m,h}(t)&=\frac m{h c_m}\int_{\mathbb R}
                       g_z'(t)p(g_z)^{m-1}\,dz,&
 g_z(t)&=\chi((t-z)/h),\\
 \langle V\xi,\Phi_F\Omega\rangle
                    &=\sum_i J_i(1)\langle\xi,\Phi_F\Omega\rangle . &&
 \end{aligned}                                                      \tag{1}
$$
为说明常窗和图域，先对有界 $z$ 窗取有限和。t16w [磁点真空腿 (4)](../../20261211-conformal-locality/shellflux/point.md#真空腿)在正紧带除掉 $b$，给 $p(g)$ 在磁点真空腿的特征值 $g(y)$。故上述乘子在该腿上可以逐项代入 $p=\delta_y$。在有限窗上用[图极限稿 (2)](graph.md#去掉精确同点的谱量)的 Riemann 和逼近。再将窗扩大到全轴，$U$ 和 $T$ 均逐谱点收敛，模分别由 $1,C_m/h$ 上盖。对任意实乘子 $W$ 为两个有限和之差，二重对易子的非负二次式给
$$
             \|K_*e^{isW}u\|\le\|K_*u\|+|s|[\Gamma_W]_u^{1/2},
                        \qquad [G]_u=\langle u,G u\rangle .
$$
在 $W$ 的固定有界值域用光滑紧支延拓的 Fourier 演算，故这些有限和在一次图上一致有界。对二次图向量，可把能量式用在差上，将 $K_*^2$ 移到固定槽，得强图收敛，继而以稠密性扩至一次图。光滑链法则用固定紧段上的光滑多项式逼近即得。这样既有速度式，也能取磁真空配对极限。整个常窗在 $\delta_y$ 上取值恒为一，得到 (1)。

只要 $0\le V\le1$ 且 $\sum_i J_i(1)=1$，便有与函数和尺度无关的上盖
$$
       c\le C\|V\xi\|^{1-\delta}
                 \big(\|(1+K_*)\xi\|+[\Gamma_V]^{1/2}\big)^\delta .
                                                                    \tag{2}
$$
确实取在 $[0,1]$ 为恒等的固定光滑紧支函数，由相位上盖得 $\|K_*V\xi\|\le C(\|K_*\xi\|+[\Gamma_V]^{1/2})$。在正紧带 $1+K_*$ 与 $\sqrt E$ 的图范数相当。[图极限稿 (5)](graph.md#晚楔的降低)在频率 $L$ 以下付 $C L^\delta\|V\xi\|$，其上分二幂带付 $C L^{\delta-1}\|(1+K_*)V\xi\|$，优化 $L$ 即得。

## 近全质量的窄簇

对每个固定 $m\ge2$，$0<\epsilon\le1/4,\ 0<h\le1$，有
$$
      \boxed{\quad
        [\mathbf1_{\{U_{m,h}>1-\epsilon\}}]
                               \ \ge\ c_m' h^{2\delta}\epsilon^\delta .
                \quad}                                              \tag{3}
$$
取 $V=J(U_{m,h})$，$0\le J\le1$，在 $1-\epsilon$ 以下为零，在 $1-\epsilon/2$ 以上为一，$|J'|\le C/\epsilon$。有
$$
             \Gamma_{U_{m,h}}\le C_m h^{-2}(1-U_{m,h}).
$$
为证，令 $K_h(t_1,\ldots,t_m)$ 为定义 $U_{m,h}$ 的乘积核，故 $U_{m,h}=\int K_h\,dp^{\otimes m}$。由 Hölder，$K_h\le1$，且 $\|\partial_1^2 K_h\|_\infty\le C_m/h^2$。对非负函数 $1-K_h$ 作二阶 Taylor 上盖并优化步长，得 $|\partial_1K_h|^2\le C_m h^{-2}(1-K_h)$。因 $T_{m,h}$ 是 $m\partial_1K_h$ 对其余点的平均，平方后按 $p$ 积分即得。令 $r^2=[\mathbf1_{\{U_{m,h}>1-\epsilon\}}]$，于是 $[\Gamma_V]^{1/2}\le C r/(h\sqrt\epsilon)$。由 (2)，
$$
                  c\le C\big(r^{1-\delta}+r(h\sqrt\epsilon)^{-\delta}\big).
$$
两项中至少有一项有正下界，证 (3)。

## 真实大原子与近对角的选择

写 $w_*=\sup_t w_t$。固定 $n\ge2$。在 (3) 取 $m=2$。若 $U_{2,h}>1-\epsilon$ 且 $w_*\le1-2\epsilon$，则 $D_h^{(n)}\ge c_n\epsilon$。确实当 $w_*\le1/2$ 时，由 $U_{2,h}\le\int a_h\,dp$ 及 Jensen，
$$
  \sqrt{D_h^{(n)}}\ \ge\ \int (a_h^{n-1}-w_t^{n-1})\,p(dt)
                             \ \ge\ U_{2,h}^{n-1}-w_*^{n-1}.
$$
右侧已有正的常数下界。若 $w_*>1/2$，设该原子在 $t_*$。因 $1-U_{2,h}\ge2w_*(1-a_h(t_*))$，距它至多 $Rh$ 的异点总权至少 $1-\epsilon-w_*\ge\epsilon$。每一这样的异点 $t$ 都有 $a_h(t)^{n-1}-w_t^{n-1}\ge w_*^{n-1}$。积分即得。故
$$
\boxed{\quad
  [\mathbf1_{\{w_*>1-2\epsilon\}}]
            +C_n\epsilon^{-1}[D_h^{(n)}]
                             \ \ge\ c_n' h^{2\delta}\epsilon^\delta .
       \quad}                                                       \tag{4}
$$
若 $\xi$ 的谱上 $w_*\le1-\eta$ 对某一 $\eta>0$ 成立，取固定小 $\epsilon$，便有 $[D_h^{(n)}]\ge c_\eta h^{2\delta}$。此时[图极限稿 (3)](graph.md#临界指数的可和条件)在 $s=\delta$ 已经失效。特别覆盖 $p$ 纯非原子的情形。反过来，若 $[D_h^{(n)}]\le C h^\gamma$ 且 $\gamma>2\delta$，取 $h=c_0\epsilon^{(1+\delta)/(\gamma-2\delta)}$，$c_0$ 固定且充分小，得
$$
     [\mathbf1_{\{w_*>1-2\epsilon\}}]
                   \ge c'\epsilon^{\delta(\gamma+2)/(\gamma-2\delta)} .
                                                                    \tag{5}
$$
可见能传图极限的幂上盖已经强迫出现接近全质量的真实原子。

## 允许任意大原子的倒数和

以下只需 $[\mathbf1_{\{w_*=1\}}]=0$，该条件由页首先引的无零长度稿给出。令 $m=2n-1$，$n\ge2$，$h_j=2^{-j}$。存在 $\epsilon_0>0$，使每个 $0<\epsilon\le\epsilon_0$ 及所有充分大的 $J$ 满足
$$
\begin{aligned}
 B_j&=\{1-\epsilon<U_{m,h_j}<1-\epsilon/2\},\\
 r_J&=\sup_{j\ge J}[\mathbf1_{\{U_{m,h_j}>1-\epsilon\}}]^{1/2},\\
 \boxed{\quad
 \sum_{j\ge J}
   \frac{h_j^2}{[\mathbf1_{B_j}D_{2h_j}^{(n)}]}
                  \ \le\ C_n\epsilon^{-2} r_J^{\,2(1-\delta)/\delta}.
 \quad} &
\end{aligned}                                                       \tag{6}
$$
分母为零按无穷取。特别地，即使 $w_*$ 可任意接近一，也有
$$
               \sum_{j\ge0}\frac{4^{-j}}{[D_{2^{-j}}^{(n)}]}<\infty,
                    \qquad
             h^{-2}[D_h^{(n)}]\longrightarrow\infty .
                                                                    \tag{7}
$$
后一式及有限首段分母非零都用 $D_h^{(n)}$ 关于 $h$ 的单调性。

证明 (6)。常窗时精确同点项的导数为零，故
$$
      |T_{m,h}(t)|\le (C_m/h)(a_h(t)^{m-1}-w_t^{m-1}).
$$
而且在每个谱点上
$$
       \int(a_h(t)^{m-1}-w_t^{m-1})\,p(dt)\le C_m D_{2h}^{(n)} .
                                                                    \tag{8}
$$
左侧是独立抽取 $m$ 点，均与第一点相距至多 $Rh$ 且未全等的概率。取其中出现次数最少的一个位置作新中心。余下至少有两点与新中心不同，能将其余 $2n-2$ 点分成两组，各有 $n-1$ 点且各有一点与新中心不同。各点距新中心至多 $2Rh$。固定这个排列时，后一个事件的概率正是 $D_{2h}^{(n)}$。有限并上盖即得 (8)。

选取 (3) 中的 $J$ 函数，现改记作 $H$。记 $A_j=h_j^{-2}[\mathbf1_{B_j}D_{2h_j}^{(n)}]$。对 $i\le j$，在较粗带用 $|T_{m,h_i}|\le C/h_i$，在较细带用 (8) 并保留 $H'$ 的支撑。得
$$
 \left[\int p(dt)
    |H'(U_{m,h_i})T_{m,h_i}(t)\,H'(U_{m,h_j})T_{m,h_j}(t)|\right]
                         \le C\epsilon^{-2}2^{i-j} A_j .             \tag{9}
$$
对任一有限段 $J\le j\le N$，取 $S=\sum_{j=J}^N A_j^{-1}$，$\lambda_j=A_j^{-1}/S$，令 $V=\sum_j\lambda_j H(U_{m,h_j})$。由 (9)，
$$
             [\Gamma_V]\le C\epsilon^{-2}
                \sum_{J\le i\le j\le N}\lambda_i\lambda_j2^{i-j}A_j
                          \le C\epsilon^{-2}/S .
$$
若某一 $A_j=0$，直接用这一项，取 $1/S=0$。同时 $\|V\xi\|\le r_J$。因 $U_{m,0}<1$ 在所用向量上几乎处处成立，先将 $\epsilon_0$ 取得充分小，再取 $J$ 充分大，可使 $r_J$ 足够小。精确地，逐谱点收敛给 $\limsup_{j\to\infty}[\mathbf1_{\{U_{m,h_j}>1-\epsilon_0\}}]\le[\mathbf1_{\{U_{m,0}\ge1-\epsilon_0\}}]$，右端随 $\epsilon_0$ 趋零。故 (2) 中 $C r_J^{1-\delta}\|(1+K_*)\xi\|^\delta$ 可以吸收到左边。剩下
$$
              c/2\le C r_J^{1-\delta}\epsilon^{-\delta} S^{-\delta/2}.
$$
因此不可能有零分母，解出 $S$ 并送 $N\to\infty$ 即得 (6)。

式 (7) 排除在任何一列趋零尺度上 $[D_h^{(n)}]=O(h^2)$。它并未排除 $[D_h^{(n)}]$ 以介于 $2\delta$ 和 $2$ 之间的幂衰减。后一范围由 (5) 强迫真实大原子，但与无零长度并不矛盾。本页未得完整 C。
