# 用原历史权读取全部磁极点

ising-07，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用[两楔测试](probe.md)、[小推进替换](small.md)及其候选前提，10 [无穷远源 (1)–(3)][source]、[入口 (1)–(8)][inlet]、[磁系数 (1)、(3)–(4)][residue]、t16y [双楔初值 (1)–(9)][initial]、[全重数初值 (1)–(2)][rest]、[变化起点 (1)–(2)][history]、02 [有界位置乘子 (1)][operator]及所引上游。与 10、t16y 交流后，**不再要求** 10 磁系数稿的对数历史或初值的较低增长。未证明入口的历史上盖对所有实际切线成立。本文为条件证明。

## 结论

令 $X_i\to X$ 为实际磁切线，$K_{X_i}(1)=1$，$g_X=\sqrt{K_X}$，$Y_i=(X_i)_{[r_i]}$，$R_i=r_i^2\to\infty$，取 10 无穷远源的 $m_Y$。记
$$
       D_Y(p)=p^{-1/2} K_Y(1/\sqrt p)m_Y(p).
$$
用 t16y 的相对入口，取 $N_i\ge1,\ 1/N_i\to n$，假设
$$
       \sup_{3/R_i\le x\le1} x^{1/4}D_{Y_i}(R_i x)
                                      \le C N_i^2 .                \tag{1}
$$
特别 10 原入口的 $x^{1/4}$ 历史积分有界时可取 $N_i=1$。取任一相对弱极限的调和初值 $C$。此处内积右线性。$J$ 是 $X$ 的单磁嵌入，$m$ 为磁质量，$M,\Lambda$ 为全内部质量与长度，$A_q=\mu(e^{iqx})$，$c_*=(2\sqrt{2\pi})^{-1}$。用[共同扇区 (1)](sector.md)的余弦系数 $a_X(d)$，$c_j(X)$ 为 $a_X(1-z)$ 的 $z^{j-1}$ 系数。则
$$
 \boxed{\begin{aligned}
   \langle C,A_q J[(1+m^2/q^2)^{-j}]\rangle
                        &= n c_* c_j(X^{[|q|]}),\\
   \langle C,A_q J[(d+m^2/q^2)^{-1}]\rangle
                        &= n c_* a_{X^{[|q|]}}(d)
 \end{aligned}\quad
   q\ne0,\quad j\ge1,\quad d>0 .}                                  \tag{2}
$$
特别当 $n>0$，系数在 $d$ 的割平面全纯延拓，沿 $q\to\infty$ 有
$$
        \frac{z^2}{q^2} a_{X^{[q]}}(z^2/q^2)\longrightarrow0
                                \quad(z>0\text{ 固定}).             \tag{3}
$$
这排除同一轨道上有无界 $q$ 序列使 $c_j(X^{[q]})=1$ 对所有 $j$ 同时成立。若 $n=0$，(2) 左侧全为零，且对所有偶 Schwartz 窗 $F$ 有 $\langle C,A_q JF\rangle=0$。此时不能除以 $n$，也不直接得到 $C=0$。

## 输运

暂略指标 $i$。$r=(\epsilon^{-1}+\epsilon)/\sqrt2$，$sR=1+\epsilon^2$，$\theta=1-s$，$G=g_{X_i}(r)$，$\tau=\beta-1/4<1/2$。取 10 在 $Y$ 单位的
$$
             Z=e^{\theta P_Y}U^+,\qquad  D_0^+=(A_Y+Q_Y)U^+ .
$$
在 $X_i$ 坐标中 $A_Y=r A,\ P_Y=r P,\ Q_Y=Q/r$。用[两楔测试 (1)](probe.md)的 $\phi$，取[小推进 (7)](small.md)的 $\gamma$，二者都用 $X_i$。置
$$
                  I_r(h)=\frac{\langle H_h\phi,Z\rangle}{GN_i}.
$$
由 10 源 (3) 和 t16y 初值 (5) 的型解释，
$$
 \begin{aligned}
      GN_i\partial_{\log h} I_r(h)&=i\,\mathfrak j(H_h\phi,Z),\\
    2\theta |\mathfrak j(F,Z)|&\le
        |Q_Y(F,Z)|+2s|\langle A_Y F,Z\rangle|
                       +|\langle F,e^{\theta P_Y}D_0^+\rangle|,\\
     |\mathfrak j(F,Z)|&\le
                       \|\sqrt{A_Y}F\|\,Q_Y[Z]^{1/2}.
 \end{aligned}                                                       \tag{4}
$$
$\mathfrak j$ 是一次位置型。中行在 $A_Y$ 和 $Q_Y$ 共同型域读，末行第一槽只须半能量。$\|Z\|+Q_Y[Z]^{1/2}\le C$，且 $Z$ 的位置梯度 Fourier 像乘 $e^{c p_Y\varphi^2}$ 后仍有共同界，见 10 [三列 Gram (5)][sector]。下文不把 $Z$ 当作有一致推进导数的向量。

## 由低能开始

