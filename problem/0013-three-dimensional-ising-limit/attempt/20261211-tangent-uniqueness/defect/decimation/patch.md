# 局部热浴与多块的方向判据

沿用[热浴输运 (1)–(9)](flow.md)和[缓冲区 (1)–(8)](buffer.md)。$\mu$ 为两层的有限自旋边际，$k\ge1$，$N$ 个位置，$B$ 足够小，$d(x,y)=C(A(x,y))$，$M=C(S)$。每个非空块 $P\subset S$ 同时取两层的这些位置，$m=|P|$。下面先证明在块内输运时，对外部符号的依赖也保持同一容量振幅上盖。

## 只更新一块

令 $h>0$，在块内各坐标递增，外部依赖任意，$\operatorname{Lip}_d\log h\le m^{-1/2}$。令 $Z=E[h\mid x_{S\setminus P}]$。有固定常数 $C$，及只使块内符号上升的 Markov 核 $T$，满足
$$
 \boxed{\quad
      \mu T=(h/Z)\mu,\qquad
      \operatorname{Lip}_d(Tf)\le C\operatorname{Lip}_d f,\qquad
      \operatorname{Lip}_d\log Z\le C/\sqrt m .
 \quad}                                                             \tag{1}
$$
递减时有向下版。$d$ 仍按**整张表**计算。

