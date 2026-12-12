# 分位函数图域对两点概率的切向要求

Lacia，ising-max-02。模型与候选输入见[单团 (1)–(6)](cluster.md)。另用本端[无原子及适用扇区](../infinite/scope.md)（Git blob 057cbfe906b7）、[分位数 (1)、(4)](../review/rank.md)（19244a2ee2c2）、03 [正交秩 (3)–(5)][rank]（c2b38829，eef58cd4017a）。交叉型的想法见 t16w [折点 (4)][cusp]（32fd5fc3，4d80ee78f353）。沿用 03 的 $\mathcal A_h$。以下是单条实际磁切线 $X$ 的条件结论，全部使用翻号偶空间。

## 判据

令 $\mathcal R=L^2_0(0,1;\mathbb R)$，下标零表示积分为零，$q=q_p\in\mathcal R$ 代表内部位置概率 $p$ 的分位函数。$W_2$ 是这里的范数距离，$\|q\|=\Lambda$。固定非空开段 $J\Subset(0,\infty)$，$\theta\in C_c^\infty(0,\infty)$ 在 $\bar J$ 邻域为一，令
$$
       u=-J_\ell[H_0(eM)]/2,\qquad
       v_F=\theta(\Lambda)F(q)u,\qquad
       \mathcal A_h(v)=\|\min(hM,1) Mv\| .
$$
如单团稿，$H_0(0)=1$，取实偶光滑紧支 Fourier 原像，$e$ 足够小使 $u=Z,\ M^2u=0$ 于 $\theta$ 支撑的邻域。$u$ 自身有任意质量图。设 $F:\mathcal R\to\mathbb R$ 为连续 Fréchet 可微函数，函数和梯度在有界球上有界。取 $D_X$ 不恒为零。若
$$
       \boxed{\quad
       \liminf_{h\downarrow0}\sqrt{B_X(h)}\,\mathcal A_h(v_F)=0 ,
       \quad}                                                       \tag{1}
$$
则对每个 $\lambda\in J,\ 0<t<1$，
$$
 \boxed{\quad
     \nabla F(\lambda d_t)\in\mathbb R\,d_t,\qquad
           d_t(s)=\frac{t-\mathbf1_{(0,t)}(s)}{\sqrt{t(1-t)}} .
      \quad}                                                        \tag{2}
$$
$d_t$ 是方差一、左权 $t$ 的两点概率的分位函数。这里 $\nabla$ 取 $\mathcal R$ 内的梯度，故 (2) 也就是说导数在两个平台内各为常数。若 (2) 在一处不成立，则 $v_F\notin\operatorname{Dom}M^{1+\delta_+}$，$\delta_+=\beta-1/2<1/4$。这是因为 $B_X(h)\lesssim h^{-2\delta_+}$，在该图上 $\mathcal A_h=o(h^{\delta_+})$。

线性式有一致加强。取 $I\Subset(0,1)$ 任意固定子段，$P_I$ 为投影至支在 $I$ 的零积分函数，$K_\eta(q)=(q,\eta)$。对每个 $c_0>0$ 都有 $c,h_0>0$，使
$$
 \boxed{\qquad
    \mathcal A_h(v_{K_\eta})\ge c\,B_X(h)^{-1/2}
    \quad (0<h<h_0,\ \|\eta\|_2=1,\ \|P_I\eta\|_2\ge c_0).
       \qquad}                                                      \tag{3}
$$
允许 $\eta$ 随 $h$ 改变。特别在 03 的 $\mathcal R_I$ 上无低于该门槛的例外方向。每一枚固定非零 $\eta\in\mathcal R$ 都有某个这样的投影非零，因而也有相应下盖。未给在 $\mathcal R$ 全单位球上共同的 $c,h_0$。

## 在谱点上计算梯度

写 $H=M^2$，$E$ 是 $u$ 上的谱积分。对实乘子 $A,L$ 使用
$$
    E\Gamma(A,L)=\Re\langle M A u,M L u\rangle
                                       -\Re\langle H u,A L u\rangle,
    \qquad \Gamma(A,L)=\tfrac12[A,[H,L]] .                         \tag{4}
$$
由无原子，$\Gamma(K_\eta,K_\xi)=(\eta,\xi)$。对本页的 $A,L$，这给 $\Gamma(A,L)=(\nabla A,\nabla L)$。先用 03 正交秩稿的 (3)–(4) 对有限个线性坐标和 $\Lambda$ 在正内带应用。紧支光滑位置读数 $p(g)$ 的梯度是 $g'(q)-p(g')$，由分位数稿 (4) 与 $F_p(q(s))=s$ 几乎处处得到混合式。也可直接将 $p(g)$ 视为 $q\mapsto\int g(q(s))ds$ 的连续可微函数。对一般 $F$，取有限秩正交投影 $P_n\to1$ 强，$F(P_n q)$ 在所需的有界球内由有限维紧片上的光滑函数作 $C^1$ 逼近，且原梯度 $P_n\nabla F(P_n q)$ 逐点范数收敛。与 $\theta(\Lambda)$ 等固定截断相乘，函数和梯度一致有界。用 (4) 于相邻逼近之差，得到 $M$ 图收敛。于是 $v_F\in\operatorname{Dom}M$ 且 (4) 可用。对光滑分段截断也可取单边导数的逼近。

## 只留下原函数的一边