取 $\kappa>0$ 小，$h_0=r^{-1+\sigma}$，$0<\sigma<1/4$ 待选。对 $h_0\le h\le r^{-\kappa}$，先将 $H_h\phi$ 换成 $\chi(P/h)H_h\phi$。舍去部分及其 $J_1$ 导数都在 $P_Y\le-rh$，配 $Z$ 指数小，因 $U^+$ 的范数有界。乘子导数只多出 $O(A/h)$，且 $H_h\phi$ 的能量图为 $h^{-1}$ 的固定多项式。由[小推进 (7)](small.md)和 $G^{-1}g_{X_i}(1/h)\le C(rh)^\beta$，
$$
            |I_r(h_0)|\le C(rh_0)^\beta h_0^{\eta_0}+o(1)=o(1)
$$
只需 $\sigma\beta<(1-\sigma)\eta_0$。

在 (4) 的**末行**换入[小推进 (5)](small.md)的近似，误差除以 $GN_i$ 至多 $C_n r^{\beta+1/2} h^n$，用足够大固定 $n$ 使它至多 $C r^{-1}$。随后在**中行**逐项估计。无需在 $Q_Y$ 图逼近，也不需对替身的 $h$ 依赖求导。第 $L$ 片的单位为 $t=hL$，$H=rt$，$Q_Y=Q'/H$，$A_Y=H A'$，$p_Y=Hp'$。用小推进 (6) 抵消 $Z$ 的角权，并用 $D_0^+$ 支在 $p_Y\le2$，得该片对导数的贡献至多
$$
       C_B L^{-B}\frac{g_{X_i}(1/t)}{GN_i}
                 (H^{-3/4}+sH+H^{-1})
              \le C'_B L^{-B} H^{\beta-3/4}.
$$
这里 $t\le\sqrt h\le1$，故 $sH\le C/H$。$B$ 可任取大。求和后从 $h_0$ 至 $r^{-\kappa}$ 的对数积分至多 $C r^{-\sigma(3/4-\beta)}+o(1)$。

对 $r^{-\kappa}\le h\le r^\kappa$ 用[两楔 (7)](probe.md)。按同样角权，位置项至多 $C r^{-3/4}(h+h^{-1})^B$，另外两项至多 $C r^{-1}(h+h^{-1})^B$。核对源项时，在 $A\le1$ 用 $|b|\le\sqrt2 A$ 提出 $H_h(b^{-1}\phi)$，在 $A>1$ 可直接用 $\sqrt A H_h\phi$，二者的梯度在 $p\le2/r$ 的界均取两楔 (7) 首项。因 $G^{-1}\le C r^\beta$，先选 $\kappa$ 足够小，再固定前段的逼近阶数即可。至此
$$
                          I_r(r^\kappa)=o(1).                      \tag{5}
$$

## 到零横动量

在 $r^\kappa\le h\le\rho/\epsilon$，$0<\rho<1/4$ 固定，可直接用 t16y 初值 (7)–(9)。具体在 $|P_Y|/(rh)$ 的二幂带 $\ell\gtrsim h^{-1}$，及宽 $O(h^{-1})$ 的中心带，用光滑分片 $\zeta_\ell$。写 $\phi=b^m(b^{-m}\phi)$，$m$ 为任意大整数，展开
$$
          H_h b=\sqrt2\,P_Y H_h/(rh)+h^{-2}H_h a .
$$
[两楔 (2)](probe.md)适用于 $a^l b^{-m}\phi$，故 $F=\zeta_\ell H_h\phi$ 满足
$$
          \|F\|+(rh)^{-1}\|A_Y F\|+(r/h)^{1/2}Q_Y[F]^{1/2}
                             \le C_m\min(1,\ell^m).
$$
中心带取 $\ell=h^{-1}$。位置微分落在乘子上多付 $1/(h\ell)$，有界。中心带的总费用为 $O(h^{-m}/G)$。其它带将 $Z$ 用有余量的 $p_Y\gtrsim rh\ell$ 光滑截断，源消失。由 t16y 初值 (7) 和 (1)，截后范数及位置半图除以 $GN_i$ 均不超过
$$
           C(r/(h\ell))^{1/4}\max(1,(r/(h\ell))^{\tau/2}).
$$
按 (4) 再乘 $(h/r)^{1/2}+C h/r$ 及上面的带因子。求和积分，结合 (5)，得
$$
                 \limsup |I_r(\rho/\epsilon)|
                        \le C\rho^{1/4-\tau/2}.                     \tag{6}
$$

相对入口给 $H_\epsilon(sP_Y Z/(GN_i))$ 的弱极限
$e^{-b-k^2/(2b)} b^{1/2} e^{-b\Lambda^2/2}C$。$H_\rho\phi$ 在变化空间强收敛。确实 $c_j$ 由 02 [系数 (1) 及高阶接口](../../20261211-ising-c4-02-entropy/front/coefficient.md)连续，固定光动量、横动量紧窗下的磁波由共同谱测试强收敛，内部预解窗可先限磁质量，再按 $k$ 分片用有限和，余尾由磁谱上盖一致消去。使用 02 [有界乘子 (1)][operator]后才以输出能量连续乘子 $d(a)$ 截断。外窗近 $b=0,\infty$ 由 $f$ 及 $\Phi$ 配 $d$ 的谱界截尾。固定实推进保持强收敛。

