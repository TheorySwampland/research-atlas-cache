# 总横动量趋零时的应力首项

Lacia。02 与本端独立得到反向值。固定题定最近邻 Ising 的任一实际切线 $X$，下标略。采用 02 [全偶首项 (1)][even]（0c3350fb，含本端[片内整线](line.md)）、[剪切下盖 (1)][quotient]、[正长度接触 (1)–(2)][zero] 和[两光线向量 (1)–(3)][vector]（d1fd14a0）及各自上游候选。以下不取伸缩平均，不假设质量谱有密度。

## 定值

在翻号偶、正质量内部空间记
$$
 \begin{aligned}
    L_s&=\mathbf1_{\Lambda\le s},\qquad E_u=\mathbf1_{M\le u},\qquad
    U=(J_t+J_\ell/2)1,\qquad Q=\Lambda^2,\\
    Z&=J_t1=-J_\ell1/2\quad(\Lambda>0),\qquad
    v_r=J_t\frac{r^2}{M^2+r^2}-J_w\frac{Mr}{M^2+r^2},\qquad
    Z_r=Z-v_r,\\
    \nu(q)&=1-\mu(e^{iqx}),\qquad
    F(q,r)=q^{-2}c\big(\nu(q) Z_r\big),\qquad qr\ne0 .
 \end{aligned}
$$
$Z,Z_r$ 在正长度紧带读，$\nu(q),Q$ 都在零长度为零。$c$ 表全偶首项的线性系数，$\|c L_s\|\le C\sqrt s$。则
$$
 \boxed{\quad
    F(q,r)=F(r,q)=F(-q,-r),\qquad
          F(q,-q)=-\frac1{4q^2} .
 \quad}                                                            \tag{1}
$$
这把 07 的[标量软硬检验 (7)][soft]换成逐切线对全输出的强式。存在 $\eta>0$，统一有
$$
  \left\|E_u\left(\nu(q)Z_{-q}+\tfrac14 U\right)\right\|
            \le C\sqrt u\,(u/|q|)^\eta,\qquad 0<u\le |q| .          \tag{2}
$$

## 两个极限

按 $l<\Lambda\le2l$ 分片，$l$ 遍历二幂。由正长度接触界及 $\mu$ 的一阶矩为零，
$$
 \|\mathbf1_{l<\Lambda\le2l}\nu(q)Z_r\|
    \le C\min(q^2 l^2,1)l^{-1/2} e^{-|r|l/2}.
$$
故 $c$ 的逐片作用绝对可和，离两轴的紧段上连续。把 $\nu(q)Z_r$ 换为 $c(\nu(q)Z_r)U$ 时，在 $E_u$ 上每片的误差为右端乘 $C(ul)^{1/2+\eta}$，$ul>1$ 时由两项的普通范数上盖也成立。特别 $|q|\asymp|r|$ 时求和正好得到 (2) 的余项。横反射保 $U$，同时翻转两参数，给同时翻号。这里不把分片投影和 $E_u$ 交换。

令 $s=q+r,\ z=iM,\ R(s)=(s-z)/(s+z)$。02 两光线向量式 (2) 投到真实剪切正行 $[\,\cdot\,]_+=J_t^*+iJ_w^*$ 后，用两次首项得到
$$
 F(q,r)-R(s)^2 F(r,q)
    =\frac{s z}{(s+z)^2(q-z)(r+z)}
                           +o_{L^2(d\rho_2;\,M\le u)}(\sqrt u).        \tag{3}
$$
这里 $q,r$ 可在离零紧段中随 $u\downarrow0$ 变化。取 $s$ 固定非零，$R(s)\to1$ 一致，右端有理项为 $O_{q,r}(u)$。因 $\rho_2([0,u])\gtrsim u$ 得到交换对称，延拓至 $s=0$。

再固定 $q$，取 $s=u,\ r=u-q$。由
$$
                1-R(s)^2=\frac{4s z}{(s+z)^2}
$$
及 $\rho_2([c_0u,u])\gtrsim u$（某个固定 $c_0>0$），可在这一段消掉共同因子。故
$F(q,u-q)\to-1/(4q^2)$。这一步使用同一切线上的小质量与小总横动量，先令 $s=0$ 会失去定标。得 (1)–(2)。

[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[quotient]: ../../20261211-ising-c4-02-entropy/track/quotient.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[soft]: ../../20261211-ising-c4-07-radial-comparison/metric/contact.md
