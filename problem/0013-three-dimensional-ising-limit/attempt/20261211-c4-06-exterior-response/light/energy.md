# 完整两光线等式的能量极限

本端为 ising-c4-06。采用不变概率和相应增广网。输入为 [07 完整向量 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/global/vector.md)、[08 全剖面速度 (1)](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)、[02 调和波](../../20261211-ising-c4-02-entropy/harmonic.md)及 [02 长度表达 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)。这些上游工作稿只作候选。本文与[等距式](isometry.md)配合，不预设内部位置概率无原子。

## 记号与结论

内部质量为 $M$，实数 $v>0$ 是总横动量。记
$$
 G(f)=\int f(x)\mu(dx),\quad \nu(q)=I-G(e^{iqx}),\quad
 \kappa=G(x^2)=\Lambda^2,\quad D_v=(1+M^2/v^2)^{1/2}.
$$
$\mu$ 总量为一、一阶矩为零、各值强交换。$J_t,J_w$ 是两张剪切质量波的嵌入，范数平方为 $D$。用
$$
 \begin{aligned}
 v_q&=J_t\frac{q^2}{M^2+q^2}-J_w\frac{Mq}{M^2+q^2},
     &Z_q&=Z-v_q,\quad Z=J_t1\quad(\Lambda>0),\\
 S(q,r)&=r^2\nu(q)Z_r,
     &\mathscr R(v)&=\text{07 稿的换轴自伴酉，强交换于 } M .
 \end{aligned}
$$
取 $g\in C_c^\infty(\mathbb R\setminus\{0\})$，暂取实值。约定 $g(x)=\int\varphi(q)e^{iqx}dq$。定义
$$
 \begin{aligned}
 B_g(x)&=g''(-x) Z+\int\varphi(q)q^2e^{-iqx}v_q\,dq ,\\
 K_v(g)&=G(e^{ivx}g''(-x))Z+
            \int\varphi(q)q^2 G(e^{i(v-q)x})v_q\,dq .
 \end{aligned}
$$
$B_g$ 的范数采用 $\int\langle B_g(x),\mu(dx)B_g(x)\rangle$。把 $Z$ 先限在 $\Lambda>\epsilon$ 后取极限。则
$$
 \boxed{\quad
       \|D_v(v^2G(g)Z_v+\mathscr R(v) K_v(g))\|
                             =O_g(v^{-1/2})\quad(v\to+\infty).
       \quad}                                                       \tag{1}
$$
此外 $\sup_{v\ge1}\|D_v K_v(g)\|<\infty$。后一条及其精确极限见[等距式](isometry.md)。不带 $D_v$ 的 (1) 直接对应 07 的磨光方法。能量权使下一步的相对位置二阶矩可以取等。

## 调和能量的差

对实剖面 $f$ 光滑有界，$f(0)=0$，全剖面速度在内部质量上的读数为
$$
      \Gamma_f=G(f'^2)-G(f')^2 .
$$
这是将 $Y$ 方向的导数平方扣掉，参见 [02 内部型 (3)](../../20261211-ising-c4-02-entropy/harmonic.md)。若 $\|f''\|_\infty\le L$，由质心及方差公式有 $|G(f)|\le L\kappa/2,\ \Gamma_f\le L^2\kappa$。按调和能量的推导，对 $r\ne0$，
$$
 \|(M^2+r^2)^{1/2}G(f) Z_r\|^2
       =\langle Z_r,\Gamma_f Z_r\rangle\le C L^2 |r|^{-1}.
                                                                    \tag{2}
$$
上式中没有把 $Z_r$ 当作全局二次向量。具体按 02 取紧长度波近似 $Z_{r,\epsilon}$，其范数为 $O_r(\epsilon^{-1/2})$，$(M^2+r^2)Z_{r,\epsilon}$ 的范数为 $O_r(\epsilon^{-5/2})$ 且支在 $\Lambda\le C\epsilon$。因此在移过 $G(f)^2$ 后这一源只花 $O_r(L^2\epsilon)$，对应图收敛也由该稿给出。

