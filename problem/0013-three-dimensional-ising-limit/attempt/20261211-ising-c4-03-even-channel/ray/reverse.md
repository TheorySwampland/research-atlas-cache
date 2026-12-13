# 两份差同时偏小时的反向支撑

ising-max-03，Lacia。采用[相对比较稿](relative.md)、[余弦 (1)–(6)](neumann.md)、[正弦 (1)–(5)](impedance.md)、[变动共同带 (1)](../layer/transfer.md)（Git blob `70bad846abce`）、02 [双向预算及末节][slope]（`67aabb3963d0`）、t16w [局部转动 (4)][direction]（`e27e43c81517`）、[两份差的传递 (4)–(5)][transfer]（`0c0211fcecc1`）及各自候选上游。固定题定模型。以下沿同一列实际切线，$\delta,K$ 如相对比较 (1)，$P(X_i)\le K\sqrt{b_i}$，$b_i=b(X_i)>0$，$X_i\to X$。设有 $s_i$ 留在正紧段且
$$
             (\Delta^+_{X_i}(s_i)+\Delta^-_{X_i}(s_i))/b_i\to0 .   \tag{a}
$$
这里 $\Delta^-=\Delta$ 是正弦差。以下在这个待排除的假设下工作。用 $\mathcal C,\mathcal S$ 为酉余弦、正弦变换，$\gamma=\sqrt{\pi/2}$。术语“强”按变动共同带稿。

## 反向结论

取[相对比较稿 (3)](relative.md)之后的强极限 $J_*$，由实际切线上的 $J_i=J_{\ell,X_i}/\sqrt{b_i}$ 得到，谱测度 $D$ 保留 (3)。令 $V=\gamma J_*\mathcal C$。对每个 $r>0$，
$$
   \boxed{\qquad
       \mathbf1_{\Lambda<r} Vg=0
                    \qquad(g\in C_c^\infty(r,\infty)).
   \qquad}                                                         \tag{1}
$$
原来的余弦传播只给积分为零时的上端。本式给一般窗的下端。未把 $J_i$ 的有界化送进 $\mathcal J$ 的算子域极限。

## 从一个频率到所有内紧窗

令 $a_i=a_{c,X_i}(s_i)$，$H_i=M_i^2$，$\mathcal V_i=\operatorname{Dom}M_i$ 取普通一次图。写
$$
  E_i^+(p)=C_{p,i}-a_i e^{-p\Lambda_i}\zeta_i,\qquad
  E_i^-(p)=W_{p,i}-e^{-p\Lambda_i}W_i .
$$
在 $s_i$ 处两差的 $\mathcal V_i$ 范数都是 $o(\sqrt{b_i})$，由 (a) 及 $a_i\asymp1$。故对每个固定 $d>\sup s_i$，在 $\Re p=d$ 有
$$
       \|E_i^\pm(p)\|_{\mathcal V_i}
                \le C_d(1+|\Im p|)^k o(\sqrt{b_i}).                \tag{2}
$$
确实 t16w 传递 (5) 的同一计算给
$$
        E_i^\pm(p)=\frac{p}{s_i}(H_i+p^2)^{-1}
                 e^{-(p-s_i)\Lambda_i}(H_i+s_i^2)E_i^\pm(s_i).
$$
余弦波前固定的倍数可以是 $a_i$，因 $e^{-(p-s_i)\Lambda_i}U_i=U_i$。指数在一次图及其对偶的费用至多 $C_d(1+|p|)$，预解费用由 $\sup_{m\ge0}(1+m^2)/|m^2+p^2|$ 至多多项式。这也在 $d$ 附近一致，故 (2) 允许任意固定次 $p$ 微分。

