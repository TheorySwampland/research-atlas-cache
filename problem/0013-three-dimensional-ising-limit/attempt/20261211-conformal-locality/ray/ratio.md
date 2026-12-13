# 两个频率的比值与二阶矩

Lacia。沿用[反向定值 (1)](contact.md)的记号和前提，另用 02 [单次取样矩 (1)][moment]对点源 $U$ 的结论。令 $\zeta$ 为 $c$ 在长度紧带的相容代表，故 $c(w)=\langle\zeta,w\rangle$，内积右线性。设
$$
     d(q)=\frac{q^2}2 c(Q Z_q),\qquad q\ne0 .
$$
则 $d$ 一致有界、偶，存在统一 $\epsilon>0$ 使
$$
 \boxed{\quad
    c(\nu(q) Z_r)= d(q)+O\big((|r|/|q|)^\epsilon\big),
                          \qquad 0<|r|\le |q| .
 \quad}                                                            \tag{1}
$$
这里的分离式也由 02 提出。只需对 $\zeta$ 作一次取样，免在奇异的 $Z_q$ 上取额外矩。

## 代表的取样矩

由 02 [应力光线 (1)][quotient] 及[全偶首项 (1)][even] 的伴随，取 $A\ge1$，
$$
     w_A=\frac{e^{-A^2 M^2}U}
                    {\langle U,e^{-A^2 M^2}U\rangle},\qquad
     \|L_1(w_A-\zeta)\|\le C A^{-\eta}.
$$
具体地，分子限制在 $M\le1/A$ 及更高二幂带，逐带对 $E_u L_1$ 的误差取伴随，乘 $C\sqrt u$ 及所在带的热衰减。超过一时改用两项的粗界。分母 $\asymp1/A$。按[取样矩 (1)][moment]换单位，对 $R\ge A$，
$$
         \|\mu(x^2\mathbf1_{|x|>R})^{1/2}w_A\|
                     \lesssim A^{3/2}(A/R)^{\epsilon_0}.
$$
因 $L_1$ 上该乘子至多一，取 $A=R^\gamma$，$\gamma>0$ 足够小，得到 $\zeta$ 的同一读数在 $L_1$ 内有严格幂。按 $R$ 求和并换单位得
$$
    \big\|\mu(|x|^{2+2\epsilon})^{1/2} L_l\zeta\big\|
                        \le C l^{3/2+\epsilon}\qquad(l>0) .          \tag{2}
$$
换单位时 $\|L_l\zeta\|\lesssim\sqrt l$，额外长度幂来自位置。也可在 $L_l$ 上直接用 $w_{Al}$ 作逼近，比率 $R$ 不变。

## 互换

在每一份概率上有
$$
 \left|\frac{\nu(r)}{r^2}-\frac Q2\right|
 \le C |r|^\epsilon\mu(|x|^{2+\epsilon})
 \le C |r|^\epsilon \Lambda\,\mu(|x|^{2+2\epsilon})^{1/2}.
$$
用均值零及二阶 Taylor，取 $0<\epsilon<1$。配以 (2) 及 $Z_q$ 在 $l<\Lambda\le2l$ 的上界，可得
$$
 \left|c\big((\nu(r)/r^2-Q/2)Z_q\big)\right|
 \le C |r|^\epsilon \sum_{l\in 2^{\mathbb Z}}
                         l^{2+\epsilon} e^{-|q|l/2}
 \le C |r|^\epsilon |q|^{-2-\epsilon}.
$$
乘 $q^2$ 后由反向定值稿的交换律得 (1)。$d$ 的粗界直接用 $Q$ 逐层求和。

## 低质量的分离

由 02 [全换轴 (3)][vector] 也有
$$
 \boxed{\quad
   \|E_u(\nu(q)Z-J_t1-d(q)U)\|
      \le C\sqrt u\,(u/|q|)^\eta,\qquad 0<u\le |q|.
 \quad}                                                            \tag{3}
$$
确实 $q^2 Q Z_q/2$ 的首项正是 $d(q)U$，误差按反向定值稿逐层界。另一项 $q^2(v_q-2qv'_q)/(M^2+q^2)$ 在低质量段与 $J_t1$ 相差 $O(\sqrt u\,u/|q|)$。撤换轴时只在 $U,J_t1$ 上估静止自旋，余项直接用酉。这里 $J_t1$ 取质量带上的值，没有把它当成长度零源。还可控制单枚剪切预解。对 $0<|r|\le u\le|q|$ 有
$$
     \| E_u\mu(e^{iqx}) v_r\|
      \le C\sqrt u\,(u/|q|)^{\eta'} .                              \tag{4}
$$

(4) 不用把长度约 $1/|r|$ 的 $Z_r$ 当成小长度。取两光线向量 (2)，令 $s=q+r$，得到
$\nu(q)Z_r=\mathscr R(s) q^2\nu(r)Z_q/r^2+q^2\mathcal E(q,r)$。前一项由 (1) 及全偶首项估计在 $E_u$ 内为 $d(q)U$ 加所需误差，因为 $\lvert\nu(r)/r^2\rvert\le Q/2$，$|q|\ge2u$ 时 $|s|\ge |q|/2$。正行的后一项为
$$
    \frac{q^2 s z}{(s+z)^2(q-z)(r+z)}
             =\frac z{r+z}+O(u/|q|),\qquad z=iM .
$$
正是 $J_t1-v_r$ 的正行加误差，负行同理。与 (3) 相减即得 (4)，$\eta'=\min(\eta,\epsilon,1)$。$|q|<2u$ 用普通范数。常数与 $r$ 无关。

[moment]: ../../20261211-ising-c4-02-entropy/beam/moment.md
[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[quotient]: ../../20261211-ising-c4-02-entropy/track/quotient.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