当 $v/2\le r\le3v/2$，记 $u=Z_r-Z_v$。在同样近似下将两个源相减，新增普通项 $(v^2-r^2)Z_{r,\epsilon}$，其余小长度项仍趋零。于是
$$
 \begin{aligned}
 \|(M^2+v^2)^{1/2}G(f)u\|^2
     &=\langle u,\Gamma_f u\rangle
              +(v^2-r^2)\Re\langle G(f)u,G(f) Z_r\rangle\\
     &\le C L^2 |v-r|^2 v^{-3}.                                     \tag{3}
 \end{aligned}
$$
这里用 $\|\Lambda^j Z_r\|\le C_j |r|^{1/2-j}$ 及 $\|\Lambda^j u\|\le C_j |v-r|v^{-1/2-j}$，$j=1,2$。这些由参考长度中的 $e^{-|r|s}(s^{-1}+|r|)$ 和 $r e^{-|r|s}$ 以及截锥投影比较给出，差用参数微分。

对 $\nu(q)$ 分成 $1-\cos(qx)$ 与 $-\sin(qx)$ 两项作上盖，无须两项对 $Z_r$ 正交。综合 (2)–(3) 得
$$
      \|D_v(S(q,v-q)-v^2\nu(q) Z_v)\|
                      \le C |q|^3 v^{-1/2}\qquad(|q|\le v/2).
$$
外侧 $|q|>v/2$ 用 (2) 给 $\|D_v S(q,r)\|\le C q^2(|r|^{1/2}+|r|^{3/2}/v)$，$r=0$ 取零。以 $\varphi$ 积分并用 $\int\varphi=0$，
$$
          \left\|D_v\left(\int\varphi(q)S(q,v-q)dq
                            +v^2 G(g)Z_v\right)\right\|=O_g(v^{-1/2}).       \tag{4}
$$

## 交换后的有理项

由 07 的向量等式，
$$
  \mathscr R(v) S(q,v-q)
      = S(v-q,q)-q^2(v-q)^2\mathcal E(v-q,q).
$$
第一项的 $\varphi$ 积分按定义恰为 $K_v(g)-\int\varphi(q)q^2 v_q\,dq$，按 Hilbert 范数先积，含 $Z$ 的部分用小长度截断。第二项带前置负号的积分为
$$
          \int\varphi(q)q^2 v_q\,dq+O_g(v^{-1})                    \tag{5}
$$
在 $D_v$ 图范数中成立。这里使用了 $u=0$ 以及没有其他输出方向的完整式。

核对 (5)。取正行 $[\,\cdot\,]_+=J_t^*+iJ_w^*$，除以 $D$，写 $z=iM$。负行改 $z\mapsto-z$。被积函数除去 $\varphi$ 为
$$
    \frac{q^2(v-q)^2}{(v+z)^2}
                   \left(\frac{q}{q+z}-\frac{v-q}{v-q-z}\right).
$$
第一项将 $(v-q)^2$ 展开。对 $k=0,1,2$，$\int\varphi(q)q^{2+k}q/(q+z)\,dq$ 在 $M$ 大时迅降，因为所有多项式矩均为零，且实 $q$ 上 $|q/(q+z)|\le1$。$M$ 小时有界。于是将 $(v-q)^2/(v+z)^2$ 换为一只花 $O_g(v^{-1})$，余下恰是 $v_q$ 的正行。

第二项对 $M\le1$，把 $(v-q)^3/(v-q-z)$ 除至真分式 $z^3/(v-q-z)$，积分后的多项式项为零，真分式绝对值至多 $M^2$。对 $M\ge1$，将此真分式按 $q=0$ 扣至任意固定阶，余项由 $C_n |q|^n M^{2-n}$ 上盖。乘 $D_v/(v+z)^2$ 后其模的额外因子至多 $v^{-2}$，故 $L^2(dM)$ 范数为 $O_g(v^{-2})$。这也说明 (5) 中的有限图范数是对积分整体而言。逐项的 $v_q$ 一般不在 $M$ 的域中。

将 (5) 代回 (4)，以 $\mathscr R(v)$ 的等距性得 (1)。所用上盖未把不同自旋逐一截断取极限。