用 $L_P$ 表只更新 $P$ 的热浴，$h_s=e^{sL_P}h$。每份外部给定时，[单向输运 (3)](flow.md#正密度的相对衰减)适用，把 $N$ 换成 $m$，不需要先归一。现在任取两份整表 $x,y$，置 $A=A(x,y)$，$D$ 为[扩集 (1)–(2)](shield.md)给出的集合。若 $C(A)\le\sqrt m$，在[单向输运的双配置证明](flow.md#双配置的外部振幅)中，只对 $P\cap D$ 启用两套坐标，只对 $P\setminus D$ 启用共同坐标。$P^c$ 的两个固定图样在 $D$ 之外相同，在 $D$ 内可不同。因而
$$
          U_s=h_s(x)-h_s(y),\qquad
          (\partial_s-K)U_s=
             \sum_{j\in P\setminus D}
                      (p_j(x)-p_j(y))\,\Delta_j h_s(y)
$$
仍严格成立。这里 $K$ 的共同坐标按第一份条件率更新，求和中的 $j$ 遍及所列位置的两层。给定的外部符号不参加热浴。$K$ 仍满足[梯度平方估计 (2)](flow.md)，而右侧差的系数绝对值和仍由 $C B C(A)$ 上盖。因此同样的两次 Duhamel 展开给
$$
      |U_s|\le C\frac{C(A)}{\sqrt m}h_s(x),\qquad
      \sum_{j\in P\setminus D}|b_{s,j}(x)-b_{s,j}(y)|
                            \le a(s)C(A) ,                         \tag{2}
$$
$a(s)$ 可积，积分一致有界，$b_{s,j}$ 为向上跳率。$C(A)>\sqrt m$ 时跳率之和直接由 $m$ 个位置的上盖支付。单坐标改动仍可用 $D=A$，另付该坐标的跳率。故[倒放净流](flow.md#倒放净流)可完全照用，得到 (1) 的推送和 Lipschitz 界。

对 $C(A)\le\sqrt m$，在 (2) 首式送 $s\to\infty$ 并交换两表，证得 $\log Z$ 的界。对大的 $C(A)$，仍取上述双配置。设 $\ell=C(A)/\sqrt m>1$，$R(s)=\sup h_s(y)/h_s(x)$，上确界遍及在 $D$ 外相同的扩充表，在 $P^c$ 保持固定边值。因 $C(D)\le C C(A)$，$R(0)\le e^{C\ell}$。在 $h_s(y)$ 的 Duhamel 式中用 $P_u^K h_s(x)=h_{s+u}(x)$，得到
$$
            R(s)\le e^{C\ell}
                    +C B\ell\int_0^s e^{-cv}R(v)\,dv .
$$
故 $R(s)\le e^{C'\ell}$，交换两表再送时趋无穷，仍得 (1)。

## 每块两种方向

给一张有限块表 $\mathcal P=(P_1,\ldots,P_l)$，允许重叠。取函数 $D_{j,+}\ge0$ 只读 $P_j$，递增，$\operatorname{Lip}_d D_{j,+}\le1$；$D_{j,-}$ 同样但递减。记 $m_j=|P_j|$。假设
$$
     \max_{\pm}\ \left\| E_\mu\!\left[
          e^{D_{j,\pm}/\sqrt{m_j}}\mid x_{S\setminus P_j}
                                  \right]\right\|_\infty\le C_0 .   \tag{3}
$$
取 $L_j\ge\sqrt{m_j}$，$H_\pm=\bigcap_j\{D_{j,\pm}\le L_j\}$。

设翻号奇函数 $J$ 满足 $\operatorname{Lip}_d J\le C_1$，且对每一对所述端点，
$$
        x\in H_+,\quad y\in H_-,\quad x\le y
             \quad\Longrightarrow\quad
                            J(y)-J(x)\ge c_1 d(x,y).              \tag{4}
$$
若 $H_+\cap H_-\ne\varnothing$ 且
$$
 \boxed{\quad
  \sum_{j=1}^l e^{-L_j/(2\sqrt{m_j})}
       \left[1+\frac M{\sqrt{m_j}}
                      + M\sum_{i\le j}L_i^{-1}\right]\le\epsilon ,
       \quad}                                                       \tag{5}
$$
$\epsilon>0$ 只依 $C_0,C_1,c_1$ 及模型，充分小，则对任一递增 $F$ 有
$$
      E_\mu[J F]\ \ge\
          c_2\sup_{\operatorname{Lip}_d Q\le1}
                            |\operatorname{Cov}_\mu(Q,F)| .         \tag{6}
$$

确实，可在 $Q$ 上减去常数使 $\|Q\|_\infty\le M$。先取 $J_0=J\pm\rho Q$，并在 $\operatorname{Lip}_d v\le\rho,\ \|v\|_\infty\le M$ 内取 $f=J_0+v$。$2\rho<c_1$，则 (4) 对 $f$ 保留递增方向。对任意 $x\in H_+,y\in H_-$，$x\vee y\in H_-$，所以 $f(x)-f(y)\le C_3 d^+(x,y)$，其中 $d^+$ 同[缓冲区稿](buffer.md)。取其[延拓 (7)](buffer.md)中 $\mathcal E=\varnothing$，得递增 $I_f$ 及正负残项 $r_\pm$，有
$$
     f=I_f+r_+-r_-,\qquad r_\pm=0\ {\rm 于}\ H_\pm,\qquad
          \operatorname{Lip}_d r_\pm\le C,\quad \|r_\pm\|_\infty\le C M.
$$

固定方向，略去 $\pm$ 下标。令
$$
      \chi_j=\min(1,(2D_j/L_j-1)_+),\quad
      a_j=\chi_j\prod_{i<j}(1-\chi_i),\qquad
                h_j=e^{D_j/\sqrt{m_j}} .
$$
在 $r$ 的支撑上 $\sum a_j=1$，并且 $\operatorname{Lip}_d a_j\le 2\sum_{i\le j} L_i^{-1}$。用 (1) 的相应核与条件分母，令
$$
                    U_\pm r=\sum_j T_j(r a_j Z_j/h_j).
$$
每项只在 $D_j\ge L_j/2$ 非零。用 (1)、(3) 及乘积差分，得
$$
 \begin{aligned}
 \|U_\pm r\|_\infty
       &\le C_0\|r\|_\infty\sum_j e^{-L_j/(2\sqrt{m_j})},\\
 \operatorname{Lip}_d(U_\pm r)
       &\le C\sum_j e^{-L_j/(2\sqrt{m_j})}
              \left[\operatorname{Lip}_d r+
                    \|r\|_\infty(m_j^{-1/2}+\sum_{i\le j}L_i^{-1})\right].
 \end{aligned}
$$
故 $v\mapsto U_+r_+(J_0+v)-U_-r_-(J_0+v)$ 在所列闭集内取值，并且由上确界界及残项关于 $f$ 的二 Lipschitz 性，这是上确界范数的严格压缩。取不动点。每个 $T_j$ 单向移动，未乘读数时 $E U_\pm r_\pm=E r_\pm$，所以
$$
      \operatorname{Cov}_\mu(r_+-r_-,F)
                      \ge\operatorname{Cov}_\mu(v,F).
$$
$I_f$ 与 $F$ 正关联，约去 $v$，两种 $J_0$ 给 (6)。

## 块内典型表的单向距离

后文采用一种固定的 (3)。给每个 $P_j$ 的两层块内边际取质量至少 $1/2$ 的集合 $\mathcal G_j$。设半径 $r_j$ 的盒包住这块，其余观察点离盒心至少为 $K r_j$，$K$ 充分大固定；若整张表只有这一块则无需间隔。置
$$
              D_{j,\pm}(x)=\min_{g\in\mathcal G_j}
                                       d^\pm(x|_{P_j},g).
$$
分别只按块内改动位置取容量。则 (3) 成立，常数可统一。确实块内的无条件指数均值由[缓冲区 (3)–(4)](buffer.md)中的有限表鞅界支付。两层块内边际在指定任意外部观测符号后，对原边际的密度比上盖由[接线相对混合](../../fk/mixing.md)给出。这里条件在原有两套自旋上，未给出任何和标签。
