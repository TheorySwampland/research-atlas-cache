# 红外预解缺口的独立复核与真面交叉项

**ising-05 第四批，Lacia，2026-12-12 UTC，条件证明。** 独立复核 03 [单向积分 (1)–(4)](../../20261211-ising-c4-03-even-channel/support/primitive.md)，另读[尺度分解 (1)–(2)](../../20261211-ising-c4-03-even-channel/support/splitting.md)。采用该端[实预解尾 (1)–(6)](../../20261211-ising-c4-03-even-channel/support/bessel.md)、本端[长度平方 (1)–(4)](virial.md)、[真面两窗 (4)](allowance.md)与[相位窗 (1)–(4)](phase.md)的候选输入。只核算相接步骤，未通审上游。固定一枚实际磁切线 $X$。本页 $\delta$ 为固定比较参数，$0<\delta_-\le\delta\le\delta_+<1/4$，点号为 $q\partial_q$。

## 核验结果

记 $f_q(m)=(m^2+q)^{-1}$，$F_j(q)=\int f_q^j d\rho$，$A=F_3$，$k(q)=\|\Lambda J f_q\|^2$。$L_\delta$ 取[长度平方稿](virial.md)未除以 $A$ 的全空间平方。采用 03 的 $C_{\delta,q}^{\rm r}$，$E_\delta=C_{\delta,q}^{\rm r}-k$。核算结果为
$$
     \boxed{\quad
      q^{5/2-\delta} E_\delta(q)
         =2\int_q^\infty h^{3/2-\delta} L_\delta(h)\,dh .
     \quad}                                                         \tag{1}
$$
幂次、系数二、积分方向和无穷远端点均与 03 一致。特别红外极限为
$$
       \lim_{q\downarrow0} q^{5/2-\delta}E_\delta(q)
                  = 2\int_0^\infty h^{3/2-\delta}L_\delta(h)\,dh
                            \quad\text{于 }[0,\infty].
$$
不能先假设有限。

## 固定质量下的标量积分

在 $m$ 固定时写 $d=m^2+q$，$u(s)={}_0F_1(\delta;-m^2s/4)$，并把实预解密度剥去 $s^{\delta-1}$，
$$
      V(s)=\frac1{4^\delta\Gamma(\delta)}
               \int_0^\infty a^{-\delta}e^{-qa-s/(4a)}\,da .
