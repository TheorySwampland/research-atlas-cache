# 从成功支返回真空的条件信息

本页沿用[过滤上盖 (6)](filter.md#相反方向及平滑)和[固定缓冲交换 (1)](flip.md)。先给一条无需矩阵阶数的转换不等式，再说明能直接得到的楔形例子。这里的正距条件不覆盖[双曲胞 (2)](ball.md#待证单胞条件)的全部接缝。

## 失败支的信息预算

令 $X,B,Y$ 彼此对易，取 $P\subset X,Q\subset Y$ 两个有限矩阵因子。设 $\omega$ 在 $P\vee B\vee Q$ 上受
$$
                       \omega\le C\tau_P\otimes\sigma_{B\vee Q}
                                                                    \tag{1}
$$
支配，右侧用正规态。取自伴压缩 $T\in((B\vee Y)')^{\bar\otimes2}$ 交换交织两份 $P$，保留[过滤稿](filter.md) 的标准性和模导数条件。写 $D=(\operatorname{id}\bar\otimes\omega)(T^2)$，$r=1-\omega(D)$，$h_2(r)=-r\log r-(1-r)\log(1-r)$。则
$$
 \boxed{\displaystyle
 \begin{aligned}
   I_\omega(Q:P\vee B)-I_\omega(Q:B)
      \le {}&2\pi\langle T\Omega_2,
                       (\mathbf K_{B\vee Y}-\mathbf K_B)T\Omega_2\rangle\\
             &+r\log(C/r)+h_2(r).
 \end{aligned}
 }                                                                  \tag{2}
$$
按连续性处理零质量。式 (1) 若对所有 $P,Q$ 可用同一常数，且同一个 $T$ 交织 $X$，则 (2) 直接上盖完整 $d_\omega(X:Y\mid B)$。

因 $0\le D\le1$ 且它与三份被测代数对易，原态在这三份上的限制是成功向量 $\sqrt D\,\Omega$ 与失败向量 $\sqrt{1-D}\,\Omega$ 所给两正泛函之和。将支号作为独立的经典记录空间 $F$ 加在 $P$ 一侧，用互信息链式和遗忘支号的数据处理。原条件互信息至多为两支条件互信息的加权和再加 $I(F:Q\mid B)$。最后一项不超过 $I(F:Q\vee B)\le h_2(r)$，因为 $F$ 是经典标记。成功支由[过滤稿 (6)](filter.md#相反方向及平滑) 处理。失败支归一后记作 $\eta$，则 $\eta\le (C/r)\tau_P\otimes\sigma_{B\vee Q}$，故
$$
            I_\eta(Q:P\mid B)\le I_\eta(P:B\vee Q)
             \le D_{\rm rel}(\eta\Vert\tau_P\otimes\sigma_{B\vee Q})
             \le\log(C/r).
$$
这里第一项用有限矩阵因子链式，第二步是乘积参照态的相对熵恒等式，末步亦可用[相对熵积分式](https://arxiv.org/pdf/2607.05195#page=37)或模相对熵的序上盖。证得 (2)。

## 以完整楔作条件

令 $W$ 为一枚固定楔，$B=\mathcal M(W)'$，$D_{\rm in}\Subset D_{\rm out}$ 为严格内含于 $W$ 的固定两枚同心菱形。中间可插入[交换向量稿](flip.md)的固定几何。设 $Y_\tau$ 是与 $B$ 对易的标准网片代数，使 $B\vee Y_\tau$ 标准，且
$$
          [Y_\tau,\ \Delta_W^{it}\mathcal M(D_{\rm out})
                                 \Delta_W^{-it}]=0
                            \qquad(|t|\le\tau).                    \tag{3}
$$
当 $\tau\to\infty$，一致于实际磁切线，
$$
            d_\omega\big(\mathcal M(D_{\rm in}):Y_\tau\mid B\big)
                                        \longrightarrow0 .          \tag{4}
$$

确实取一枚略大于 $D_{\rm in}$、严格小于 $D_{\rm out}$ 的菱形作实际被交换区。按[固定缓冲交换 (1)](flip.md) 选择 $U$，以 $|t|\le\tau^{-1}$ 内的固定光滑非负概率权的伸缩作共同楔模群平均得 $T$。小时间内仍严格交换 $D_{\rm in}$，而且较大楔模群作用在 $T$ 上达 $\tau-\tau^{-1}$ 的时间仍在 $((B\vee Y_\tau)')^{\bar\otimes2}$ 内，由 (3)。因 $U$ 是酉，(1) 的小时间连续性给 $r=1-\|T\Omega_2\|^2=o(1)$。按[模滞留上盖 (2)](modular.md) 有
$$
  2\pi\langle T\Omega_2,(\mathbf K_{B\vee Y_\tau}-\mathbf K_B)
                                    T\Omega_2\rangle
                  \le C_\epsilon e^{-(2\pi-\epsilon)\tau} .
$$
取稍小的 $\epsilon$ 先用该稿，再吸收各阶模群导数产生的固定次 $\tau$ 幂。$B\vee Y_\tau\subset\mathcal M(D_{\rm out})'$，故 t13v [中间因子 (2)](../../20261211-ising-kac-fold/modular/factor.md#交换子局部化) 和[乘积支配 (10)](../../20261211-ising-kac-fold/modular/split.md#真空受乘积态支配) 在固定间隔下提供同一 (1)。代入 (2) 即得 (4)。这里 $d$ 使用[单侧有限因子定义](intrinsic.md)，要求 $Y_\tau$ 有该稿的矩阵逼近，或只对它的有限子因子取上确界。

同一证明中若只保留成功支，对固定充分小的平滑带宽，成功质量一致大于 $1/2$，这一支的完整条件互信息有任意 $\epsilon>0$ 的指数上盖 $C_\epsilon e^{-(2\pi-\epsilon)\tau}$。回到真空时 (4) 只得趋零，未由 (1) 证明失败概率本身有定幂界。
