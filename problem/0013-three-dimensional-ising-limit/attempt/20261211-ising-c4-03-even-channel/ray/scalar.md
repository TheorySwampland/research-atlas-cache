# 一槽换成逆质量迹的精确位置读数

ising-max-03，Lacia。题定模型每条实际切线。接[交叉尾](tail.md)（`d4e32293`）、02 [单切线 (2)][vector]、[正长度 (1)–(3)][zero] 及 t16w [比值 (1)、(3)][ratio]（`2a78ab67`，Git blob `61946453333b`），均保留候选前提。下列反演同 06 [异号位置密度 (2)][opp] 的静止自旋零情形。这里还允许测试波在长度零端奇异。

## 两份标量输入

在正长度上记
$$
       L_p=J_\ell\frac{M^2}{M^2+p^2}
          =-2Z-J_\ell\frac{p^2}{M^2+p^2},\qquad L_0=-2Z.
$$
令 $v=L_p$，$p\ge0$，也可取任意自旋零、翻号偶的普通向量。对非零实 $q$ 和 $x\ne0$，有
$$
 \boxed{\quad
    \frac{\langle v,\mu(dx) Z_q\rangle}{dx}
       =\frac1{2q^2}
            \left\langle \nu(-q)v,
                (J_t-i\operatorname{sgn}(x)J_w)
                         [m^3e^{-m|x|}]\right\rangle
     \quad}                                                         \tag{1}
$$
对于不一定横反射偶的普通向量，右边的 $\nu(-q)v$ 应改为 $\nu(-q)\mathfrak r v$，$\mathfrak r$ 为横反射。$m$ 为被积的剪切质量。对于 $q=0$，若 $\Lambda^2 v$ 为普通向量，右边的 $q^{-2}\nu(-q)v$ 改为 $\Lambda^2 v/2$，同一反射约定。每条半轴上右侧延拓为全纯函数。

确实 $p>0$ 时，$L_p$ 在 $\Lambda>l$ 的范数至多 $C l^{-1/2}e^{-pl/2}$，证明按 02 正长度稿 (3) 去掉正弦项并用 $J_\ell$。先取普通静止零行。把 02 两光线式左侧 $a,q$ 的输入对 $v$ 取内积，有理接触项没有静止零行，得到
$$
          \langle v,\nu(a)Z_q\rangle
            =\frac{a^2}{q^2}\langle \nu(-q)\mathfrak r v,Z_a\rangle .
                                                                    \tag{2}
$$
在 $v=L_p$ 时，把 $-2Z$ 换成 $J_\ell H_0(\epsilon M)$，用[交叉尾 (3) 后](tail.md)同样的短端估计去截断，$p=0$ 也可。此处不能把 $Z$ 在正质量的两种标签当成同一个向量。用 $Z_a=Z-J_t[a^2/(M^2+a^2)]+J_w[Ma/(M^2+a^2)]$，在右侧的 $a^2 Z$ 只给原点接触。其余两项先限质量正紧段，在 $x\ne0$ 上用 $e^{-m|x|}/(2m)$ 对应 $(m^2+a^2)^{-1}$，乘 $a$ 对应 $i\partial_x$。按[密度稿](density.md)的逆变换约定，左侧离零的逆像是所求测度的负值。恢复符号即得 (1)。撤质量窗可用 $Z_a-Z$ 范数 $O(\sqrt{|a|})$ 及右端指数衰减，$q=0$ 的传递用 $\nu(-q)v/q^2\to\Lambda^2v/2$ 和 $Z_q-Z$ 普通差趋零。

## 两个不同极限

写 $\tau_X$ 为[位置密度稿 (1)](density.md)的剪切核，$c$ 为全偶首项，$d(q)=q^2 c(\Lambda^2 Z_q)/2$。对 $p>0$ 记
$$
      H_X(p,q)=q^{-2}c\big(\nu(-q)L_p\big),\qquad
      H_X(p,0)=c(\Lambda^2 L_p)/2.