若某 $q_*=\lambda d_t$ 上的梯度不满足 (2)，在某一平台内部可取闭包含在该平台开段内的 $I$，使 $f=P_I\nabla F(q_*)\ne0$。在 $I$ 内取 $f$ 的原函数 $G$，两端为零。$G_+=\max(G,0)$ 与 $G_-=\max(-G,0)$ 的弱导数正交，零延拓后均在 $\mathcal R$。取导数范数较大的一枚 $G_\sigma$。至多改 $F$ 整体符号，便有
$$
        \eta=-G_\sigma'/\|G_\sigma'\|,\qquad
        (\eta,\nabla F(q_*))\ge\|f\|/\sqrt2,\qquad
        K_\eta(q)\ge0\quad\text{对所有分位函数}.                    \tag{5}
$$
最后一项由 $\int G_\sigma\,dq\ge0$，只在 $(0,1)$ 内紧段分部。选小 $W_2$ 邻域使 $\Lambda\in J$ 且 $(\eta,\nabla F)\ge c_1>0$。用单团稿的光滑截断取 $0\le a\le1$ 支在此邻域内，在更小邻域为一，梯度有界。

在上述更小邻域，考虑[单团 (1)](cluster.md)中对应平台的近原子。可使 $I$ 上的全部分位数落在半径 $h$ 的窄窗内。具体先取小余量 $\rho$ 使 $I$ 离平台两端超过 $4\rho$。将两个参考位置各用互不相交的小开窗围住，规定这两窗的质量均超过对应权减 $\rho$。这些是开条件。使所选侧近原子中心留在本侧窗内部，权超过平台长度减 $\rho$。本侧窄窗及另一侧开窗以外的总权至多 $2\rho$，因此窄窗所含的秩区间覆盖 $I$。于是 $K_\eta(q)\le h$，用 $\int\eta=0,\ \|\eta\|_1\le1$ 即可。令
$$
            P(h)=E[a\,\mathbf1_{K_\eta<2h}],
                        \qquad P(h)\gtrsim B_X(h)^{-1}.             \tag{6}
$$
该下盖只依赖所选开片和 $I$，不依赖在该片上满足 (5) 的单位方向。

## 单个有号方向

用 $A=-a(2h-K_\eta)_+$、$L=\theta F$。在 $K_\eta\ge0$ 上取此式即可，折点用斜率在 $[0,1]$ 且在 $K_\eta\ge2h$ 为零的光滑逼近。由 (4)–(6) 和 $Hu=0$ 于所需正长度带，
$$
 \begin{aligned}
        c_1P(h)-Ch &\le E\Gamma(A,L)=\Re\langle MAu,Mv_F\rangle,\\
        \|Au\|^2&\le4h^2 P(h),\qquad
        \|MAu\|^2\le C(P(h)+h^2).
 \end{aligned}                                                       \tag{7}
$$
首项误差只来自 $\nabla a$。按 $M\le1/h$ 及其补集移动一份图，有
$$
          | \langle MAu,Mv_F\rangle |
            \le(h^{-1}\|Au\|+\|MAu\|)\,\mathcal A_h(v_F) .
$$
因 $h=o(B_X(h)^{-1})$，(7) 给 $\mathcal A_h(v_F)\gtrsim B_X(h)^{-1/2}$。这与 (1) 冲突。

对 (3)，先选平台使其内部包含 $I$，取 $\lambda\in J$。原函数仍只对 $P_I\eta$ 操作。$\nabla K_\eta$ 与 $q$ 无关，故一切几何窗和 $a$ 可预先取定，使用同一常数 $c_1=c_0/\sqrt2$。这给 (3)。同理可在不乘 $\theta$ 的情形于任何 $u=Z$ 的正长度开段作检验，只须 $F u\in\operatorname{Dom}M$ 且截断到该段上的 (4) 合法。特别是有界全局一阶有界乘子。

## 二次式与有限维读数

若 $F(q)=c+(f,q)+(q,Tq)$，$T$ 为实有界对称算子，则在 (1) 下 $f=0,\ T$ 为标量算子。确实令 $\lambda$ 在 $J$ 内取两值，(2) 强迫 $f$ 平行于每一枚 $d_t$，且每一枚 $d_t$ 都是 $T$ 的特征向量。不同 $d_t$ 两两内积严格正，它们张成稠密子空间，故特征值相同。这个结论允许在式中加任何已经满足 (1) 同一列估计的波。未主张径向式反过来满足 (1)。

若 $F$ 还有连续二阶 Fréchet 导数，且每个 $\lambda d_t$ 上的 Hessian 为紧算子，则 (1) 迫使 $\nabla F(\lambda d_t)=0$，$F$ 在整片上为常数。事实上固定 $\lambda,t$，$d_{t+h}-d_t$ 的范数与 $\sqrt{|h|}$ 可比，单位化后弱趋零。因此两点的梯度差为 $o(\sqrt{|h|})$。按 (2) 投到 $d_t$ 的正交补，结合 $d_{t+h}$ 在该补上的范数与 $\sqrt{|h|}$ 可比，即得梯度为零。再用二阶 Taylor 式及紧性，$F(\lambda d_{t+h})-F(\lambda d_t)=o(|h|)$，沿 $t$ 也恒定。特别适用于任意固定有限个秩坐标的光滑函数。

整个归约仍需一个实际模型上盖。例如若对每条切线各能在 (3) 的条件下找到一列使左侧为 $o(B_X(h)^{-1/2})$，即由单团稿所引的选择链得完整 C。没有声称上盖成立。

[rank]: ../../20261211-ising-c4-03-even-channel/cone/rank.md
[cusp]: ../../20261211-conformal-locality/marginal/cusp.md
