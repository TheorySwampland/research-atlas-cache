# 沿体积位置的严格降密记录

Lacia，ising-09。接[有限祖先门](../entropy/gate.md)、[单层费用 (1)–(5)](fixed.md)。这里把密度格与高次费格改为**同一套嵌套平移格**，给出一笔可与新首槽的折扣相抵的费用。剩余的是每个严格降密记录内、层号超过记录层两倍的高次量。尚未排除该量。下文对独立于格选取的体窗也成立，用最后一节的条件。全文只用正测度，前三式无需磁模型。

## 一条记录与下一条记录

先固定格。$A_k(y)$ 为含 $y$ 的宽 $2^{-k}$ 的半开格胞，$D_A=\mu(A)/|A|$，其中 $|A|$ 指体积，$\mu$ 为有限正测度。固定 $K<\infty$。从第零层开始，沿包含 $y$ 的路径在密度**严格**小于此前所有密度时记下一胞，零层总是记录。若 $A$ 是一条记录，$y\in A$，记 $B(y)$ 为 $A$ 后的第一条记录。不存在时置 $D_{B(y)}=0$。$A$ 是否一条记录在 $A$ 内恒定。记 $S_A$ 是 $A$ 中此后再无记录的点。所有记录的 $S_A$ 构成一份分割，且在 $S_A$ 上有 $\min_{0\le k\le K}D_{A_k(y)}=D_A$，同值时取第一次。

令
$$
      p_A=\frac{\mu(S_A)}{\mu(A)},\qquad
      R_A(y)=1-\frac{D_{B(y)}}{D_A}
$$
用于 $D_A>0$ 的记录，其它项置零。沿每枚零层胞内的归一体积取 $Z$，则
$$
 \boxed{\quad
       p_A=\mathbb E[R_A(Z)\mid Z\in A],\qquad 0\le R_A\le1 .
 \quad}                                                               \tag{1}
$$
确实严格下降的第一次把 $A\setminus S_A$ 分成不交的后代胞。对每枚后代胞积 $D_B|B|$ 即得 $\mu(B)$。不存在下一记录的部分在 $D_B$ 的积分中付零。这一恒等式的条件概率用体积，分子中的末次记录质量用 $\mu$。

## 从一侧对数斜率到体积平方界

取 $0<\xi\le1,\ T\ge4,\ d_*=\xi e^{-T}$。令 $\chi$ 为非减光滑函数，在 $[0,d_*]$ 为零，在 $[\xi,\infty)$ 为一，并满足 $v\chi'(v)\le1/(T-2)$。可把对数坐标上长 $T-2$ 的线性斜坡放在过渡段的正中，再以支于 $[-1,1]$ 的非负光滑概率核卷积。记
$$
    G(\mu;y)=\chi\left(\min_{0\le k\le K}D_{A_k(y)}\right),
       \qquad \mathcal I=[d_*/2,\xi].
$$
令 $\mathscr A$ 为密度在 $\mathcal I$ 内的记录。存在非负函数 $e$ 使
$$
 \boxed{\quad
       \frac1{T-2}\sum_{\substack{A\in\mathscr A\\Z\in A}}p_A
                \le 1-G(\mu;Z)+e(Z),
               \qquad \mathbb E e(Z)^2\le C/T .
 \quad}                                                               \tag{2}
$$
常数与 $K,\mu,\xi$ 均无关，按每个零层胞分别成立。

证明先将左边的 $p_A$ 换为 $R_A$。在任一路径上，除最后一项外，$R_A\le\log D_A-\log D_{B(Z)}$，末项至多一。相邻严格下降记录从 $\mathcal I$ 离开后不能返回。写 $D_{\min}$ 为这条路径上的最低密度。若 $D_{\min}\ge\xi$，该和至多一。否则
$$
       \sum_{\substack{A\in\mathscr A\\ Z\in A}}R_A(Z)
                   \le 1+\log\frac{\xi}{\max(d_*/2,D_{\min})}
                   \le (T-2)(1-G(\mu;Z))+C .
$$
最后一步在 $D_{\min}\ge d_*$ 时用 $\chi(D_{\min})\le\log(D_{\min}/d_*)/(T-2)$，其余位置用 $G=0$。

各 $A$ 所给的 $\mathbf1_A(R_A-p_A)$ 在体积下两两正交。两个记录不交时显然，嵌套时较粗的函数在较细记录上常值，较细的函数积分为零。故
$$
   \mathbb E\left(\sum_{A\in\mathscr A}
                   \mathbf1_A(Z)(R_A(Z)-p_A)\right)^2
      \le \mathbb E\sum_{\substack{A\in\mathscr A\\ Z\in A}}R_A(Z)
      \le T+C .
