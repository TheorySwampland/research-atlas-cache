# 逐胞两份三点势的等势条件

Lacia，ising-09。用[原质量的删除系数 (3)–(5)](loss.md)、[相对损失 (1) 及末节][relative]、[共同短距三次比 (4)](ratio.md)、[三次变分 (1)、(4)](../deform/value.md)及所引候选。取同一张实际切线 $X$、$Y=X(k\,\cdot)$ 与原列的同一份非零极限 $\mu$。此处直接保留三点核，不假定逐组三标在两个场中有序，也不要求 $\mu$ 有有限二点方差。

[relative]: ../../20261211-ising-kac-fold/response/deficit.md
[cell]: ../../20261211-ising-c4-10-replica-coupling/tilt/cell.md

## 陈述

沿用[删除系数稿](loss.md)的条件、$x_C=Q_X(\infty\nu_C),\ \nu_C=\mu|_C,\ M_C=|\nu_C|,\ r_C=M_C/x_C,\ L_C=M_C r_C^2$ 和 $H_J^\circ$，$C$ 为第 $J$ 层平移格的非空胞。以下 $P_Z$ 是 $Z=X,Y$ 的真三次项，$P_Z(v)=-[s^3]Q_Z(sv)$，按三标核积分，$D P_Z(v;x)$ 是一阶密度。置 $\chi_X=1,\ \chi_Y=c$，其中 $c$ 为共同短距比的下确界。记
$$
     B_C=\sum_{Z=X,Y}\int
       \left| D P_Z(\nu_C;x)-\frac32\chi_Z r_C^2\right|\,d\nu_C(x).
$$
对每个 $\xi>0$，所有充分大 $J$ 有
$$
 \boxed{\qquad
       \mathbb E_\sigma\sum_C ( B_C-\xi L_C )_+
                     \le C_\xi\log(2+J) H_J^\circ .
 \qquad}                                                            \tag{1}
$$
特别 $|2P_Z(\nu_C)-\chi_Z L_C|\le 2 B_C/3$。这里允许 $r_C$ 没有共同正下界，而且不必先丢去 $r_C$ 仍很大的胞。

定义只在原测度上取方向的三点容量
$$
    \kappa_{Z,C}^{-2}
       =\inf\{2P_Z(v):v\ge0,\ |v|=1,\ dv/d\nu_C\in L^\infty(\nu_C)\}.
$$
还有
$$
 \boxed{\qquad
      (\chi_Z-o_J(1))\,x_C^{-2}\le
                  \kappa_{Z,C}^{-2}
                 \le 2P_Z(\nu_C)/M_C^3 .
 \qquad}                                                            \tag{2}
$$
下盖对几乎处处的平移及其每个非空胞同时成立，右端直接试用 $\nu_C/M_C$。这是沿 $\nu_C$ 的容量，未将其扩大为支撑闭包上所有概率测度的容量。按 $N\le J<2N$ 等权、$\sigma$ 均匀、$x$ 按 $\mu/|\mu|$ 取样并取 $C\ni x$，有依概率收敛
$$
    \frac{2P_Z(\nu_C)}{L_C}\to\chi_Z,\qquad
    \frac{2D P_Z(\nu_C;x)}{3 r_C^2}\to\chi_Z,\qquad
    \frac{Q_Z(\infty\nu_C)}{x_C}\to\frac1{\sqrt{\chi_Z}} .          \tag{3}
$$
因此这里的极限比对应两份真实三次项本身，也对应在同一受限测度上的两份饱和荷。

## 在原表上比较极小方向

