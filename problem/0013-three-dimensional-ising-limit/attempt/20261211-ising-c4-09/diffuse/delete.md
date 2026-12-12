# 任意可测部分的饱和删除和精确二阶余量

Lacia，ising-09。沿用[极限变分 (1)–(9)](station.md)。以下明取[10 端完整压缩 (1)][price]的代价，按[饱和导数稿](../entropy/root.md#平均胞价的传递)接入极限变分。即不用额外平方奖励，$R_j$ 用共同平移平均，
$$
 \begin{aligned}
   A(x)&=b_X(x)[f]-\epsilon\{Q_X(x)+m_X(x)[f]\}-\Lambda(x),\\
   G(y)&=L(y)-P(y),\qquad
   L(y)=-b_Y(y)[f]+\sum_j v_j R_j(y),\\
   P(y)&=\delta_0|y|+\zeta S(y),\qquad \delta_0=\delta+w_\infty,\\
   S(y)&=\sum_{j\ge0}a_j g_j^q\,\mathbb E\sum_{C\in\mathcal P_j}y(C)^{q+1}.
 \end{aligned}
$$
$\mathcal P_j$ 为边长 $2^{-j}$ 的平移格，$g_j^2=K_X(2^{-j})$。$\Lambda$ 是 $X$ 侧平均胞价，含 $Z_\eta$ 与非负层权的二次版，$v_j\ge0$ 可和。两表均用给定的同一枚非负分离概率探针 $f$。取满足[极限变分 (1)](station.md)的非零极限控制 $\mu$，$M_0=A_\mu+G(\mu)$，$A_\mu=\lim_{s\to\infty}A(s\mu)$。三点能量有限。$c=c_*>0$ 是共同短距三次比。各输入均保留候选状态。

## 任意删除

给定任意可测 $E$，令 $\nu=\mu|_E,\ \sigma=\mu-\nu$，记
$$
      A_{\sigma}(a)=\lim_{s\to\infty} A(s\sigma+a\nu)
                       \quad(0\le a<\infty).
$$
单调性及 $A_\mu$ 下盖保证极限有穷，且 $A_\sigma(a)\downarrow A_\mu$ 当 $a\to\infty$。不要求 $E$ 有内点、边缘无质量，或保留部分与删除部分有间隙。则
$$
 \boxed{\qquad
 \begin{aligned}
  0\le A_\sigma(0)-A_\mu
    &\le G(\mu)-G(\sigma)\\
    &=\int_0^1(1-r)\, \mathcal H_{\mu-r\nu}[\nu,\nu]\,dr,
          \qquad \mathcal H_y=-D^2G(y).
 \end{aligned}
 \qquad}                                                          \tag{1}
$$
积分只在 $r<1$ 读二阶。更一般地，对 $a>0,\ 0\le u<a/\sqrt c$ 有
$$
  \boxed{\quad
  0\le A_\sigma(a)-A_\mu\le
    G(\mu)-G(\sigma+u\nu)+P\left(\sigma+\frac{u\nu}{\sqrt{1-cu^2/a^2}}\right)
                                     -P(\sigma+u\nu).
  \quad}                                                           \tag{2}
$$
右端对全部 $u$ 取下确界仍成立，包括 $u>1$ 的许可部分。取 $0\le u\le1$ 时，$G$ 的差仍可用 (1) 中把 $\nu$ 改为 $(1-u)\nu$ 的二阶积分。此处两边的支撑均按测度限制解释，不把 $A_\sigma(0)$ 当作任意开覆盖的硬钉值。

先对固定 $a>0,u>0,s$ 充分大在[双源式 (3)](station.md)中试
$$
     x'=s\sigma+a\nu,\qquad y'=\sigma+u\nu.
$$
对固定 $s$ 的乘子有正上下界。依次令 $u\downarrow0$（若需要）、$a\downarrow0$（若需全删），读数连续性只在固定 $s$ 使用。特别 $a=0$ 时须先令 $u=0$。计费乘子在 $E$ 内为 $u/\sqrt{1-cu^2/a^2}$，外部为 $(1-c/s^2)^{-1/2}$。最后送 $s\to\infty$，得到 (1) 的不等式及 (2)。$E$ 边界任意这一点用的是原测度下有界可测乘子的逼近，不在强场已经趋于无穷的列上直接移动边界。

## 二阶项的系数

按[极限驻性 (8)](station.md)，$DG(\mu)[\nu]=0$。若 $v=\mu-r\nu,\ 0\le r<1$，则
$$
 \begin{aligned}
   \mathcal H_v[\nu,\nu]
      &=D^2(b_Y(v)[f])[\nu,\nu]
          +\sum_j v_j\mathbb E\sum_C
                       (-D^2 Q_Y(v_C)[\nu_C,\nu_C])\\
      &\quad+\zeta q(q+1)\sum_j a_j g_j^q\,
                \mathbb E\sum_C v(C)^{q-1}\nu(C)^2 .
 \end{aligned}                                                     \tag{3}
$$
首项不要求沿整段有确定符号。由[薄集二阶界 (9)](thin.md)和[有限三点能量的方向传递](station.md#精确的一阶条件与有号二阶条件)，首项在以下两值之间，
$$
    -2b_Y(v)[\nu]K_Y(\nu,f),\qquad
    12m_Y(v)[f]P_Y(v,\nu,\nu)+2b_Y(v)[\nu]K_Y(\nu,f).
$$
这里 $P_Y$ 表真实三次损失极化。次项在零和 $6(\sum_j v_j)P_Y(v,\nu,\nu)$ 之间。末项至多 $\zeta D^2S(\mu)[\nu,\nu]$。这些上盖均与 $r$ 无关，可以先积到 $r<1$ 再送端点，证明 (1) 的积分等式。由此还有
$$
 \begin{aligned}
  \epsilon\big[Q_X(\infty\mu)-Q_X(\infty\sigma)\big]
       +\Lambda(\infty\mu)-\Lambda(\infty\sigma)
       &\le A_\sigma(0)-A_\mu\\
       &\le C\big\{|\nu|^2+P_Y(\mu,\nu,\nu)\big\}
                       +\tfrac{\zeta}{2}D^2S(\mu)[\nu,\nu].       \tag{4}
 \end{aligned}
$$
$\Lambda$ 的两个饱和值均有穷，因 $A_\mu>-\infty$ 且其余各项有界。左边只舍去非负增量，所用 $Q_X(\infty\sigma)=\lim_{s\to\infty} Q_X(s\sigma)$ 也是沿测度读。特别即便 $\nu$ 的二点能量无穷，这个上盖也可用。

## 整层的所有最坏边缘

取任一可测有限分割 $\mathcal A$，记每枚 $C$ 的限制为 $\nu_C=\mu|_C$，直径上盖为 $r$。有
$$
       \boxed{\quad
        \sup_{\operatorname{mesh}\mathcal A\le r}
             \sum_{C\in\mathcal A}
             [A_{\mu-\nu_C}(0)-A_\mu]\longrightarrow0
                                        \quad(r\downarrow0) .
       \quad}                                                       \tag{5}
$$
事实上 (4) 右边相加，质量平方和至多 $|\mu|\sup_z\mu(B_r(z))\to0$。三次项中两枚测试标距至多 $r$，由 $\mu$ 无原子及三标核可积去掉。末项对每个固定层先用相应的有界多标核和同样的两标碰撞零测性，全部层的上盖为 $q(q+1)S(\mu)$。故可一致去尾。更一般地，在每个 $C$ 中任意另取 $E_C\subseteq C$，即使各自选择都使其删除增量最坏，右端也只会下降。这一步没有把删除后递增的胞内梯度逐胞相加。

[price]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md