$$
设 $g(s)=\int_s^\infty t^{\delta-1}V(t)u(t)\,dt$，
$H(s)=\int_s^\infty g(t)dt$，$c(m,q)=\int_0^\infty g(s)^2ds$。在 $s>0$ 的两个等式
$$
   (s^\delta u')'=-\tfrac14m^2s^{\delta-1}u,\qquad
   (s^\delta V')'=\tfrac14q s^{\delta-1}V
$$
分别由幂级数及在 $a$ 上作一次分部得到。于是 $s^\delta(Vu'-V'u)=dg(s)/4$，因左侧导数是 $-d s^{\delta-1}Vu/4$，且无穷远值为零。这里及以下撇号是 $s$ 导数。$s\downarrow0$ 时 $V$ 有界、$s^\delta V'$ 有界，后者用 $v=s/(4a)$ 代换。$g,H$ 在零处有限。无穷远时 $V,V'$ 有指数 $e^{-c_q\sqrt s}$ 衰减，$u$ 和在 $m$ 的任意固定紧段上的一次参数导数只有多项式增长，由 03 所用 $j_{\delta+1}$ 的余弦积分即可。

用 $m\partial_m u=2s u'$，两次使用上式得到
$$
        m\partial_m g=s g'-\delta g+d H/4,\qquad
        (m\partial_m+2\delta+1)c=d H(0)^2/4.
$$
第二式用 $\int gH=H(0)^2/2$ 和 $[s g^2]_0^\infty=0$。对 $H(0)$ 另可直接先在每个固定 $a$ 计算 $\int_0^\infty s^\delta e^{-s/(4a)}u(s)\,ds$。由超几何级数为 $-\partial_b[\Gamma(\delta)b^{-\delta}e^{-m^2/(4b)}]_{b=1/(4a)}$。再乘 $a^{-\delta} e^{-qa}/(4^\delta\Gamma(\delta))$ 积分，得
$$
      H(0)=4(\delta d^{-2}-2m^2 d^{-3}).
$$
固定 $a$ 时级数绝对积分成立，随后在 $a$ 上换序只需原 $u$ 的实轴多项式上盖。特别此式适用于 $m=0$。从 $c(m,q)=q^{-3}c(m/\sqrt q,1)$ 得
$$
       (\delta-5/2-q\partial_q)c(m,q)
               =2 d^{-3}(\delta-2m^2/d)^2.                         \tag{2}
$$

在 $q$ 正紧段先将 (2) 乘相应积分因子，然后按非负性对质量积分。由实预解尾稿的热积分上盖，$0\le k\le C_{\delta,q}^{\rm r}\lesssim q^{-3+\delta_-}+q^{-3+\delta_+}$，故 $q^{5/2-\delta}C_{\delta,q}^{\rm r}$ 在无穷远消失。代入[长度平方稿 (2) 的展开](virial.md#代数展开)即得 (1)。这里未要求质量律有密度，未对低质量端或轨道测度交换无穷积分。

## 只取两枚真面窗的微分式

记 $g_R(z)=R e^{-R^2|z|^2/2}/(2\pi^{3/2})$。令 $M_0$ 为真面二次标记，$\mathsf M$ 为物理质量，$U_q=(\mathsf M^2+q)^{-1}$。取
$$
  K_{12}(q)=\lim_{R\to\infty}\Re E_\pi\int |z|^2
       \overline{D_z U_q \xi(g_R)}\,D_z U_q^2\xi(g_R)\,M_0(dz).
$$
由[相位稿 (1)](phase.md)中有限阶实预解的证明或先换单位，它等于 $\Re\langle\Lambda J f_q,\Lambda J f_q^2\rangle$，故 $\dot k=-2qK_{12}$。置 $s=\sqrt q$，
$$
          I_\delta(s)=s^{5-2\delta}E_\delta(s^2).
$$
则
$$
 \boxed{\begin{aligned}
     -I_\delta'(s)&=4s^{4-2\delta}L_\delta(s^2),\\
     L_\delta(q)
        &=\int f_q^3(\delta-2m^2 f_q)^2\,d\rho
                     +(5/4-\delta/2)k(q)-qK_{12}(q).
 \end{aligned}}                                                    \tag{3}
$$
$q$ 的微分仅作用于已经取得真面极限的函数，无须先对有限 $R$ 的位置积分求导。上式表明任意有限 $s$ 段的缺口减少量是两个真实位置配对和磁二点的确定组合。第二行是上面用到的同一份范数展开。

沿用 02 单位 $e_2=D/(4A)$，$D=\int|f_q'|^2d\rho-k$。由[余项稿 (2)–(4)](virial.md)，$d=3+\dot A/A$，有
$$
     L_\delta=L_*+A(\delta-d+e_2)^2,\qquad
     L_*=A(E_2-e_2^2)\ge0 .
$$
故即使容许每个 $s$ 分别取最佳的实系数，余量 $4s^{4-2\delta}L_*(s^2)$ 仍给 $-I_\delta'(s)$ 的下盖。这里左侧定义中的指数必须固定，不能在 (1) 内更换。与 03 [尺度分解](../../20261211-ising-c4-03-even-channel/support/splitting.md)核对，取 $h=qe^t$ 时权为 $e^{-t/2}Z_\delta(t)$，其中 $Z_\delta(t)=e^{(3-\delta)t}A(qe^t)/A(q)$。令 $r=d(qe^t)-\delta$、$w=e^{-t/2}Z_\delta$，则
$$
  w L_\delta/A
     = -2(w e_2)'+(wr)'+wr/2 .
$$
$e_2,r$ 均在 $qe^t$ 取值。用 $w'=(r-1/2)w$ 和 $E_2=e_2+\dot d-2\dot e_2$ 直接成立。因 $-1/2+\delta_+-\delta<0$，两个端项在大端都消失，与该稿 (2) 的系数相同。

## 红外换元及边界

取 $\lambda=1/s$，$X_{[\lambda]}=X(\lambda\,\cdot)/g_X(\lambda)$，$g_X^2=K_X$。由[实预解换元 (3)–(5)](resolvent.md)及 (1)，
$$
     I_\delta(1/\lambda)=\lambda^{2+2\delta} K_X(\lambda)
                               E_{\delta,1}^{\rm r}(X_{[\lambda]}) .
                                                                    \tag{4}
$$
如果 $K_X(\lambda)\asymp\lambda^{-1-2\delta}$，且 $X$ 非固定，则由 03 实预解单窗等号，$I_\delta(1)>0$。所以 $\lambda\ge1$ 时，换元后的真面单位窗缺口至少为 $c_X/\lambda$。若一枚切线上 $I_\delta(0+)$ 有限，则余项密度在 (3) 的原点端可积，见[径向位置输运](quantile.md)。没有证明每枚实际切线都有这一有限性，更没有证明端点为零。

**反测。** t16w [双径向变量](../../20261211-conformal-locality/marginal/spectator.md)的指定模型在匹配幂律下有 $E_{\delta,q}^{\rm r}$ 为正常数乘 $q^{\delta-3}$，因 $C_{\delta,q}^{\rm r}=\|f_q'\|^2$ 而 $k=(a/\delta)\|f_q'\|^2$。所以 $I_\delta(s)$ 为正常数乘 $s^{-1}$。这与 (1)–(4) 相容。该模型没有实现真实的条件磁响应，单凭这些范数等式不足以移除缺口。
