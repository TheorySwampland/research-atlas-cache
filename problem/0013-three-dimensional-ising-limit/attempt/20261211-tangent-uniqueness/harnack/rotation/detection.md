# 联合纪录反例必须有固定角频率的范数损失

Lacia，t16v。用[联合纪录 (2)–(5)](weighted.md)、[角平均弱局域性 (1)](weak-spin.md)、08 [磁偶极 (1)][dipole]、07 [一次波的原列检验 (7)–(8)][record]及相应上游。固定题定实际切线族，不要求磁系数全一。角窗紧性仅为下文的充分条件，未把[未归一局域波的角紧性][fan]用于可增长的整波。

## 角弧上的代价

取[联合纪录 (2)](weighted.md)的 $w_i$，$W_i=ibw_i$，$\sigma=\beta-1/2+\eta<1/4$。$F$ 是任一实光滑紧支时空窗，$F_t(x)=t^{-3}F(x/t)$。沿用[弱局域性稿](weak-spin.md)的 $Z_i^\chi$。在长度 $\epsilon\le1$ 的弧上若
$\|\chi\|_\infty+\epsilon\|\chi'\|_\infty\le1$，则
$$
  \boxed{\qquad
    \|Z_i^\chi(F_t)\|\le C_F \epsilon^{1-\sigma}
                          t^{-1-\eta}g_{X_i}(t),\qquad 0<t\le1 .
        \qquad}                                                     \tag{1}
$$
对每个固定弧权，还可在左端乘 $(1+tD_i)^k$，$D_i$ 为物理能量，$k$ 固定。常数可依赖 $k$。在 (1) 及下文对角权作实线性组合，包括 $\chi_m=2\cos(m\theta)$，$m\ge1$，$\chi_0=1$，相应投影记作 $\Pi_m$。

为证 (1)，在物理质量与静止自旋 $j$ 的直积分中用无旋转标架。固定动量 $p$，外能量 $D=p^0$，$b_\theta=p\cdot n_\theta$，$n_\theta=(1,\cos\theta,\sin\theta)/\sqrt2$。取惯性系中送 $p$ 至静止的变换，零轴像的角记 $\psi(\theta)$。有
$$
       |\psi'|=M/(\sqrt2 b_\theta),\quad
          b_\theta\le\sqrt2 D,\quad |b'_\theta|\le D .
$$
首式由相邻零轴的内积，亦见 07 [低端小角公式][low]。在该标架内对 $ib_\theta\widehat F(tR_{-\theta}p)$ 乘一份 $e^{\pm i j\psi(\theta)}$ 和与 $\theta$ 无关的单位相位。正质量时 $b_\theta>0$。取模与按角分部一次给乘在 $w_i$ 的逐点系数上盖
$$
       C_{F,N}\epsilon\,D(1+tD)^{-N}
                              \min(1,D/(\epsilon |J|)).
$$
$J=0$ 时只取一。分部时相位导数的倒数为 $\pm\sqrt2 b_\theta/J$，故 $b_\theta$ 很小时无损失。外测度为 $dD\,d\phi$，$M\le D$。按 $D\le1/t$ 及 $D\asymp L=2^k/t$ 分档，首档也取 $L=1/t$。对 $|J|>L/\epsilon$ 再分二幂，按联合纪录及滑动幂，积分后每档范数至多
$$
      C_N \epsilon L^{3/2}(1+tL)^{-N}
                    (L/\epsilon)^\eta h_{X_i}(L/\epsilon).
$$
高 $|J|$ 的和收敛，因为 $\sigma<1$。最后用 $h_{X_i}(1/t)=\sqrt t\,g_{X_i}(t)$ 即得 (1)。这一步只用[联合纪录](weighted.md)，可先于[弱局域性](weak-spin.md)使用。

## 只须固定角频率的强紧

取 $F$ 为支在 $Q_1$、非负、积分一、空间径向的固定实光滑窗。$\vartheta$ 表第一空间轴的镜射，$P_-=(1-\vartheta)/2$。在任一[联合纪录列](weighted.md)上，以下表不可能每项都跨切线强预紧，
$$
    \boxed{\qquad
         e^{-D_i} P_-\Pi_m Z_i(F_t),\qquad
            m=0,1,\ldots,\quad t=2^{-k},\quad k=1,2,\ldots .
          \qquad}                                                   \tag{2}
