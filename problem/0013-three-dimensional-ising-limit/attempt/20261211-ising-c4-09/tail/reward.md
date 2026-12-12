# 分层奖励与压缩后的荷比

本端 Lacia，ising-09。接[内场费用 (2)–(5)](charge.md)、[按原质量计费 (1)、(3)](../packet/transfer.md)和[外部读数 (1)](../exchange/response.md)，各自的上游保留候选条件。这里分开三件事。第一节是逐层求和的恒等式。第二节给出**假定**压缩后的其它代价已结清时的必要条件。末节是标量树检验，不含真实磁探针。

## 逐层结算

按[联合紧化](../polar/tail.md)的记号，$R_j$ 为 $Y$ 的分盒磁荷之和，$e_j=R_{j+1}-R_j\ge0$，$R_j\uparrow M=|g|$。$w_j$ 非减有界，$w_{-1}=0$，令 $v_i=w_i-w_{i-1}$，$W_j=w_\infty-w_j$。假设某一套替代读数 $R_i'$ 在 $i>J$ 时至少为 $R_J-\rho$。则
$$
 \boxed{\quad
       \sum_{i>J}v_i(R_i-R_i')
         \le W_J\rho+\sum_{l\ge J} W_l e_l
         \le W_J(\rho+M-R_J).
       \quad}                                                       \tag{1}
$$
事实上 $R_i-R_J=\sum_{J\le l<i} e_l$，逐项交换非负和得第一式。若全部 $R_i'=R_J$，且 $\rho=0$，第一式取等。替换实源后按质量上盖可先逐固定层取极限再求可和的奖励，(1) 可用于所得有效源。若替换采用另一个平移网格，要先核对 $R_i'\ge R_J-\rho$ 所用的是**奖励网格**。本页不把不同网格的磁荷仅靠常数比较就在 (1) 的差值中互换。

## 条件性的必要限制

在[磁荷稿](charge.md)的同一网格上记
$$
 \begin{aligned}
     T_j&=\sum_{P\in\mathcal P_j}x_P,\qquad
     R_j=\sum_{P\in\mathcal P_j}y_P,\qquad D_j=M-R_j,\\
     G_j&=\sum_{P\in\mathcal P_j}
         \left(M_P-\sqrt{1-ct^2}\,F(x_P,y_P)\right)_+,\qquad
     E_j=K_j\sum_{P\in\mathcal P_j}x_P^3 .
 \end{aligned}
$$
其中 $G_j$ 是可以节省的收费质量。在括号为正的胞，$y_P/x_P<z_*$，将收费量降到 $\sqrt{1-ct^2}F(x_P,y_P)$ 可在[磁荷稿 (3)](charge.md)的有效剂量公式中保持两侧的质量为 $x_P,y_P$，前提是该收费量不少于 $t x_P$，即 $y_P\ge t x_P$。后一条件在一般两张表上不能略去。仅从 $y_P\ge\zeta M_P$ 已知 $t x_P\le M_P$，仍可能有 $y_P<t x_P$。

先说明如何绕开这个限制。对固定 $j$，若 $T_j$ 有界，全部 $y_P<t x_P$ 的胞即使一个也不处理，其总质量至多 $t T_j/\zeta$。故当 $t\downarrow0$，每次先固定 $j$，可以仍用 $G_j$ 作极限中的节省量。不得先让 $j$ 随 $t$ 无控制地增大。

下述推导同时假定 $M$ 有固定正下盖和有限上盖、$Y$ 活跃以及[内场稿 (1)](charge.md)的弱胞模。取一列 $t\downarrow0$，先对全部固定层和每枚固定胞抽取各量的共同极限。这些极限仍用原记号，$F$ 在 $x=y=0$ 处连续，因为 $0\le F\le C y$。在取极限前假定
$$
       T_j+\sum_{l\le j} E_l\le C(1+j)^p,\qquad 0<p<1/3 .
                                                                    \tag{2}
$$
例如[独立荷切口 (4)](../exchange/cut.md)和相应加权费用给出 (2)。以下**额外假定**压缩的完整比较能在极限中给出
$$
        G_J\le C W_J D_J+B_J,\qquad
  B_J\le C\left((1+J)^{-2}
       +\sum_{|l-J|\le C\log(2+J)} E_l\right) .                     \tag{3}
$$
也允许右侧再加 $\omega_J D_J$，$\omega_J\to0$。这里尚未证明所有真实代价均给出 (3)。

那么在每个充分大的区间 $N\le J\le 2N$ 内都能选一层，使
$$
 \boxed{\quad
   D_J\ge c_0 (1+J)^{-2p},\qquad
   \sum_{P\in\mathcal P_J}|M_P-F(x_P,y_P)|=o(D_J),\qquad
   D_J=(1+o(1))\sum_{P\in\mathcal P_J}\big(F(x_P,y_P)-y_P\big) .
   \quad}                                                         \tag{4}
$$
事实上第一式在所有固定层极限上成立。对充分大 $\lambda\le1/t$，将[磁荷损失比较 (1)](../polar/deficit.md)以两表 $X,Y$、窗 $\lambda g\mathbf1_P$ 和剂量比例 $1/\lambda$ 使用，逐胞相加即得
$$
       D_J\ge c_1\lambda^{-2}(M-\lambda^{-1}T_J).
$$
由 (2) 及 $M$ 的正下盖，取 $\lambda=C_1(1+J)^p$ 后再送 $t\downarrow0$。这是[剂量反测 (2)](../../20261211-ising-kac-fold/charge/escape.md)中的同一个比较。由 (2) 对 (3) 的 $B_J$ 作区间平均，至多为 $C(N^{-2}+N^{p-1}\log(2+N))=o(N^{-2p})$。选平均值以下的层即可令 $G_J=o(D_J)$。

反向用[原质量稿 (1)](../packet/transfer.md)和[三次尾 (4)](../audit/compact.md)，在有限 $t$ 时已有
$$
        \sum_{P\in\mathcal P_J}
          \left(\sqrt{1-ct^2}F(x_P,y_P)-M_P\right)_+
                      \le C_\zeta\omega_J D_J,\qquad \omega_J\to0 .
$$
先固定 $J$ 再传递。因此绝对误差亦为 $o(D_J)$，求和即得 (4)。若保留[原质量稿末节](../packet/transfer.md#汇总与吸收)的凸余量，在同样的层还有
$$
          \limsup_{t\downarrow0}
            \mathbb E\sum_{a\text{ 为选中组顶},\,a\ge J}I_a
                                              =o(D_J).              \tag{5}
$$
这里的上极限只沿所取列，先逐固定 $J$。确实未取正部的总差左边可保留凸余量，负差绝对值不超过 $G_J/\sqrt{1-ct^2}$。

定倍容量比较给 $0\le z_P=y_P/x_P\le C$。在该紧区间上 $F(x_P,y_P)-y_P\asymp y_P z_P^2$，故 (4) 给 $D_J\asymp\sum_P y_P z_P^2$。即使 $D_J\to0$，也只先得到 $z_P\to0$ 在 $y_P$ 加权意义下成立。若要把上式的常数换成 $c/2$，尚需排除少量 $z_P$ 不小的胞在该二次矩中占固定比例。不能直接把各胞 Taylor 展开到同一个相对误差。

## 标量树对照

以下精确计算只用于检查前述不等式的强度。取 $0<c\le1$，$t>0$ 小，$s_j=s_0+\log(1+j)$，$s_0\ge1$。写
$$
        X_j=(t^2+s_j^{-2})^{-1/2},\qquad
        Y_j=(1+c s_j^{-2})^{-1/2},\qquad
          \theta_j=s_j^{-2}-s_{j+1}^{-2}>0 .
$$
同层有 $N_j$ 枚同质量胞，各胞的 $M,x,y$ 分别为 $1/N_j,X_j/N_j,Y_j/N_j$。$N_0=1$，$N_{j+1}/N_j$ 是同一层的整数分支数。取 $K_j=B^{2\Delta j}$，$1/2<\Delta<3/4$，$B$ 是充分大的整数。可使
$$
               K_j/N_j^2\asymp\theta_j\asymp
                        ((j+1)s_j^3)^{-1}.                         \tag{6}
$$
例如 $j\ge1$ 取不超过 $\sqrt{K_j/\theta_j}$ 的最大二次幂。相邻比值有依 $s_0,\Delta$ 的固定倍 $B^\Delta$ 上下盖。故可每枚父立方在 $B^3$ 等分中放入所需子立方，且与胞壁和其余子立方均留一枚子边长的间隔。这里层号按 $B$ 进，$s_0$ 固定。

使用[共同树的标量递推](../deform/tree.md)，父胞把各子荷之和 $a$ 换为
$$
           \frac{a}{\sqrt{1+\theta_j N_j^2 a^2}}
             \quad\hbox{或}\quad
           \frac{a}{\sqrt{1+c\theta_j N_j^2 a^2}} .
$$
两份递推分别精确给出 $X_j/N_j,Y_j/N_j$。在深度 $n$ 截断并令叶剂量 $1/(t N_n),1/N_n$，只需将各式中的 $s_j^{-2}$ 换成 $s_j^{-2}-s_n^{-2}$，固定 $t$ 后送 $n\to\infty$ 即回到所列数值。下面用无限树。其上有
$$
 \begin{aligned}
  \sqrt{1-ct^2}\,F(X_j,Y_j)&=1,\\
   q_j^2=K_j X_j^2/N_j^2&\le C/((1+j)s_j),\\
   E_j=K_j X_j^3/N_j^2&\le C/(1+j),\\
   D_j=1-Y_j&\asymp s_j^{-2},\qquad
      \sum_{l\ge j}K_l/N_l^2\asymp s_j^{-2}.
 \end{aligned}                                                     \tag{7}
$$
第一式取 $\zeta$ 充分小，截断前有 $c(Y_j/X_j)^2=1-(1-ct^2)Y_j^2$。$Y_j$ 在固定 $c,s_0$ 下有正下盖。同一组底的各胞荷比相同，所以若在组底平均比处取支撑线，底胞间的凸余量为零。此处须区分[磁荷稿 (4)](charge.md)中的 $I_C$ 和对**组底平均比**取支撑线的余量。前者用组顶的 $z_C$，故通常并非零。具体地，对相邻层划组，$t\downarrow0$ 后 $z_j=(s_j^2+c)^{-1/2}$，相邻差至多 $C/((1+j)s_j^2)$。由 $f''(z)\le C z$ 在实际比值范围上成立，
$$
             I_j\le C s_{j+1} z_j |z_{j+1}-z_j|^2
                     \le C/((1+j)^2 s_j^4) .
$$
其尾为 $o(D_J)$。对组宽至多 $C\sqrt{1+j}$ 的相邻分组，用组宽乘相同的相邻差上盖，另用每组只计一次，所得尾仍为 $o(D_J)$。对不同路径在同宽度进制上取前后固定层数误差，需另作几何分组，非本例所断言。

从一枚叶向上计算的梯度恰为 $(t X_j)^3$ 与 $Y_j^3$，因为每步是荷保留比例的三次幂，乘积望远镜。故对任意 $P>2$ 以及 $a>0$，
$$
        \sum_{j\ge0} q_j^P(t X_j)^3
            +\sum_{j\ge0}(1+j)^{-a}q_j^2(t X_j)^3\le C_{P,a}t^3 .
$$
两项分别用 $(1+j)^{-P/2}s_j^{3-P/2}$ 和 $(1+j)^{-1-a}s_j^2$ 求和。最粗一层 $q_0$ 有正常数下盖，超过任一固定小门槛的最细层号有界。$Y$ 侧三次能量尾却趋零。若另要求把 $X$ 的 $(1+j)^{-a}$ 加权尾与奖励损失 (1) 比较，取 $W_j=(1+j)^{-a/2}$ 乘固定小常数，在 $t\downarrow0$ 后有
$$
       \sum_{l\ge J}(1+l)^{-a}E_l=O(J^{-a}),\qquad
       \sum_{l\ge J} W_l e_l\asymp J^{-a/2}s_J^{-3} .
$$
因此前者仍为后者的小量。

本例只检验层量、逐步梯度和标量凸余量。它没有构造实际切线上的两份主场，也没有给出共同分离探针的变分极值。它表明即使 (3) 及其列出的几个后果成立，单靠这些层量仍可有缓慢的退化剖面。固定层数的正三次能量不等于任意细尾的正下盖。
