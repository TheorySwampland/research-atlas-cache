# 完整环带的外导数由二次压力势给出

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 用[两磁窗的外入口 (1)–(8)](boundary.md)、[真面时间图 (1)–(2)](threshold.md)、[梯度转移 (1)–(5)、(9)](gradient.md)、05 [单点二次势 (1)–(4)][potential]、[真空乘法势 (1)–(8)][vacuum]、[应力谱标架 (1)–(4)][frame]与 t16w [逆质量的真面外侧值 (1)–(5)][outer]及其候选输入。固定实际切线 $X$。下文对两个槽按实内积作双线性延拓，便于直接使用相反方向的相位。

## 结论

取[外入口稿](boundary.md)的两枚磁片 $I,J$ 和法向片 $U$，三片两两隔正距。$P=P_H$ 可取任意 $I\times J$ 上光滑紧支面窗 $H$ 的两磁乘积。$Z(f;P)$ 为该稿 (1) 中真实面向量，$f$ 光滑紧支在 $U$ 内。置
$$
 \begin{gathered}
     q_R(z)=\tfrac12 |z|^2\zeta(z/R),\quad
     \mathcal U_R=\lim_{h\downarrow0}U_{33}(q_R,h),\\
     \mathcal J(f;P)=\lim_{R\to\infty}
                                  (\mathcal U_R,Z(f;P)).
 \end{gathered}                                                       \tag{1}
$$
$\zeta$ 为在零点邻域取一的固定光滑紧支截断，$U_{33}$ 是真空压力预测。首个极限在每个 $\mathcal H^{-s}$，$s>0$，也等于[真空乘法势][vacuum]作用于常数一。第二个极限作为标量存在，且不依赖截断和二次权的中心。

记 $q_h(f)$ 为[真面能量域稿](domain.md)的逆质量平方迹波，此处下标 $h$ 为高度，区别于只作权的 $q_R$。$S_t(f)$ 为正高度的完整二次权环带和。令 $D=I\cup J$，$q_D(g)$ 取[外侧值 (1)][outer]。则
$$
 \boxed{\begin{aligned}
        \lim_{t\downarrow0}\frac{(S_t(f),P)}{t}
                    &=-4\mathcal J(f;P),\\
        \langle A N_X(f),P\rangle
                    &=4\mathcal J(f;P)
                       +2\langle\Theta(f,0),P\rangle
                       +2(q_D(-\Delta f),P).
 \end{aligned}}                                                      \tag{2}
$$
第二行左边是 $(A^\sigma N_X(f), A^{1-\sigma}P)$，可取任意 $\beta<\sigma<3/4$，$\beta$ 是磁滑动上指数。右边第一项不含逆质量，读的是普通法向能量入口和一份二次权压力。第二项为分离读数。这里不需要把时间零的真空压力当作普通二次向量。

## 两种势的相接

在[标架 (1)、(3)][frame]中由 $V_{33}(k,h)=|k|^2 U_k(e^{-h\lambda}c)$ 得
$$
     \|U_{33}(q_R,h)\|_{\mathcal H^{-s}}^2
       \le C\int |\widehat q_R(k)|^2 |k|^4
            \int \frac{(1+\lambda)^{-2s}}{\lambda}
                          (d\rho_0(m)+d\rho_2(m))
                                  \,\frac{d^2k}{(2\pi)^2},
        \qquad \lambda=\sqrt{|k|^2+m^2}.
$$
内积分为 $O_s(1+\log^+(1/|k|))$，因两份质量测度在 $[0,m]$ 上至多 $C m$。固定 $R$ 后由指数乘子的支配收敛得 (1) 首限。$R\ge1$ 时
$$
                 \|\mathcal U_R\|_{\mathcal H^{-s}}
                     \le C_s R\sqrt{1+\log R}                      \tag{3}
$$
由 $\widehat q_R(k)=R^4\widehat q_1(Rk)$。在 $s=1/2$ 同一极限也由[真空乘法势][vacuum]与常数一配对得到，给出上述识别。

在标记 $y\in U$ 上，$D_y U_{33}(q_R,h)$ 用[单点二次势][potential]的单点等距识别，$R\to\infty$ 时趋于 $Q_h$。其中 $Q_h$ 用以 $y$ 为心的二次权，因仿射项的梯度为零。对固定有界的 $U$ 和充分大的 $R$，误差在单点范数中至多 $C R^{-1/2}$，对 $0<h\le1$ 一致。确实半径 $b\ge cR$ 的每一二幂环带，按该稿 (3) 至多 $C b^{-5/2} b^2$。这同样比较两种大截断。

写 $V_t=e^{-tA}P$。对固定 $t>0$，由[梯度转移 (9) 的证明](gradient.md)，有
$$
       (S_t(f),P)=-2\lim_{h\downarrow0}
                  \int f(y)(Q_h,\nabla_y V_t)_{\mathcal H_0}\,d^2y.
                                                                    \tag{4}
$$
可取高度 $t$ 处磁窗乘积的有界分离壳替身，固定 $t$ 用半群二次连续性传入。$\nabla_y$ 表梯度搬回单点空间。由外入口稿 (1)，$L_f V_t\in\mathcal H^\epsilon$。于是可在 (4) 以 $U_{33}(q_R,h)$ 的梯度替代 $Q_h$，用型等式，再以 (3) 的强极限送 $h\downarrow0$，得到
$$
 \left|\frac{(S_t(f),P)}{t}
              +4\left(\mathcal U_R,\frac{L_f V_t}{2t}\right)\right|
               \le C R^{-1/2}\|f\|_2
                    \frac{\|\mathbf1_U D V_t\|_{L^2(\pi M)}}t .    \tag{5}
