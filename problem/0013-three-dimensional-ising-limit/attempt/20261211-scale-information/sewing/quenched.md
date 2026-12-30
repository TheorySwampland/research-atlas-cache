# 全格距唯一性与随机符号背景下的两个线性方差

ising-04，Lacia。采用[中性实窗 (1)](molecule.md)、[稀疏实源 (1)–(5)](dilute.md)及各自所列同题候选输入。用于完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)时，另用[07 端慢漂移链](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。所有试验只是三维最近邻、单位耦合、精确临界、零场、无限体积自由态上的归一指数期望。辅助独立正负号不入原题模型。

## 一项全用原格定义的判据

$c_R$ 为同一固定正高斯体窗在格半径 $R$ 的磁密度标准差，沿用[时钟稿](clock.md)的单位。选定[稀疏实源稿](dilute.md)允许的一个充分小 $\epsilon>0$。取任意固定光滑紧支实窗 $g$，要求 $\int g=0$。置
$$
                 Vg(x)=-3g(x)-x\cdot\nabla g(x).
$$
对正整数 $k,R$，取
$$
   A=c_R/c_{kR},\qquad n=\max(1,\lfloor (A^2 k^\epsilon)^{1/3}\rfloor),
            \quad N=n^3,\quad t=A/N .
$$
将边长 $kR$ 的立方等分为 $n^3$ 份，$y_i$ 为各份中心向下取整到原格。给实窗 $v$ 定义
$$
       U_i(v)=\frac1{c_R R^3}\sum_{x\in\mathbb Z^3}
                   v((x-y_i)/R)\sigma_x,\qquad
       M_R=E e^{U_i(g)} .
$$
取 $N$ 枚独立公平正负号 $\xi_i$，写
$$
   D_\xi=M_R^{-N}\exp\left(\sum_i\xi_i U_i(g)\right),\qquad
            E_\xi^g F=\frac{E[D_\xi F]}{E D_\xi} .
$$
带上标的 $E_\xi^g$ 固定符号只平均原场。以下 $\mathbb E_{\rm sign}$ 只平均符号。定义三个数
$$
 \begin{aligned}
       P_{k,R}&=\mathbb E_{\rm sign}(E D_\xi)^2,\\
       A_{k,R}(v)&=\mathbb E_{\rm sign}
            \left[1\wedge\operatorname{Var}_{\xi}^g
                                     \left(t\sum_i U_i(v)\right)\right],
                   \qquad v=g,Vg .
 \end{aligned}
$$
给任一趋于无穷的整数列 $R_j$，以 $\mathfrak L$ 表 $\limsup_{k\to\infty}\limsup_{j\to\infty}$。则
$$
 \boxed{\quad
 \begin{aligned}
 &\text{Comparator C}\\
 &\quad\Longleftrightarrow\quad
   \forall\,g,\ (R_j),\quad
        \mathfrak L P<\infty,\quad \mathfrak L A(g)=0
                 \quad\Longrightarrow\quad \mathfrak L A(Vg)=0 .
 \end{aligned}\quad}                                                \tag{1}
$$
读数中的两个线性和均**不带** $\xi_i$，只有背景带符号。判据只用变号实窗，前件没有设定磁荷或二点极限。单独证明右边蕴涵仍未完成。

## 符号配分的二次检验

在[稀疏实源](dilute.md)的连续记号中，先去掉 $L_Z(g)=0$ 的要求。则有
$$
  \begin{cases}
    \|E_X R_\xi-1\|_{L^2(\xi)}\le C h^\delta, & L_Z(g)=0,\\
    \mathbb E_{\rm sign}(E_X R_\xi)^2
                    \ge c_g(N/a_h^2)^2, & L_Z(g)\ne0,\ h\ll1 .
  \end{cases}                                                       \tag{2}
$$
第一行直接用该稿 (1)。第二行只用一次符号展开中的二次项。令
$$
        C_i=\cosh X_i(g)/M_g,\qquad S_i=\sinh X_i(g)/M_g .
$$
$C_i$ 是期望一的偶读数，$S_i$ 是中心奇读数，按 $Z$ 单位的远磁荷为 $L_Z(g)$。$E_X R_\xi$ 在 $\xi_i\xi_j$ 上的系数是
$$
                   E_X\!\left[S_i S_j\!\prod_{l\ne i,j} C_l\right].
$$
在宏观距离 $|p_i-p_j|\ge1/4$ 的点对上，按平均绝对误差有
$$
   E_X\!\left[S_i S_j\!\prod_{l\ne i,j} C_l\right]
          =a_h^{-2}
                  \big(L_Z(g)^2 K_X(|p_i-p_j|)+O(h^{\delta'})\big).
                                                                    \tag{3}
$$

核对 (3)。给 $S_i,S_j$ 同时换入两枚 $L_Z(g) X_i(\varphi)$ 和 $L_Z(g) X_j(\varphi)$，其中 $\varphi$ 是固定光滑紧支概率窗。若展开中没有 $C_l-1$，两枚标用固定正宽的分离缓冲，有号投影使误差 $O(a_h^{-2}h^\eta)$，主项由二点的固定正距导数得到。若有其它 $m\ge1$ 枚 $C_l-1$，记所有出现位置的最近距离截于一为 $\rho_s$。照[稀疏实源 (3)](dilute.md)逐处取比例缓冲，有标位置付 $C a_h^{-1}\rho_s^{-b}$，另 $m$ 处每处付 $C h^\delta N^{-1}\rho_s^{-2b}$。这里偶读数单独在一层上作用，不涉及 $L_Z(g)^2$ 的双层首项。

对有标点也求和，先求所有 $m+2$ 枚点的不重复集合，指定其中两个为有标的代价至多 $(m+2)^2$。将全部指数放宽到 $2b$，再用[最近距离 (5)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md)，总误差除以 $N^2$ 至多
$$
       C a_h^{-2}\sum_{m\ge1}
          \frac{(m+2)^2(C h^\delta)^m}{((m+2)!)^{1-2b/3}}
                        \le C' a_h^{-2}h^\delta .
$$
因此按宏观距离点对取平均，系数的平均值至少 $c_g/a_h^2$，因为 $K_X$ 在该区一致离零。这样的点对数为 $N^2$ 量级。保留相应正交系数并用 Cauchy 即证 (2)。此步不需逐点对控制高阶余项。

## 两个线性方差的极限

当 $L_Z(g)=0$ 时，对任一固定实窗 $v$，由[稀疏实源 (1)](dilute.md)，
$$
   \operatorname{Var}_{\xi}^g
            \left(t_h\sum_i X_i(v)\right)
         =\ell(v)^2 E_X[X(\mathbf1_B)^2]+o_{\mathbb P_{\rm sign}}(1),
            \qquad \ell(v)=DL_Z(g)[v].                            \tag{4}
$$
右侧主项中的单位立方方差在两个正数之间一致。若 $\ell(v)=0$，还可在通常的 $N^{-1/2}$ 单位上得到方差 $\Sigma(v,v)+o_{\mathbb P_{\rm sign}}(1)$，及扣掉 $\xi_i m(v)$ 后的高斯极限。这里 $t_h\sqrt N\to0$，两个尺度严格不同。

若 $\int v=0$，同一线性和在**零背景**的方差至多 $C_v a_h^2/N=o(1)$。对角项直接可得。不同中心距 $r\ge 1/n$，两次差分上盖为
$$
          |E X_i(v) X_j(v)|\le C (h/r)^{2+2a}.
$$
全行可和，因 $2+2a>3$ 且 $nh\to0$。故若 (4) 有非零主项，符号背景的方差与零场方差之比至少是 $c_g h^{-\epsilon}$ 量级。只对非负窗成立的实场比较不能直接用于这两个变号线性和。

## 原格量词

固定一列 $R_j$，若其归一化场趋于一枚实际切线 $Z$，则每个固定 $k$ 上的 $kR_j$ 列也收敛到上述 $X^{[1/k]}$。此时 $c_{R_j}/c_{kR_j}\to a_{1/k}$。$k$ 固定时的中心数有界，若整数截断遇到跳点，取任一常值子列，所取 $n$ 在 $(a_h^2 h^{-\epsilon})^{1/3}$ 附近相差至多一。所用 (2)–(4) 及稀疏稿的所有估计均对这两种取法一致。每组有限实窗的指数矩传递由绝对窗 Wick 给出，截断比例、格站取整均不影响固定 $k$ 的极限。故在先 $j$ 后 $k$ 的次序中，(2) 给 $\mathfrak L P<\infty$ 等价于 $L_Z(g)=0$，此时 (4) 给 $\mathfrak L A(v)=0$ 等价于 $\ell(v)=0$。

若 C 成立，每一列均有同一归一化极限，且其维数 $\Delta$ 满足 $b=\Delta(L-d)$。故前件下 $\ell(Vg)=0$，满足右边。若 C 失败，用页首 07 端候选链得一枚无尺度律的实际切线 $Z$。它有整数格半径实现列，再取[实窗稿 (1)](molecule.md)给的 $u=L=d=0,\ b=1$ 的单一 $g$，则在该列上 $P$ 的迭代极限为一而 $A(g)$ 趋零，$A(Vg)$ 的迭代下极限严格正。这就证完 (1)。

同样的反向实例还有有限扰动表述。按[实源稿 (5)](dilute.md)在每处用 $\xi_i e^{\alpha \xi_i t_h}(g)_{\beta\xi_i t_h}$，新的配分相对原符号配分之比依符号概率为
$$
             E_X e^{\beta X(\mathbf1_B)}+o_{\mathbb P_{\rm sign}}(1)
$$
对任意固定 $\alpha,\beta$ 成立。纯振幅微调的主项是一，非零伸缩微调的主项一致严格大于一。此处不对原格测量作样本求导。
