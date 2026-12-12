# 光向位移只读共同纵坐标的两个横点

采用[两横窗 (1)–(3)](pair.md)及其候选输入，在同一实际切线上使用 02 的[逐切线有界剖面 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)、[二次型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)及 08 的[增广实空间](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)。不使用两光线交换或伸缩不变概率。

## 结论

沿用 $(u,v,y)$、$a,b,k$、$Y=i\partial_k$ 和 $K_*=\sqrt{k^2+M^2}$。令
$$
       G_g=\int_\mathbb R g(Y+\tau)\,\mu(d\tau),\qquad
       H_g=b G_g .
$$
$g$ 取实 $C_b^\infty(\mathbb R)$，即自身及各阶导数有界。$\mu$ 是 02 稿 (1) 中的内部交换正算子值概率，$\mu(\tau)=0$。固定 $2\beta-1<s<1/2$。对相隔正距的有界区间 $I,J$ 和 $\eta\in L^2(I\times J)$，[两横窗稿 (2)](pair.md)的 $\zeta_\eta\in\mathcal H_*^{-s}$ 满足
$$
 \boxed{\quad
 G_g\zeta_\eta
    =P\zeta_{g(y)\eta}+(1-P)\zeta_{g(z)\eta},\qquad
 Y\zeta_\eta=P\zeta_{y\eta}+(1-P)\zeta_{z\eta}.
 \quad}                                                             \tag{1}
$$
这里 $P=G_\chi$，$\chi$ 取任一在 $\bar I$ 邻域为一、在 $\bar J$ 邻域为零的光滑紧支函数。取 $0\le\chi\le1$ 即得 $0\le P\le1$。不主张 $P$ 是投影。$Y$ 以 $\mathcal H_*^{-s}$ 上强连续群 $e^{itY}$ 的生成元理解。消去 $P$ 得
$$
 \boxed{\quad
 G_g\zeta_\eta=\zeta_{c_g\eta}+Y\zeta_{d_g\eta},\qquad
    d_g=\frac{g(z)-g(y)}{z-y},\qquad
    c_g=\frac{z g(y)-y g(z)}{z-y}.
 \quad}                                                             \tag{2}
$$
换言之，剖面只读端点纵向位移，再在横向位置上作仿射插值。式 (1) 是负阶图空间中的等式，不能直接断言 $\zeta_\eta$ 在 $\mu$ 的 Hilbert 谱分解下只落在至多两个原子的概率上。

## 剖面对正负阶图空间的作用

由 02 的[二阶型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)，在保留 $Y$ 变量后有
$$
             \|K_*e^{itG_g}v\|
                 \le\|K_*v\|+|t|\,\|g'\|_\infty\|v\| .