如 t16y 初值末节，先在 $|sP_Y|>\delta$ 光滑除去 $sP_Y$，再用上一段的带界在固定 $\rho$ 下令 $\delta\downarrow0$。中心带为 $o(1)$，余下只读 $\ell\lesssim\delta/\rho$，有任意 $\ell$ 正幂。代 $b=\rho x,\ k=\sqrt{\rho x}\,v$，
$$
 \lim I_r(\rho/\epsilon)=
       \int e^{-\rho x-v^2/2}
         \big\langle\phi_X(x,\sqrt{\rho x}\,v),
                    e^{-\rho x\Lambda^2/2}C\big\rangle
                                            \frac{dx}x\,dv .       \tag{7}
$$

## 读取系数

取 $\tau<d_1<1/2$。$C$ 在 $(1+\Lambda)^{-d_1}$ 图内。对 $|k|\le c$，$\mathcal W_X(k)$ 在正 $d_1$ 图连续且一致有界，由 10 [磁系数稿 (5) 后][residue]的预解余弦分片，因 $|q_i-k|$ 有正下盖，$A_{q_i}$ 保持长度。$d((M^2+k^2)/(2x))$ 是偶 Schwartz 质量窗，固定半范数至多按 $x+x^{-1}$ 多项式增长。由 t16y 全重数初值 (2) 的长度图演算，$\phi_X(x,k)$ 在此图随 $k$ 连续，界为 $C f(x)(x+x^{-1})^B$。$\Phi$ 项直接用 $J$ 作用在相同 Schwartz 窗，按 t16w [质量和长度 (1)–(2)][scalar]分片即可。故在 (7) 以支配收敛送 $\rho\downarrow0$。由调和性，$k=0$ 时 $d(M^2/(2x))$ 在配对中只给一。磁点按 $n c_*$ 标定，$\int f(x)dx/x>0$，故 (6) 给
$$
              \langle C,\mathcal W_X(0)\rangle
                    = n c_* \sum_i l_i q_i^{-2j} c_j(X^{[|q_i|]}).
                                                                    \tag{8}
$$

$j\ge2$ 取单频即得 (2) 首行。$j=1$ 时 (8) 说明
$$
          \langle C,A_q J[(m^2+q^2)^{-1}]\rangle
                       -n c_* q^{-2}c_1(X^{[|q|]})
$$
与非零 $q$ 无关。取 $q\to+\infty$。第二项趋零。首项中 $A_q$ 在正 $d_1$ 图收缩，输入的同图范数至多 $C q^{-2+\beta-1/2}$。确实用 $m/q$ 下的单位预解窗，磁单位花 $h_X(q)$，长度按 $1/q$ 缩小；单位预解的长度指数尾对切线一致。于是常数为零，得到缺少的一阶。

在 $d=1$ 以预解对 $d$ 展开。固定 $q$ 时左侧按 10 [预解分片][residue]在整个割平面全纯，用 $\Re\sqrt d>0$，因此与[共同扇区](sector.md)按解析唯一性给 (2) 次行。当 $n>0$，固定 $z>0$ 取 $d=z^2/q^2$ 后，左边乘 $d$ 正是 $\langle C,A_q J[(1+m^2/z^2)^{-1}]\rangle$。按 10 磁系数 (4) 所引的位置无奇异部分及零点无原子，先将长度权移到两端再用 Riemann–Lebesgue，得 (3)。$n=0$ 时按同稿 (6) 前的竖线反演，$A_q$ 的这一列对全部偶 Schwartz 窗为零。$q=0$ 由标定直接成立。这里不要求当 $n=0$ 时弱极限非零。

**用途和限制。** 只要某一列的原入口历史有界，便能在其极限切线上识别所有正倍率的极点，而不必先有 $h_X(1/L)\|\mathbf1_{\Lambda\le L}C\|=O_\varepsilon(L^\varepsilon)$。若全部实际切线的全部 $c_j$ 恒为一，则 (1) 的左侧随 $R\to\infty$ 必对 $Y$ 一致趋于无穷，故 10 原入口的历史积分亦然。这仍留下历史发散，以及出现非零极点响应后如何使压力取等两个问题。未证明 Comparator C。

[source]: ../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[inlet]: ../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md
[residue]: ../../20261211-ising-c4-10-replica-coupling/orbit/residue.md
[initial]: ../../20261211-scale-rigidity/sphere/initial.md
[rest]: ../../20261211-scale-rigidity/sphere/rest.md
[history]: ../../20261211-scale-rigidity/sphere/history.md
[operator]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[sector]: ../../20261211-ising-c4-10-replica-coupling/orbit/sector.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
