# 从无穷远磁点启动时的总物理耗散

Lacia，ising-07。采用[无穷远点 (1)–(4)](infinity.md)、[预解像的物理图 (1)–(8)](pole.md)、[全权对易子 (2)](../ground/half.md)、t16v [单尺度跳率 (1)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)和各自候选输入。固定实际切线，$B=A+Q$，$G_t=e^{-tB}$，$\Lambda=\Lambda_X$。去常数复二次空间的内积对第二槽线性。设 $F_t=G_t\Lambda$。虽然 $\|F_t\|_2\asymp1/g(1/t)$ 在零端平方不可积，物理能量满足
$$
 \boxed{\qquad
          \int_0^\infty \|D F_t\|^2\,dt\le C .
       \qquad}                                                       \tag{1}
$$
这个上盖对全部实际切线一致。证明给出强一点的
$$
   \boxed{\qquad
         \|D(B+i\omega)^{-1}\Lambda\|^2
                   \le C (1+|\omega|)^{-1-\epsilon}
                             \quad(\omega\in\mathbb R)
         \qquad}                                                     \tag{2}
$$
其中 $\epsilon>0$ 一致。这里的梯度是物理时钟的 $D$，未将它换成二次时钟的加权梯度。

## 带频率的磁环

取[物理图稿](pole.md#用磁环逼近)的 $\varphi_l$、$c_l$、$Z_l=\xi(\varphi_l)/c_l$，记
$$
       W_{r,l,\omega}=(Q+r^2 A+i\omega)^{-1} Z_l,\qquad
       W=W_{1,l,\omega},\qquad W_\omega=(B+i\omega)^{-1}\Lambda .
$$
把复时间频率带入该稿 (2)–(8)，仍有
$$
     \|W\|_\infty+\|A W\|_2\le C,\qquad
       |\langle A W,Z_l\rangle|\le \frac{C}{(1+l^2) K(l)}=:a_l .   \tag{3}
$$
$a_l$ 在大半径趋零。具体核对全部涉及频率之处。

* 上确界上盖用 $G_t Z_l$ 的热积分，额外因子模为一。磁窗坐标式给
$$
     |\langle A W,Z_l\rangle|
       =|\langle B W,\xi(\varphi_l/(1+|y|^2))/c_l\rangle|
       \le \frac{C\|Z_l\|^2}{1+l^2},
$$
  因 $\|BW\|\le\|Z_l\|$，非负磁窗的二次范数可用点态权比较。
* 该稿 $M_L$ 的上确界另取全部 $\omega\in\mathbb R$，初始有限性仍由一般二次图和 $\|BW\|\le\|Z_l\|$。长度 $r$ 换元后频率为 $\omega/r$。两半径差方程中额外的 $i\omega$ 在同差互测取实部时消失。故[逐环 (4)–(5)](pole.md)及 $\mathcal I$ 的计算仍成立。物理梯度的高矩估计分实、虚部作即可。
* 在[标记对角 (7)](pole.md)取实部，即对实、虚两槽分别作对角后求和。$\Re\langle A W,B W\rangle=\Re\langle A W,Z_l\rangle$。该稿 (8) 使用实乘子，原样成立。故仍得 $M_L^2\le C(1+M_L^{1+\epsilon'})$，取 $\epsilon'$ 充分小正数，证明 (3)。

置 $w(y)=\sqrt{1+|y|^2}$，$V=DW$，$Z=w V$，$J_R=\{R\le1+|y|<2R\}$，$R\ge1$ 为二幂。于是
$$
    \int_{J_R}|Z|^2d\mu\le C R^{2\beta-1},\qquad
    \mathfrak h(V)+\|V\|^2+\mathfrak h(Z)\le C .                    \tag{4}
$$
$\mathfrak h$ 是无权标记型。第二部分用 $\mathfrak h(V)=\|AW\|^2$ 和标记对角式。未包含 $\|Z\|^2$。

## 每一环的额外小量

以下 $l\ge1$，$\Omega=2+|\omega|$。由[远点热流 (1)](far.md)有 $\|\mathbf1_{(0,E]}(B)Z_l\|\le C E^\beta$，$E\ge1$。在 $E=\Omega$ 截断后对其上各二幂带求和，得 $\|W\|_2\le C\Omega^{\beta-1}$。故
$$
            \|V\|^2\le\|W\|\,\|A W\|\le C\Omega^{\beta-1}.
$$
取任意固定 $0<\delta<2-2\beta$，则存在 $\eta>0$，对任意各阶矩有共同上盖的非负面记录量 $Y$，有
$$
      E\!\left[Y\int_{J_R}|Z|^2dM_\xi\right]
                              \le C_\delta \Omega^{-\eta} R^{2\beta-1+\delta}.
                                                                    \tag{5}
$$
确实无权积分的另一上盖 $C R^2\Omega^{\beta-1}$ 与 (4) 插值，就以任意小的 $R^{\delta/2}$ 费用得到频率的严格负幂。再按[轻微加权 (5)](pole.md)的高矩证明和插值，取高阶矩足够大，仍有一个严格负幂，余下位置损失至多 $R^{\delta/2}$。常数允许依赖 $Y$ 的各阶上盖。

## 反对称项

估计虚部
$$
             |\Im\langle A W,B W\rangle|\le C\Omega^{-\eta'}
                         \quad\text{某个 }\eta'>0 .                 \tag{6}
$$
按[全权对易子 (2)](../ground/half.md)的首个积分或 t16v [封顶 (1)–(4)](../../20261211-tangent-uniqueness/shell/stationary/cap.md)，它至多是常数乘以下积分的绝对值，
$$
       \int k(y,z)\,
           \frac{w(y)^2-w(z)^2}{w(y)w(z)}
           \big(\overline{Z_y}Z_z-\overline{Z_z} Z_y\big)\,d\nu ,
          \qquad d\nu=\pi(d\xi)M_\xi(dy)M_\xi(dz).
$$
此处对每个固定 $l,\omega$ 取 $W$ 的实部及虚部，均在 $B$ 算子域，故可使用封顶的强图及两相反权的型界通过。没有先将 $\Lambda$ 放进这个积分。

两环分离 $R\ge8S$ 时，分式至多 $CR/S$，按[跳核 (6)](../ground/frequency.md)及 (5)，该对环的费用至多
$$
                 C\Omega^{-\eta}(RS)^{\beta-1+\delta/2}.
$$
反向同理。现在两环可比，$y\in J_R$，置 $b_R=1/(\Omega R^2)$。对距离 $d=|y-z|>b_R$，各档 $d\asymp\ell R$ 的费用按[跳核 (5)](../ground/frequency.md)至多
$$
       C\Omega^{-\eta}R^{2\beta-2+\delta}
                                  (1+|\log\ell|)^{\beta_*}.
$$
先和 $\ell\gtrsim b_R/R$，再和 $R$，仍得频率的严格负幂。

对 $d\le b_R$，把积分的反对称差写回 $V$，有
$$
  |(w(y)^2-w(z)^2)(\overline{V_y}V_z-\overline{V_z}V_y)|
                  \le C d\, |V_y-V_z|\,|Z_y| .
$$
第一份跳差按 (4) 的无权型和[有界势](../shell/form.md)控制。另一份所需积分满足
$$
 \int_{y\in J_R,\ d\le b_R} k(y,z)d^2|Z_y|^2\,d\nu
        \le C R^2\big(b_R^2\mathfrak h(V)+b_R\|V\|^2_{J_R^+}
                       + b_R^2 R^{-1}\|V\|^2\big) .                 \tag{7}
$$
这里 $J_R^+$ 是固定倍加宽的环。确实先以 $CR|V_y|$ 上盖 $|Z_y|$，再把 $V$ 换为 $\chi_R V$，$\chi_R$ 在 $J_R$ 上一、支在 $J_R^+$ 上，斜率 $C/R$。按 t16v [跳率 (1)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)对 $d\le b_R$ 的各二幂档求和，再对 $\mathfrak h(\chi_R V)$ 用[乘法 (3)](../../20261211-tangent-uniqueness/harnack/rotation/axis.md)即得 (7)，因为 $b_R\le1$。右边对 $R$ 求和至多 $C/\Omega$。因此微距离全部合并后一次 Cauchy，至多 $C/\sqrt\Omega$。这证明 (6)。

## 回到时间

由 $B W=Z_l-i\omega W$，
$$
   |\omega|\,\|D W\|^2\le a_l+C\Omega^{-\eta'} .
$$
固定 $\omega$ 先使 $l\to\infty$。[无穷远点 (1)](infinity.md)及有界算子 $(B+i\omega)^{-1}B$ 给 $W\to W_\omega$ 于二次空间，(3) 给物理图的弱收敛。因此 $D W$ 强趋 $D W_\omega$，由二次范数差和算子图上盖即可。$a_l\to0$，合并 $|\omega|\le1$ 的 (4) 得 (2)。这个次序避免将含 $a_l/|\omega|$ 的上盖在整条频率轴上误积分。

最后 $t\mapsto \mathbf1_{t>0}F_t$ 作为二次空间值函数在时间上一次可积，因为 $1/g(1/t)\lesssim t^{-\beta}$，大时间用谱隙。其 Fourier 变换是 $W_\omega$，可先对有限 $B$ 谱段验证。对任一 $N$，先用有界算子 $D\mathbf1_{[0,N]}(A)$ 及 Plancherel，得
$$
  \int_0^\infty \|D\mathbf1_{[0,N]}(A)F_t\|^2dt
      \le \frac1{2\pi}\int_{\mathbb R}\|D W_\omega\|^2 d\omega .
$$
此处也可先只在分布意义使用 Plancherel，右端已有限。单调送 $N\to\infty$ 即得 (1)。同一论证用 (2) 乘 $|\omega|^{2\sigma}$，给物理梯度的时间零延拓具有任意 $0<2\sigma<\epsilon$ 的二次 Sobolev 正则性。