$$
也可由内部公式与 $Y$ 微分分别估计，右侧第二项多一个固定倍数不影响下文。由插值及对偶，
$$
     \|e^{itG_g}\|_{\mathcal H_*^{\pm s}\to\mathcal H_*^{\pm s}}
                  \le C_s(1+|t|\|g'\|_\infty)^s .
$$
写 $a_g=\|g\|_\infty$。若 $a_g>0$，对在 $[-1,1]$ 等于 $x$ 的光滑紧支函数作 Fourier 反演，再以 $G_g/a_g$ 代入，得到
$$
       \|G_g\|_{\mathcal H_*^{\pm s}\to\mathcal H_*^{\pm s}}
                         \le C_s a_g^{1-s}(a_g+\|g'\|_\infty)^s .  \tag{3}
$$
零函数直接成立。剖面的交换性由 Hilbert 稠密域传给负阶空间。$e^{itY}$ 在 $k$ 变量为平移，故同样在这些域强连续。

## 缺口内的模位移

先取 $g\ge0$，在 $\bar I\cup\bar J$ 的邻域恒为零。要证
$$
                            G_g\zeta_\eta=0 .                        \tag{4}
$$
先取实 $\eta$。选实 $h\in C_c^\infty(0,\infty)$ 且 $\int h=0$，另选实光滑概率密度 $\rho$ 支在 $(-2,-1)$。将[两横窗稿 (1)](pair.md)的共同纵向点改为共同实时间和纵向位置，以 $\epsilon^{-1}\rho(u/\epsilon)h(v)$ 对 $u,v$ 积分。真空向量为
$$
      F_\epsilon(b)=h_+(b)\rho_+\big(\epsilon K_*^2/(2b)\big)\zeta_\eta,
      \qquad h_+(b)=\int h(v)e^{ibv}\,dv ,
$$
$\rho_+$ 同理。这是先在固定实时间按纵坐标作 (1) 的等时读数、再作时间平移积分，可在紧能带上用[两横窗稿 (2)](pair.md)识别。每个 $\epsilon>0$ 时测试光滑紧支，故为 Hilbert 向量。

对充分小的 $\epsilon$，$F_\epsilon$ 落在 $K(W_g)=e^{ibG_g}K(W)$。确实对 $(u,v)$ 在测试支撑中以及 $y$ 在两区间中，$v$ 有固定正下界。当 $u<0$ 足够近零时，
$$
                v>\sup_{z'}\{g(z')-(y-z')^2/(-2u)\}
$$
在这个共同紧集成立，因 $g$ 有界且在两区间附近为零。这是[剖面域](../../20261211-ising-c4-08-even-spectrum/cut.md)的内部条件。每次固定实时间，等时乘积可由两个开域内的磁窗张量读数逼近；可先在同一时刻用有界谱截断，乘积属于开域代数，因为两边是同一时刻的乘法。实函数及其中心化都给自伴真空向量。按[两横窗稿 (1)](pair.md)取二次极限，再作实时间积分即可。这里用的是开域内分离磁窗的**乘积**，不需要一枚小菱形同时包住两个横点。

记 $\mathcal J$ 为楔反射中 $\mathcal H_*$ 的反酉，共轭 $\zeta_\eta$ 和 $G_g$ 不变。取任一 $\mathcal J$ 实向量 $\lambda\in\mathcal H_*^s$ 及实 $l\in C_c^\infty(-\infty,0)$。向量 $i b\,l_+(b)\lambda$ 属于 $K(W)$ 的虚内积正交补。按 08 的[楔模群](../../20261211-ising-c4-08-even-spectrum/parabola.md)取反向半圈 $b\mapsto e^{-i\theta}b$，$0\le\theta\le\pi$。由支在负半轴，傅里叶积分在条带内大 $b$ 时任意幂快降，小 $b$ 时连同系数为 $O(b)$。末端值为原向量的模共轭，因此是逆模算子对应的实空间。于是
$$
       \Im\langle i b\,l_+\lambda,e^{-ibG_g}F_\epsilon\rangle=0 .
$$
因 $h_+(b)=O(b)$ 于原点、无穷远快降，按 (3) 前的指数估计及 $|\rho_+|\le1$，可在配对中令 $\epsilon\downarrow0$。再用实结构把正 $b$ 上的实部变为全实轴积分的一半，得
$$
       \int_\mathbb R\overline{l_+(b)}h_+(b)
                \langle\lambda,e^{-ibG_g}\zeta_\eta\rangle\,db=0 .    \tag{5}
$$

令 $T$ 是支在 $[0,\|g\|_\infty]$ 的紧支分布，定义为
$$
             T(\varphi)=\langle\lambda,\varphi(G_g)\zeta_\eta\rangle .
$$
Fourier 反演与指数上盖给连续性。若测试离该谱区间正距，Hilbert 演算给零，按连续延拓仍为零。由 (5)，有
$$
              T\left(q\mapsto\int h(v)l(v-q)\,dv\right)=0 .
$$
以支在正半轴的近似单位的一阶导数为 $h$，支撑移近零，得 $T(l'(-\,\cdot\,))=0$。因此 $T$ 在 $(0,\infty)$ 上是常数，因紧支只能为零。$T$ 只余原点处分布，又因 Fourier 变换增长至多 $C(1+|b|)^s$ 且 $s<1$，只可能是 $\delta_0$ 的常数倍。于是 $\langle\lambda,G_g\zeta_\eta\rangle=0$，得 (4)。一般实 $g$ 若在上述邻域为零，取一枚在更小邻域为零而在 $\operatorname{supp}g$ 上等于一的光滑截断，分成两非负有界光滑剖面之差即可。复 $\eta$ 用线性延拓。

## 分别收窄两个横窗

写 $G_g=G_{\chi g}+G_{(1-\chi)g}$。先处理第一项。将 $I$ 分成 $O(\delta^{-1})$ 个长至多 $\delta$ 的小区间，令 $\eta_i$ 为 $\eta$ 在其中一条竖带的限制，$y_i$ 为带中心。对 $(g-g(y_i))\chi$ 乘一枚在该区间邻域为一、在稍大固定倍区间外为零的光滑截断。新剖面振幅为 $O_g(\delta)$，一阶导数为 $O_g(1)$，由 (4) 作用在 $\zeta_{\eta_i}$ 上的结果不变。故
$$
 \begin{aligned}
   \left\|G_{\chi g}\zeta_\eta-P\sum_i g(y_i)\zeta_{\eta_i}
                    \right\|_{\mathcal H_*^{-s}}
         &\le C_{g,s}\delta^{1-s}\sum_i\|\eta_i\|_2\\
         &\le C_{g,s}\delta^{1/2-s}\|\eta\|_2\longrightarrow0 .
 \end{aligned}
$$
用 (2) 的读数界识别和式极限。对第二项在 $J$ 作同一操作，得 (1) 第一式。这里严格需要 $s<1/2$，若对两横点同时分小格再按所有格求三角上盖便会失去这一步。

## 质心

取 $g_R(z)=z\chi_0(z/R)$，$\chi_0$ 光滑紧支、在零附近为一。由内部概率有零一阶矩，在联合交换谱中 $G_{g_R}\to Y$ 逐点成立。故 $e^{itG_{g_R}}\to e^{itY}$ 在 Hilbert 空间强收敛。各 $g_R$ 的一阶导数上盖共同，故由指数估计先在 $\mathcal H_*^1$ 上作插值，再按稠密性得到在 $\mathcal H_*^s$ 上的强收敛。于是作用在 $\zeta_\eta$ 上时也有负阶弱收敛。

另一方面，$R$ 足够大时 (1) 第一式给 $G_{g_R}\zeta_\eta=P\zeta_{y\eta}+(1-P)\zeta_{z\eta}$，右端对所有这样的 $R$ 相同。由交换性，$G_{g_R}^n\zeta_\eta$ 以二项式逐次使用这一等式，其负阶范数至多 $C^{1+n}\|\eta\|_2$，因为 $I,J$ 有界且 $P$ 受 (3) 控制。故 $e^{itG_{g_R}}\zeta_\eta$ 在负阶空间上有与 $R$ 无关的整级数，极限正是 $e^{itY}\zeta_\eta$。对 $t=0$ 求一次导数得 (1) 第二式。把它用于 $d_g\eta$ 即得 (2)。

公式 (1) 并未排除来自两个横点之间的响应。后续应用须特别注意 $\zeta_\eta$ 具有负阶控制，不能将其直接投影到任意 Borel 谱集。