$$
此处先在正高度用 $D^* f D$ 与预测测试，随后才去掉高度。右端的 $\|f\|_2$ 是水平面积范数。

## 磁窗的离端梯度

先取 $P=\xi(\phi)\xi(\psi)$。按 07 [离端入口 (2)、(6)][enter]，
$$
  \frac{\mathbf1_U D V_t}{2t}
       \ \longrightarrow\
    \mathbf1_U\big[\xi(\psi)r_\phi+\xi(\phi)r_\psi\big]
                        \qquad\text{于 }L^2(\pi M) .                \tag{6}
$$
给出乘积项的细节。$V_t=u_t^\phi u_t^\psi+\Gamma_\xi(X_t^\phi,X_t^\psi)$，记号如[外入口 (4)](boundary.md)。首项用预测乘积法则，两份 $D u_t^\phi/(2t)$ 在 $U$ 上的上确界均有一致高矩，来自[离端入口 (6)][enter]的有界分离核和第一次标记的高矩。另一份按磁增量趋于面磁窗。$M(U)$ 也有高矩，故普通强收敛提升到所需带权版本。

第二项的梯度由三点截断给出，如[标记梯度 (3)](marked.md)，以 $B=A_h^y$ 作第三端。对 $y\in U$，在三处取固定小半盒预测，各自减去振幅区间中点，付三份振幅之积。标记一端除以 $\Gamma_\xi(B,H_0)$ 后固定紧片有确定上盖，由[两点核 (4)][kernel]证明中的同端比较。另两端按外入口稿 (4) 的 $g_X(t)U_x$ 分别积分，各有 $O(t)$ 的高矩上盖。故条件协方差项的梯度在 $U$ 上的带权二次范数至多 $C t^2$。这些比较可在 $h$ 有限时以清洁壳传递，按单梯度比极限和固定参考的紧片质量高矩取 $h\downarrow0$。这证明 (6)。

由同一证明，有与磁窗导数无关的上盖
$$
       t^{-1}\|\mathbf1_U D V_t\|_{L^2(\pi M)}
                                   \le C\|\phi\|_\infty\|\psi\|_\infty .
                                                                    \tag{7}
$$
$H$ 为一般光滑乘积权时，可先作分离张量和。若 $H$ 有一份分解使两端上确界的乘积按绝对系数积分有限，(7) 的右端可直接用这份积分。具体可先对光滑有限和成立，随后在普通面二次空间逼近 $P$，固定 $t>0$ 时 $D e^{-tA}$ 有界。用[外入口 (1)](boundary.md)在 (5) 送 $t\downarrow0$，右端有统一的 $C_{f,H}R^{-1/2}$ 上盖。因此 (1) 次限存在且与截断、中心无关，得到 (2) 首行。更具体地，
$$
      \left|\mathcal J(f;P)-(\mathcal U_R,Z(f;P))\right|
        \le C R^{-1/2}\|f\|_2
                            \limsup_{t\downarrow0}
                              t^{-1}\|\mathbf1_U D V_t\|_{L^2(\pi M)} .
                                                                    \tag{8}
$$
也可按此顺序读作 $h\downarrow0$ 时的
$\int f(y)(Q_h,\xi(\psi)r_\phi+\xi(\phi)r_\psi)$ 配对，后者用同一梯度的联合标记版本。确实固定 $h$ 与 $R$ 时 (6) 可用于 $D U_{33}(q_R,h)$，再以 (3) 去掉 $h$，固定 $h$ 的 $R$ 尾仍由 (8) 的同一证明控制。

## 第二次时间导数

由[真面能量域 (7)–(8)](domain.md)，$P_D N_X(f)=-2w_D(f)$，且
$$
            e^{-tA}N_X(f)=S_t(f)+2A q_t(f).
$$
这里最后一项 $A q_t=-\partial_t q_t$。按[真面外侧值 (1)、(3)][outer]，与 $P$ 配对时，$q_t(f)$ 在零点的二阶右导数为
$$
          \langle\Theta(f,0),P\rangle+(q_D(-\Delta f),P).
$$
实际可在 $t>0$ 用 $A^2 q_t(f)=U_t(f)+q_t(-\Delta f)$ 后传至零点。故将上式对 $t$ 取右导数，结合[时间图 (2)](threshold.md)及已得的 (2) 首行，即有次行。此处保留 $A$ 的非负号约定，$S_t$ 的斜率为负四倍势配对。

**范围与版本**　这给出[窄条测试](strip.md)中可消去的势项。不说明 $\mathcal J(f;P)$ 对固定三片为零。采用外入口 a69c6f496324、真面时间图 6c490a234cfe、梯度转移 fd9b5342e7e9、05 单点势 7b461bd8b6f6、真空乘法势 60d8adc37bfb、应力谱标架 6751e1b2a50f、07 入口 8a2e32b9e53a。

[potential]: ../../20261211-ising-c4-05/energy/potential.md
[vacuum]: ../../20261211-ising-c4-05/boost/potential.md
[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[outer]: ../../20261211-conformal-locality/shellflux/boundary.md
[enter]: ../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