$$
将差的绝对值与固定常数之和除以 $T-2$ 即可取作 $e$。

## 原首槽费用与体位置首槽的和

固定 $s\ge0$ 和系数 $1\le c_i\le2$，省略[单层费用 (1)](fixed.md)中第 $m$ 笔的 $b_m$。采用同一平移格定义
$$
    J(v;y)=\sum_{i\ge s}c_i g_i^q v(A_i(y))^q,
       \qquad J_{>r}(v;y)=\sum_{i\ge s,\ i>r}c_i g_i^q v(A_i(y))^q .
$$
$g_i\le C 2^{\beta i}$，$0<\beta<3/4$，$q>4$。假定 $\|J(\mu)\|_\infty\le C$。对 $\mathscr A$ 中每一记录写 $k(A)$ 为其层号，定义
$$
     F(z)=\frac1{T-2}\sum_{\substack{A\in\mathscr A\\ z\in A}}
          \frac{1}{\mu(A)}
                 \int_{S_A} J_{>2k(A)}(\mu;y)\,d\mu(y) .
$$
对任意正增量 $w$，若 $2^{3K}|w|\le d_*/2$，则
$$
 \boxed{\quad
 \begin{aligned}
  &\int\big(G(\mu+w;y)-G(\mu;y)\big)J(\mu;y)\,d\mu(y)
                      +\int G(\mu;z)J(\mu;z)\,dw(z)\\
  &\qquad\le\int \big(J(\mu;z)+C e(z)+C/T+F(z)\big)\,dw(z).
 \end{aligned}
 \quad}                                                               \tag{3}
$$
这里 $|w|$ 指总质量。作任意非负方向的右上导数时，按小正倍数使用即可。此式可先固定一个 $K$，再把一次脉冲的宽度选得充分小。没有向旧首槽的导数要求逐点极小。

证明在 $S_A$ 上用原来的极小胞作试验，故门的增加至多
$$
        \chi(D_A+w(A)/|A|)-\chi(D_A)
               \le \frac{\mathbf1_{\mathcal I}(D_A)}{T-2}
                            \frac{w(A)}{\mu(A)} .
$$
零密度时左边为零，右边以零解释。在 $A$ 上，$i<k(A)$ 的 $J$ 各项恒定，故在积分后可对每个 $z\in A$ 用 $p_A J(\mu;z)$ 作相应上盖。$k=k(A)\le i\le2k$ 时 $g_i\mu(A_i(y))\le C 2^{-(3-2\beta)k}$，该段 $J$ 至多 $C(1+k)2^{-q(3-2\beta)k}$。逐层求和，除以 $T-2$ 后至多 $C/T$。较深层得到 $F$。粗层用 (2)，加上新首槽中的 $G(\mu)J(\mu)$，给出 (3)。

## 对体窗的含义及边界

任取密度上盖为 $C_0 2^{3J_0}$ 的体积概率窗，支在共同有界域。按 Cauchy，不论平移，$e$ 的窗平均至多 $C 2^{3J_0/2}/\sqrt T$。对再卷积的窗相同。故若 $J_0\le2N$、$b_m$ 已定，再令 $T$ 充分大，该项乘 $b_m$ 可以取到任意小，$K$ 仍可在 $T$ 后取。若要用[选权稿](../entropy/gate.md)的低密度结论，仍须按这里的共同平移核对相应项。本文未依赖密度格与高次量格的独立性。

对 $G(\mu+w)$ 代替 (3) 第二项的 $G(\mu)$，在固定 $K$ 后有额外费用 $C2^{3K}|w|^2/d_*$。对第一项的 $J(\mu)$ 若要改用 $J(\mu+w)$，变化也至多 $C2^{3K}|w|^2/d_*$，只需沿线段有共同的 $\|J(\mu+tw)\|_\infty$ 上盖。确实门变化有统一上盖 $C 2^{3K}|w|/d_*$，而 $\int(J(\mu+w)-J(\mu))d\mu\le C |w|$ 由同胞正多项式直接积分。故单独这些变化都可在随后把脉冲取得充分细时忽略。

(3) 保留了与未折扣原首槽相同的一阶系数，尚须另付 $F$。只知 $\|J\|_\infty\le C$ 时，(2) 对 $F$ 只给常数级上盖和体积平方余量。$J_{>2k}$ 中的标记可能在极小的后代内重新集中。这一部分没有按 $C/T$ 计入，也未得到五次必要不等式的无条件版本。