$$
严格地，取 (1) 中全部弱极限的共同子列。由[角平均弱局域性 (1)](weak-spin.md)，弱极限在 $V_{16t,X}$。这些空间对 $\vartheta$ 及空间转动不变。$\Pi_m$ 与 $\vartheta$ 对易，且总角频率的有限投影在共同强列上强收敛，故未阻尼的镜奇项也在该实空间，翻号奇、角频率绝对值为 $m$。假设 (2) 中各项皆可取强极限，按对角线取同一子列。08 [磁偶极 (1)][dipole]及 (1) 给实数 $a_{t,m}$，使
$$
  \limsup_i\left\|e^{-D_i}
     (P_-\Pi_m Z_i(F_t)-a_{t,m}\Xi_{x,i})\right\|
                     \le C_{F,m} t^{\gamma-\eta},
       \qquad |a_{t,m}|\le C_{F,m}t^{-\eta},
                                                                    \tag{3}
$$
$t$ 充分小，$\Xi_{x,i}=i(b-a)\Phi_i/\sqrt2$。这里 $e^{-D_i}\Xi_{x,i}$ 强收敛见 07 [一次波检验][record]。$m\ne1$ 时由正交可取 $a_{t,m}=0$。对 $m=1$，因左端第一项在所有 $t$ 上有共同上盖，且 $\|e^{-D_i}\Xi_{x,i}\|$ 有共同正下界，亦可取 $a_{t,1}$ 有界。第一项上盖可在 (1) 的证明中把 $(1+tD)^{-N}$ 换成固定的 $C_N(1+D)^{-N}$，使用 $e^{-D}$。

在 $e^{-D_i}\Pi_m$ 后用点型 $W_i$ 替换 $Z_i(F_t)$ 只需 $C_m t$，因空间径向窗在角积分中不动，$|\widehat F(tp)-1|\le C_F t D$。故对任意固定 $H$，
$$
  \lim_{t\downarrow0}\limsup_i
     \left\|e^{-D_i}\sum_{m=0}^H
            P_-\Pi_m\, ib\,(w_i-\sqrt2 a_{t,1}\Phi_i)\right\|=0
                                                \qquad (H\ge1).
                                                                    \tag{4}
$$
用 $P_- ib\Phi_i=\Xi_{x,i}/\sqrt2$，尺度 $t$ 取上述二幂。只在 $P_1$ 上恢复角尾，$P_1=\mathbf1_{\{M,|J|\le L_0\}}$ 与 $P_-,\Pi_m$ 对易。在该带，旋转导数作用于 $b_\theta e^{\pm i j\psi}$ 的系数至多 $C(D+L_0)$，因为 $|j\psi'|b_\theta\le C|J|$。乘 $e^{-D}$ 对壳积分并用 (2) 的纪录归一，得到 $m>H$ 的总范数至多 $C/H$，共同于 $i,t$。因而 (4) 中可在 $P_1$ 上去掉有限角截止。

在 $0\le k\le1$、$2L_0+2\le b\le2L_0+3$，有 $a\le b/2$。镜射交换 $a,b$，按 07 [原列末段][record]只对内波附加一枚保持 $P_1$ 和磁列的酉。逆三角不等式给去掉角截止后的左边至少
$$
       c_{L_0}\|P_1(w_i-\sqrt2 a_{t,1}\Phi_i)\|\ge c_{L_0}>0 ,
$$
与 (4) 矛盾。特别联合纪录上的弱极限公式本身只会压低固定角槽的弱磁正交余项，不能代替 (2) 所需的强紧。

## 若有强紧可得的范围

若独立得到每条联合纪录列上 (2) 的紧性，则[联合纪录 (1)](weighted.md)成立，某些固定 $A,C<\infty$ 对所有 $X,q,d$ 有效。比较相邻倍率的实投影系数，和 07 [纪录 (1)][record]同理得到
$$
   \|\mathbf1_{\{M,|J|\le L L_0\}}
       (V_{X,q}(d)-b_{X^{[q]}}(d)\Phi_X)\|
         \le C d^{-A}h_X(L)(L/q)^\eta,\qquad 0<L\le q .             \tag{5}
$$
这里 $b_X=d\,a_X$ 为 07 实轴稿的系数，正弦时取零。确实对固定 $d$ 送低带至零已有唯一系数，联合带含整份单磁投影。若需恢复所有静止角，可在 $M\le L L_0$ 按[零点消去](weighted.md)取 $B=C d^{-1/2}(1+\log(q/L))^2$，$|S|\le B$ 用 (5) 于 $BL$，余下的角尾按 $q/L$ 的任意固定负幂支付。若 $BL>q$，则 $q/L\le C_\epsilon d^{-1/2}(q/L)^\epsilon$，直接用粗界。放大 $A$、略减 $\eta$ 后仍是同类式。该恢复先换到 $L$ 单位，故只付 $q/L$ 的对数。尚未得到 (5) 的无条件版本。

[dipole]: ../../../20261211-ising-c4-08-even-spectrum/screen/dipole.md
[record]: ../../../20261211-ising-c4-07-radial-comparison/pole/record.md
[low]: ../../../20261211-ising-c4-07-radial-comparison/commutator/low.md
[fan]: ../../../20261211-ising-kac-fold/modular/fan.md
