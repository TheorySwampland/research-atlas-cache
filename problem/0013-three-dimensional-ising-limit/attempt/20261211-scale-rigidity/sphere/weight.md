# 用实预解尾保留全重数平方的阶

采用[长度投影 (1)–(5)](project.md)的记号和前提，另用 03 [实预解尾 (1)–(4)][bessel]、[单向积分 (1)–(4)][primitive]及 05 [独立复核 (1)–(3)][check]。以下只补与 $V_X(d)$ 的比较及参数范围，不再重证预解恒等式。仍在单条实际切线内，$J$ 为首谱所在的任一固定紧段，$J\subset(1,\infty)$，不是磁波嵌入。令 $\delta=(d-1)/2$。对 02 [单磁范数 (1)][variance]的量有
$$
 \boxed{\quad
     |\delta_X(1)-\delta|^2+|e_X(1)|^2+E_X(1)
                    \le C_J V_X(d),\qquad d\in J .
       \quad}                                                       \tag{1}
$$
相较于前稿，$E_X$ 一项保留了原本的平方。特别[检测代价 (1)](detect.md)有 $\Delta_X\ge c_J E_X(1)$。

## 参考参数

取 $\beta-1/2<\delta_0<1/2$。当 $\delta\ge\delta_0$，按[高斯检验 (3)](project.md#高斯磁波给出候选指数)的同一论证得 $V_X(d)\ge c_{J,\delta_0}>0$，因为 $u_0^{\delta_0}B(u_0)$ 一致趋零。于是 (1) 由共同上盖成立。以下限制 $\delta\le\delta_0$。

03 和 05 的原式取 $\delta\in[\alpha-1/2,\beta-1/2]$。这里将固定比较参数扩至 $(0,1/2)$ 的任一紧段。核对所需改动如下。

* 03 的[尾分解][bessel]在大 Fourier 参数下的可积性只需 $\beta-1/2-\delta<1/2$，小端由 Gaussian 支配。其质量谱增长用的仍为真实滑动上下幂。因此参考尾的平方积分 $C_{\delta,q}^{\rm r}$ 仍为 $O(q^{-3+\alpha-1/2}+q^{-3+\beta-1/2})$。本稿不使用该稿对多种窗比值的尾估计。
* 05 [固定质量计算 (2)][check]在长度平方零端用 $\delta<1$，$j_\delta$ 的实轴多项式界用 $\delta>0$。无穷远积分因子要求 $-1/2-\delta+(\beta-1/2)<0$，仍满足。05 [预解平方 (2)][virial]的展开本身容许任意实比较参数。

## 从两个长度窗到实预解

$q>0$，置
$$
      f_q(S)=\int_0^\infty (2t)^{-\delta}
                          e^{-qt-S^2/(4t)}\,dt,\qquad
      R_q(m)=1/(q+m^2).
$$
这里 $f_q$ 写在长度端。对 03 的 $G^{\rm r}_{q,T^2}$，在本端 $P_T=\mathbf1_{\Lambda\le T}$ 的记号下有
$$
 \begin{aligned}
    \mathcal A_q(T)&=P_T I G^{\rm r}_{q,T^2}\\
      &=-\int_T^\infty f'_q(S)
                              (P_T IF_S-IF_T)\,dS,\\
    \mathcal K(q)&=\int_0^\infty 2T\|\mathcal A_q(T)\|^2\,dT
                      =C_{\delta,q}^{\rm r}-\|\Lambda I R_q\|^2 .
 \end{aligned}                                                      \tag{2}
$$
撇号为长度导数。确实，$\partial_S F_S=S^{2\delta-1}j_\delta(mS)/(2^{\delta-1}\Gamma(\delta))$，故 $f_q\partial_S F_S\,dS$ 正好是 03 实预解被积式在 $s=S^2$ 的换元。固定 $m$ 分部得到 $-f_q(T)F_T-\int_T^\infty f'_q F_S\,dS$，两项都属于实际磁二次空间，投影后即得首式。末行是 03 稿 (1)。

以下点号表 $q\partial_q$。对 $1/2\le q\le2$，在 $0<S\le1$，
$$
      |f'_q(S)|+|\dot f'_q(S)|\le C S^{1-2\delta_0},
$$
大端按 $e^{-c S}$ 衰减。用小 $t$ 处以 $S^2/t$ 换元、大 $t$ 处的指数即可。故
$$
      \sup_{T>0}\frac{2T}{w(T)}
         \int_T^\infty\frac{|f'_q(S)|^2+|\dot f'_q(S)|^2}{w(S)}
                      \,dS\le C_J .
$$
零端指数为 $1-4\delta_0>-1$。对 (2) 的 $S$ 积分用 Cauchy 后按 $2T\,dT$ 积分得
$$
       \mathcal K(q)+\int_0^\infty 2T\|\dot{\mathcal A}_q(T)\|^2dT
                      \le C_J V_X(d),\qquad
                |\dot{\mathcal K}(q)|\le C_J V_X(d).               \tag{3}
$$
微分合法可对二阶导数使用同一上盖，在向量二次空间中取差商。这里 $w=w_{d,\sqrt2}$，要保留 (2) 第一行的 $T^2$ 与末行的 $2T$。

## 回到全内部空间

令 $N= \int R_q^3 d\rho_X$，$L_\delta$ 取 05 [全重数平方 (2)][virial]。03 单向积分和 05 复核给
$$
      L_\delta=-\tfrac12(\dot{\mathcal K}+(5/2-\delta)\mathcal K),
       \qquad
      \frac{L_\delta}{N}
        =E_X-e_X^2+(\delta-\delta_X+e_X)^2 .                        \tag{4}
$$
在 $q=1$，$N$ 一致离零，(3) 使 $E_X-e_X^2\le C_J V_X(d)$。再用[长度投影 (1)](project.md)已有的 $|e_X|^2+|\delta_X-\delta|^2\le C_J V_X(d)$ 即证 (1)。若只用 $V$ 给出的无质量权长度误差直接乘无界质量，则缺上述平方控制。

由 02 [回归平衡 (1)][balance]，若 C 失败，沿其非固定回归测度，$\Delta_X$ 有非负可积下盖 $c_J E_X(1)$，其积分严格正。这仍是下盖。没有得到反向消去。

[bessel]: ../../20261211-ising-c4-03-even-channel/support/bessel.md
[primitive]: ../../20261211-ising-c4-03-even-channel/support/primitive.md
[check]: ../../20261211-ising-c4-05/energy/primitive.md
[virial]: ../../20261211-ising-c4-05/energy/virial.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
[balance]: ../../20261211-ising-c4-02-entropy/front/balance.md