$$
实结构与横反射给 $H_X$ 实且关于 $q$ 偶。固定 $p>0$，对任意有界实 $q$，
$$
 \boxed{\quad
    \frac{\langle L_p,\mu(dx)Z_q\rangle}{dx}
       =4H_X(p,q)\tau_X(x)+O_p(|x|^{-4-\eta}).
 \quad}                                                             \tag{3}
$$
而固定 $q\ne0$，第一槽直接取 $Z$，有
$$
 \boxed{\quad
    \frac{\langle Z,\mu(dx)Z_q\rangle}{dx}
          =\frac{4(1+d(q))}{q^2}\tau_X(x)
                +O\big(q^{-2}|x|^{-4}|qx|^{-\eta}\big)
                   \qquad(|qx|\ge1).
 \quad}                                                             \tag{4}
$$
各式也允许任意固定阶位置导数，误差多相应的 $|x|^{-1}$ 幂。常数对切线一致，$\eta>0$ 可适当减小。

对 (3)，$q^{-2}|\nu(-q)|\le\Lambda^2/2$ 与指数长度界给全偶首项的二幂求和。$M\le u$ 时余项至多 $C_p u^{1/2+\eta}$。配 (1) 右槽，$m\asymp u$ 的范数至多 $C u^{7/2}\exp(-c u |x|)$，故得所列幂。$H_X$ 在 $q=0$ 连续，按每层支配收敛。对 (4) 则用 t16w 比值稿 (3) 的
$$
        \mathbf1_{M\le u}\nu(-q)Z
            =\mathbf1_{M\le u}(J_t1+d(q)U)
                                +O(\sqrt u(u/|q|)^\eta)
$$
于 $u\le|q|$。对 $u>|q|$ 由普通范数和质量上盖即可。两项配 $J_t$ 的系数之和为 $1+d(q)$，其中的一不能删掉。这里没有将 (3) 的 $O_p$ 在 $p=0$ 使用。

## 与余弦源的差

对 $p>0$，$U_p=(J_t+J_\ell/2)[p^2/(M^2+p^2)]$ 在长度上有指数尾，$c(U_p)=1$。正长度上恒有
$$
           L_p=-(Z_p+Z_{-p})-2U_p .
$$
在 $q\ne0$ 用 $\mu(e^{-iqx})=1-\nu(-q)$，得到
$$
       \boxed{\quad
          q^2 H_X(p,q)=
            -q^2\big(F(q,p)+F(q,-p)\big)
                         -2+2c\big(\mu(e^{-iqx}) U_p\big).
             \quad}                                                  \tag{5}
$$
由 (3) 和双频率密度可恢复一道真正余弦源的交叉位置尾。特别若 $a_X(p,q)=c(\mu(e^{-iqx})U_p)$，则 $p/|q|\downarrow0$ 时
$$
            q^2 H_X(p,q)=-2(1+d(q))+2a_X(p,q)
                                    +O((p/|q|)^\epsilon)
$$
由 t16w 比值稿 (1)。实际上有
$$
           \sup_{X,\ |q|/p\ge T}|a_X(p,q)|\longrightarrow0
                         \qquad(T\to\infty).                        \tag{6}
$$
此步由 t16w 指出可用 02 [变动切线振荡 (1)][decay]（Git blob `aec904984f58`）。按换单位可先取 $p=1$。$U_1$ 在变动切线上强预紧，确实在每个有限质量带由 02 [应力射线传递 (1) 后][quotient] 取子列，二幂谱尾由 $\rho_j([0,t])\le Ct$ 一致控制，较大平台可相容取对角。故调制 $U_1$ 的普通范数一致趋零。先限 $\Lambda\le L$，$c$ 的费用至多 $C\sqrt L$，其外按二幂片用 $U_1$ 的指数尾求和，给 (6)。切线的单位变换不增加常数，因为应力点源的公共倍率在 $c$ 的定义中精确抵消。这未在 (3) 中交换 $p\downarrow0$ 与 $|x|\to\infty$ 的两个极限。

[decay]: ../../20261211-ising-c4-02-entropy/front/decay.md
[quotient]: ../../20261211-ising-c4-02-entropy/track/quotient.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[ratio]: ../../20261211-conformal-locality/ray/ratio.md
[opp]: ../../20261211-c4-06-exterior-response/light/opposite.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