先用联合列的原表 $h=\mu_n/t_n$，以下本节的 $\nu,M,x,y,d,r,L$ 皆为第 $n$ 张表的同一枚胞中的读数，省略下标 $n,C$。即 $\nu=\mu_n|_C,\ x=Q_X(\nu/t_n),\ y=Q_Y(\nu),\ d=M-y$，并令 $G=(M-F(x,y))_+$，其中 $F$ 仍是[截断透视式](../tail/charge.md#结论)。选 $J$ 足够大。$h|_C$ 的全尺度归一磁荷上盖趋零，因为半径不超过胞宽时有[首个强球 (6)][cell]的共同包络，更大半径用本胞荷和滑动幂。$Y$ 表 $\nu$ 同理，由[同支撑容量比较](../tail/charge.md#随机分组)取得。记 $V_Z$ 为[三次变分式](../deform/value.md)的值。于是有对所有非空胞一致的 $\omega_J\to0$，使
$$
       |V_X(\nu/t_n)-x|\le\omega_J x,\qquad
                      |V_Y(\nu)-y|\le\omega_J d .                 \tag{4}
$$
第一项用[磁荷相对精度 (1)](continuum.md)，第二项须用[损失相对精度 (1)][relative]。本处及下文的 $\omega_J$ 可改取较大的一致趋零包络。由[原质量误差 (5) 的证明](loss.md#固定饱和荷改变同胞的原剂量)，
$$
       \left|y-\frac{M}{\sqrt{1+c r^2}}\right|
                  \le G+\omega_J d+C t_n^2 M,\qquad d\le G+C L.
$$
由于 $y\ge d_0 M,\ r\le C_0$，得到
$$
     \left|\frac{M^3}{V_Y(\nu)^2}-M-c L\right|
                      \le C(G+\omega_J L+t_n^2 M).                 \tag{5}
$$

在 $Y$ 的变分式 (4) 中取极小概率测度 $z\nu/M$。其密度 $z$ 相对 $\nu/M$ 由 $M/V_Y(\nu)$ 上盖，故 $0\le z\le C$，$\int z\,d\nu=M$。有
$$
      \frac{M^3}{V_Y(\nu)^2}=\int z^3\,d\nu+2P_Y(z\nu).
$$
对任意 $0\le w\le C_1$ 且 $\int w\,d\nu=M$，$C_1$ 固定，$X$ 变分式和 (4) 给
$$
      2P_X(w\nu)\ge \frac{M^3}{V_X(\nu/t_n)^2}
                         -t_n^2\int w^3\,d\nu
                    \ge (1-\omega_J)L-C_{1}' t_n^2 M .
$$
因为[共同短距 (4)](ratio.md#小支撑上可以精确使用共同短距常数)对所有非负同窗有效，有
$$
          2P_Z(w\nu)\ge(\chi_Z-\omega_J)L-C_{1}''t_n^2 M
                                  \quad(Z=X,Y).                    \tag{6}
$$
在此令 $w=z$。代回 (5)，由 $z^3-3z+2=(z-1)^2(z+2)$ 得
$$
    \int (z-1)^2\,d\nu+
       \sum_{Z=X,Y}|2P_Z(z\nu)-\chi_Z L|
                      \le C(G+\omega_J L+t_n^2 M).                 \tag{7}
$$
对 $X$ 的上盖还用了 $P_Y(z\nu)\ge(c-\omega_J)P_X(z\nu)$。本步骤中的 $t_n^2 M$ 不能在 $r$ 很小时逐胞直接忽略，固定层传递可消去它。

## 从极小方向回到原测度

活跃条件给
$$
           0\le DP_Z(\nu;x)\le C \quad \nu\text{ 几乎处处},
              \qquad P_Z(\nu)\le C d .                              \tag{8}
$$
第一式由 $b_Y(\nu;x)\ge d_0$ 和[实梯度指数上盖 (3)][relative]。在 $B\subset\mathbb R^3$ 内，$Q_Y(\nu|_B)\ge d_0\nu(B)$，故该上盖中的各层局部荷平方和控制以质量计算的各层平方和，后者与 $DP_Z(\nu;x)$ 可比，两份二点在固定倍率下可比。第二式用[合并望远镜 (4)](../audit/compact.md)于本胞及后代。因 $z$ 有统一上盖，逐槽替换、Cauchy 及 (8) 给
$$
 \begin{aligned}
     |P_Z(\nu)-P_Z(z\nu)|
        &\le C\int |1-z| DP_Z(\nu;x)\,d\nu(x)\\
        &\le C\left(d\int (z-1)^2\,d\nu\right)^{1/2}.
 \end{aligned}
$$
因而对任意 $\varepsilon>0$，$J$ 充分大时，(7) 给
$$
      |2P_Z(\nu)-\chi_Z L|
           \le \varepsilon L+C_\varepsilon(G+t_n^2 M).
$$
固定 $J$，沿近极大列传到 $\nu_C$。对几乎处处的 $\sigma$，有限三标核在去对角紧集上可传递，近对角尾由[极限变分 (1)](station.md)一致消去。固定胞荷用[饱和胞荷 (15)](../entropy/root.md)取共同子列。于是
$$
      |2P_Z(\nu_C)-\chi_Z L_C|
                     \le \varepsilon L_C+C_\varepsilon G_C .        \tag{9}
$$
同理，(6) 先对严格正连续乘子归一后传递。可先选可数稠密族，随后用 $\nu_C$ 几乎处处的共同有界逼近及三标核的可积性，获得所有允许的 $w$。$\omega_J$ 不依赖 $C_1$，依赖 $C_1$ 的项已随 $n\to\infty$ 消失。这就证明了 (2)。

## 有号方向给出两份等势

对任意 $|a|\le1$，取 $w=1+h a$，$0<h<1/2$。按 (2) 归一后有
$$
       2P_Z(w\nu_C)\ge(\chi_Z-o_J(1))L_C(1+h\bar a)^3,
                            \qquad \bar a=M_C^{-1}\int a\,d\nu_C .
$$
用 (9) 和非负三标核展开左端，二阶及以上余项至多 $C h^2P_Z(\nu_C)$。对 $a$ 和 $-a$ 同时使用，得
$$
 \left|\int a\left(2DP_Z(\nu_C;x)-3\chi_Z r_C^2\right)d\nu_C(x)\right|
     \le C\left(h+\frac{\varepsilon+o_J(1)}h\right)L_C
                       + C_{\varepsilon,h}G_C .
$$
取 $a$ 为括号的符号，先选 $h$、再选 $\varepsilon$，最后取 $J$ 充分大。故对每个 $\xi>0$，$B_C\le(\xi/2)L_C+C_\xi G_C$。用[自选费用 (3)](loss.md)即得 (1)。

若 $B_C>\xi L_C$，则 $M_C=x_C^{2/3}L_C^{1/3}$。因而按[删除稿相同的 Hölder 步骤](loss.md#代回极限驻性)，这些胞的平均总质量上盖为
$$
         C_\xi\{N^{3p-1}\log^2(2+N)\}^{1/3}\to0 .
$$
这证明 (3) 前两项，第二项在其余胞上用 Markov 不等式即可。下文给出末项及更强的全剂量式。

## 整条胞内剂量曲线

对 $s>0$ 记
$$
    u=s^2\chi_Z r_C^2,\qquad
      a=(1+u)^{-1/2},\qquad \psi=\frac u{1+u},\qquad
       \varepsilon_C=\omega_J+B_C/L_C ,
$$
其中 $\omega_J\downarrow0$ 可取确定的共同包络。按[固定梯度 (2)](../entropy/trace.md)读取 $b_Z(s\nu_C;x)=DQ_Z(s\nu_C;x)$。对几乎处处的 $\sigma$ 及每枚非空胞，同一份估计对**全部** $s>0$ 成立，
$$
 \boxed{\quad
 \begin{aligned}
   \left|\frac{Q_Z(s\nu_C)}{s M_C a}-1\right|
                          &\le C\varepsilon_C\psi,\\
   \frac1{M_C}\int |b_Z(s\nu_C;x)-a^3|\,d\nu_C(x)
                 &\le C\left(\sqrt{\varepsilon_C}+\varepsilon_C\right)a\psi .
 \end{aligned}
 \quad}                                                             \tag{10}
$$
其中 $a$ 是磁荷缩小比例，$\psi$ 是平方比例的损失。第一行允许 $s\to\infty$，直接得到 (3) 末项。第二行在 $s r_C$ 有上盖时控制梯度相对误差，在 $s r_C$ 无界时按较大的尺度 $a$ 计费，未得相对于 $a^3$ 的共同误差。

先说明有限剂量的三次公式在本处的用法。对任意 $0\le v\le 2s\nu_C$，用同一变分式
$$
    V_Z(v)=\sup_{0\le w\le v}
       \left\{\frac32|w|-\frac12\int (dw/dv)^3\,dv-P_Z(w)\right\}
$$
及[三次变分 (4)](../deform/value.md)的倒数式。按原证明，正向截断超过 $v$ 的区域只会提高目标，倒数式使用相对 $v$ 有界的密度。对几乎处处的平移，存在同一 $\omega_J\to0$ 使
$$
       |Q_Z(v)-V_Z(v)|\le
                    \omega_J\min\{Q_Z(v), |v|-Q_Z(v)\}.             \tag{11}
$$
具体在 $\nu_{n,C}=\mu_n|_C$ 上先取任意 $0\le v_n\le 2s\nu_{n,C}$ 且 $v_n\Rightarrow v$，可由连续乘子逼近取得。$s$ 固定时，最终 $2s\nu_{n,C}\le h_n|_C$。以 (4) 所用全尺度弱荷上盖和容量比较，应用[损失相对精度][relative]，其 $\omega_J$ 不依赖 $s$。$Q_Z$ 按[固定剂量传递](station.md#有限三点能量的传递)收敛。$V_Z$ 的上极限将试验 $w_n\le v_n$ 取弱聚点，非负三标积分由尾紧和无碰撞连续性收敛，$\int(dw_n/dv_n)^3\,dv_n$ 下半连续，由连续函数的凸对偶表示。下极限先在 $v$ 上试连续乘子 $0\le w/v\le1$，再作共同有界几乎处处逼近。由此得到 (11)。一旦固定 $\sigma$ 使原测度在所用网面零测，同一传递对任意给定的 $s,v$ 都成立，未在变动 $s$ 上交换稠密化极限。

在 $V_Z(s\nu_C)$ 的倒数式，用 (2) 及 Jensen 下盖能量和局部幂项，用原方向 $\nu_C/M_C$ 上盖，得
$$
    1+(1-o_J(1))u
       \le\frac{(sM_C)^2}{V_Z(s\nu_C)^2}
       \le 1+(1+C B_C/L_C)u .
$$
故 (10) 第一行对 $V_Z$ 成立，并有 $V_Z\le C sM_C a$。当 $u\ge1$，(11) 直接给真实读数结论。当 $u<1$，$s M_C-V_Z(s\nu_C)\le C(1+B_C/L_C)sM_C u$，把 (11) 中的损失换成这一项至多再付常数，亦得第一行。

证明梯度式。记 $\nu=\nu_C,\ M=M_C$，取 $|\varphi|\le1,\ 0<h\le1/2$，$v=s(1+h\varphi)\nu$。因为 $Q_Z(v)\le(3/2)Q_Z(s\nu)$，且 $|v|-Q_Z(v)\le P_Z(v)$，(11) 此时的绝对误差至多
$$
                  C\omega_J(1+B_C/L_C) s M a\psi .
$$
在 $V_Z(v)$ 试用 $w=a v$，有
$$
      Q_Z(v)\ge
           \tfrac12(3a-a^3)|v|-a^3P_Z(v)
                           -C\varepsilon_C s M a\psi .
$$
$h=0$ 时前两项之和与 $s M a$ 之差至多 $C(B_C/L_C)s M a\psi$，由 $u a^3=a\psi$。沿 $h$ 的一阶系数等于
$$
        s\int\varphi\left(\tfrac12(3a-a^3)
                                      -s^2 a^3 DP_Z(\nu;x)\right)d\nu(x)
         =s a^3\int\varphi\,d\nu+O\big((B_C/L_C)s M a\psi\big).
$$
二阶及以上项按非负三标核至多 $C h^2(1+B_C/L_C)s M a\psi$。由真实磁荷的凹性，$Q_Z(v)-Q_Z(s\nu)\le h s\int\varphi b_Z(s\nu)\,d\nu$，固定测度上由共同逼近传递。结合第一行后，以 $\varphi$ 取 $a^3-b_Z(s\nu)$ 的符号，得
$$
     \frac1M\int |b_Z(s\nu)-a^3|\,d\nu
          \le C\left(\frac{\varepsilon_C}{h}
                            +h(1+\varepsilon_C)\right)a\psi .
$$
取 $h=\tfrac12\min(1,\sqrt{\varepsilon_C})$，零误差时送 $h\downarrow0$，即得 (10)。此处试验方向与有效源一同变动，避免在 $u\ll1$ 的一端额外出现无 $\psi$ 的余项。

因为 $B_C/L_C\to0$ 在前述原质量抽样下依概率成立，(10) 的两份归一误差均可先对全部 $s>0$ 取上确界，再在同一抽样下取依概率极限。可测性可用正有理剂量和实轴连续性。上述等势条件并未比较两个表在一份任意外加背景中的点梯度。