对实内紧支光滑窗 $h$，在长度变量将 $e^{d r}h(r)$ 作 Fourier 反演，即把 $h$ 还原为 $e^{-pr}$ 的快降叠加。在 (2) 两端先作普通范数积分，余项有图上盖。由 $\gamma\mathcal C(e^{-pr})=p/(M^2+p^2)$、$\gamma\mathcal S(e^{-pr})=M/(M^2+p^2)$，得
$$
 \begin{aligned}
       \gamma J_{c,i}\mathcal C h &= a_i h(\Lambda_i)\zeta_i
                                                +o(\sqrt{b_i}),\\
       \gamma J_{w,i}\mathcal S h &= h(\Lambda_i)W_i
                                                +o(\sqrt{b_i}).
 \end{aligned}                                                     \tag{3}
$$
这里两式仅需普通范数。两积分在质量侧由 $|m\pm ip|$ 的分母与谱上盖控制，长度侧由 $L_l\zeta_i,L_l W_i$ 的共同 $\sqrt l$ 上盖控制。

## 可在变动列上移槽的测试

给定 $u\in\mathbf1_{\Lambda\le r_0}\mathcal K_X$，$r_0<r$。可以任意精度在极限中逼近 $u$，用强列 $\xi_i$，使
$$
       \operatorname{supp}_{\Lambda_i}\xi_i\subset[0,r],\qquad
       \sup_i(\|\xi_i\|+\|M_i\xi_i\|+\|\mathcal J_i\xi_i\|)<\infty ,
                     \qquad \mathcal J_i=M_i S_i .                 \tag{4}
$$
上盖可以依赖精度。这里可沿共同自由超滤子工作。核对 02 双向预算稿的末节。按其规范选 $b_1(Y_0^2+r_0^2)<A<b_0r^2$，外波在 $[b_0,b_1]\times[-Y_0,Y_0]$，$b$ 在此为纵动量。张量后支在 $Q_+<A$。用本端变动共同带 (1) 在目标空间逼近外波张量，取具有共同全角有限预算的强代表。目标支撑保持在 $Q_+\le A$。代表上若未满足该门槛，**不硬截去**，改用该稿 (1) 证明中 $P_i(t)$ 截断再以 $F_h(\sqrt E)$ 磨光的构造，初始门槛取在两严格界之间、$h$ 足够小。于是每份代表都可保留 $Q_+\le A$ 且 $Q_-$ 有一个共同有限预算。用同一枚外横频截断波取偏内积再除以外重合。02 双向预算稿 (3)–(4) 估计只读这两份预算、外紧盒和原波范数，给长度 $\le\sqrt{A/b_0}<r$ 和高静止角的一致指数尾。再作该稿末节的紧余弦时间磨光 $\varphi(\epsilon M_i)$，质量端任意幂衰减，仍留上端余量，得 (4)。外偏内积及质量窗保持强列。t16w 转动 (4) 还给 $\mathcal J_i\xi_i$ 支在 $\Lambda_i\le r$。

## 移槽和补积分

取 $h\in C_c^\infty(r,\infty)$。按 (3) 的负字符，$\langle\mathcal J_i\xi_i,J_{w,i}\mathcal S h\rangle=o(\sqrt{b_i})$。移槽，$\mathcal J_i J_{w,i}\mathcal S h$ 为固定非零常数乘 $J_{t,i}\mathcal C h'$，因 $\mathcal C h'=M\mathcal S h$。另一方面正字符 (3) 给 $\langle\xi_i,J_{c,i}\mathcal C h'\rangle=o(\sqrt{b_i})$。相减并除以 $\sqrt{b_i}$ 得
$$
                  \lim_i\langle \xi_i,J_i\mathcal C h'\rangle=0.
$$
取两份强极限，再在目标中送逼近误差至零，得 (1) 于 $g=h'$。任一积分为零的外紧窗都是这种导数。取固定积分为一的光滑窗 $\psi$ 支在 $(1,2)$，从一般 $g$ 扣去 $(\int g)\psi(\cdot/T)/T$。所扣窗的 $V$ 像范数由 $D$ 的 (3) 至多 $C_g T^{-1/2+\delta}$，因此 $T\to\infty$ 后得全部 (1)。

[slope]: ../../20261211-ising-c4-02-entropy/front/slope.md
[direction]: ../../20261211-conformal-locality/midpoint/direction.md
[transfer]: ../../20261211-conformal-locality/ray/transfer.md
