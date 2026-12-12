# 极大磁荷比的切口费用

使用[逐层相对损失 (6)](increment.md)、[环带磁化](../annulus.md)、[逐站膨胀 (4)][packing]与[磁荷分配 (1)](packet.md)。本页半径用最大范数，$g(s)^2=G(0,\lfloor s\rfloor e_1)$。$h$ 是非负有限支撑场，可含硬钉，支撑点表记为 $H$，最小站距至少 $L\ge1$。写 $Q(A)=Q(h\mathbf1_A)$，$A\subset H$。同样明写 $\mu_A=\mu_{h\mathbf1_A}$。引入
$$
               \varepsilon=\sup_{x\in\mathbb Z^3,\ s\ge L}
                                     g(s)Q(H\cap B_s(x)).
$$
该量充分小。固定 $p>0$ 小于[逐层稿](increment.md)的 $p_0$、滑动衰减指数的一半及 $1/6$。取 $r\ge L$、$o$ 使
$$
     r^p g(r)m=\sup_{x,\ s\ge L} s^p g(s)Q(H\cap B_s(x)),\quad
     m=Q(H\cap B_r(o)),\quad \theta=g(r)m\le\varepsilon.            \tag{1}
$$
半径限整数，非空表时由滑动幂可取。因而 $s\ge L$ 有
$$
                 g(s) Q(H\cap B_s(x))\le\min(\varepsilon,\theta(r/s)^p).
                                                                    \tag{2}
$$
对 $T h=t k_*h$，$k>1$ 为固定整数，$0<t\le1$，相应量加撇，仍在原坐标标支持集。按[逐站膨胀][packing]和单调性，$Q'(A)\le C_k Q(A)$ 对每个 $A$ 成立，(2) 可用于像表上以 $ki$ 为心、半径 $ks$ 的球，右侧乘固定常数。

## 外部的删减

对 $i\in A\subset H$，若 $H\setminus A$ 距 $i$ 至少 $D\ge L$，则
$$
        0\le \mu_A(i)-\mu_H(i)
           \le C \mu_H(i)\theta^2
                  (r/D)^{2p}\max(1,(r/D)^p).                       \tag{3}
$$
还可以对任意子表代替 $H$，并把 $\mu_H(i)$ 换成该子表的分配。$m,r,\theta$ 仍用整表的值。像表的结论相同，右边用像表分配，常数依 $k,p$。

证明时先在 $\lambda h$ 下令 $i$ 本站为零，$0<\lambda\le1$。以 $i$ 为心其余非空环从外半径大于 $L$ 处开始，环带归一磁荷由 (2) 上盖，内半径 $s$ 时为 $C\min(\varepsilon,\theta(r/s)^p)$。按[逐层损失 (1)、(6)](increment.md)，在 $D$ 以外恢复场对 $\log b_i$ 的变化至多
$$
     C\sum_{2^j\ge D/2}\min(\varepsilon,\theta(r/2^j)^p)^2
       \le\min\left(C_p\theta^2(r/D)^{2p},
                     C_p\varepsilon^2(1+\log_+(r/D))\right).       \tag{4}
$$
若恰在一个环中间截断，用 GHS 完整删去该环上盖。现在放回 $i$ 本身的有限剂量 $u=\lambda h_i$。给定其余场在 $i$ 的无本站均值 $m_i$，梯度乘上
$$
           \operatorname{sech}^2 u/(1+m_i\tanh u)^2 .
$$
恢复外场所致的均值增量，按 GHS 和[单层磁化](../annulus.md)至多
$C\sum_{2^j\ge D/2}g(2^j)^2 Q(h_j)$，$h_j$ 为以 $i$ 为心的原表环场。乘 $\tanh u$ 后仍由 (4) 上盖，因为单站磁荷 $\tanh u$ 和该环磁荷都不超过半径 $2^{j+1}$ 的总磁荷。因此 (4) 的界在恢复本站后仍成立。取 $\varepsilon$ 充分小，用 $e^x-1\le xe^x$ 给得 (3) 的因子。按 $\lambda$ 乘 $h_i$ 积分，硬钉用共同截断极限。若原表或子表有无穷项，(2) 对共同截断仍为上盖。

## 两个切口

记 $D(A,B)=Q(A)+Q(B)-Q(A\cup B)$，只用于不交子表。由次模，$D$ 非负且随两端扩充非减。对 $A\subset H$ 有
$$
             D(A,H\setminus A)\le
                   \sum_{i\in A}(\mu_A(i)-\mu_H(i))
                    +\sum_{i\notin A}(\mu_{H\setminus A}(i)-\mu_H(i)).
$$
此处实为等式。但只需对 $A$ 一侧计费。有更方便的上盖
$$
 D(A,H\setminus A)\le C\theta^2
      \sum_{i\in A} \mu_H(i) (r/D_i)^{2p}\max(1,(r/D_i)^p),        \tag{5}
$$
$D_i$ 为 $i$ 到另一侧的距离，无另一侧时用无穷。事实上沿 $\lambda h_A$ 积分，减掉在 $h_{H\setminus A}$ 已全量放回时的梯度。刚才 (4) 的证明从未要求被放回的部分也带 $\lambda$。令原梯度为 $a$、放回后为 $b$，再令 $b'$ 是放回 $\lambda h_{H\setminus A}$ 后的值，则 $a-b\le(e^x-1)b\le(e^x-1)b'$，其中 $x$ 是对数比上盖。积分得 (5)。

于是有两种使用法。

* 若 $A$ 在半径 $M r$ 的盒内，且距补表至少 $c r$，(5) 为 $O_{M,c}(\theta^2 m)$，因为 (2) 给 $Q(A)\le C_M m$（此处取 $M\ge1$）。
* 若 $A$ 是半径 $M r$ 的盒内、距随机切面不超过 $\eta r$ 的源站，额外边界亦随机平移或有固定比例的间隙，可让期望费用为 $O_M(\eta^{1-3p}\theta^2 m)$。精确地，设在某固定 $B_{M r}$ 内选一组随机边带 $A$，对任意站 $i$，$\Pr(i\in A)\le C\eta$，且 $\Pr(i\in A,D_i\le s r)\le C_M s$，$0<s\le1$。则 (5) 对距离的负幂积分立刻给上述界。对任一子表应用时，只需把 $\mu_H$ 换成该子表的固定权。两张表可按同一个切口平均。

将 $A$ 从任一份 $D(A\cup B,C)$ 中删掉的改变量在零与 $D(A,B\cup C)$ 之间。由定义得差为 $D(A,B\cup C)-D(A,B)$。这解释了为何贴近切口的两组即使有任意多层微观接触也可移去。

## 远端的截断

若 $A\subset B_r(o)$，$B\subset H\setminus A$，$B_0=B\cap B_{M r}(o)$，$M\ge4$，则
$$
           0\le D(A,B)-D(A,B_0)\le C M^{-2p}\theta^2 m .           \tag{6}
$$
仍沿 $\lambda h_A$ 积分，这次比较 $h_{B_0}$ 已在的梯度与再恢复 $h_{B\setminus B_0}$ 后的梯度。按 (4) 外面仅多给 $C M^{-2p}\theta^2$ 的相对误差，按 GHS 可用 $\mu_A$ 付费。像表相同。

[packing]: ../../20261211-ising-kac-fold/packing.md
