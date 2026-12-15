# 固定倾斜相对熵，只读一个立方体向外的协方差

在[题定模型](../../../problem.md)上把原始零场律按等权自旋和作正倾斜。倾斜后的律相对于原律取一个固定的相对熵。两点读数只用施场后的截断协方差。相比[反馈转移稿](pressure-transfer.md)，这里不必加秩一补项，也不要求两色体积相等。[熵的插层序](pressure-entropy-order.md)另给出这种定标随空间分散的严格比较及适用熵值的尖锐界。

## 一个固定大小的标记块

取一次 $0<c<\log 2$，例如 $c=1/4$。对中心对称的零场磁化 $V$ 记
$$
 W_V(t)=\log E_0 e^{tV},\qquad
 I_V(t)=t W_V'(t)-W_V(t),\qquad
 I_V(t_c)=c,\qquad L_c(V)=1/t_c .                               \tag{1}
$$
$E_t$ 是按 $e^{tV}$ 倾斜后的期望，所以 $I_V(t)$ 就是相对熵。

记 $Q=[0,1)^3$。取任意整数 $j\ge1$，从 $\mathbb Z^3$ 里选恰好 $8^j$ 个位置，含原点，令 $U$ 为在这些位置放置 $Q$ 的并。对正整数 $R$ 写
$$
 V_A=\sum_{z/R\in A}\sigma_z,\qquad
 T_R(U)=\frac{\operatorname{Cov}_{t_c}(V_Q,V_{U\setminus Q})}
                    {\operatorname{Var}_{t_c}(V_U)},\qquad
                       V=V_U.                                      \tag{2}
$$
$0\le T_R\le1/4$，分别由 FKG 和 $\operatorname{Var}_{t_c}(2V_Q-V_U)\ge0$。分子分母共用同一张倾斜表，格点权重全为一，标记块始终取原点的一枚单位立方体。允许只测任意无界的一组 $j$，每个 $j$ 只用上述体积。

**判据。**
$$
  \boxed{\quad
      \mathrm C \quad\Longleftrightarrow\quad
      \text{每个固定 }U\text{ 的 }T_R(U)\text{ 在正整数 }R\to\infty
                           \text{ 时收敛} .\quad}                    \tag{3}
$$
证明只用[等权稿的格胞、两端记录 (2)–(4)](order.md)和[绝对磁化稿](absolute.md)的紧性及稀疏独立副本。充分性还有只看下极限的总量形式 (10)。不预设每枚切线都无接触或都没有空间常数分量。

## 对称倾斜的两个界

令 $\lambda_c>0$ 满足 $\lambda_c\tanh\lambda_c-\log\cosh\lambda_c=c$。左侧从零严格增加到 $\log 2$。对任意非退化中心对称 $V$，各实指数矩有限，设 $v=E_0 V^2$。有
$$
  I_V'(t)=t\operatorname{Var}_t(V)>0\quad(t>0),\qquad
                 t_c\sqrt v\le\lambda_c,\qquad
                 t_c W_V'(t_c)\le p_c:=\lambda_c\tanh\lambda_c .    \tag{4}
$$
确实令 $Z=E_0\cosh(tV)=\cosh b$，$b\ge0$。函数 $z\mapsto\operatorname{arcosh}(z)\sqrt{z^2-1}$ 在 $z\ge1$ 凸，因为在 $z=\cosh y$ 处的导数 $1+y\coth y$ 随 $y$ 递增。Jensen 给 $tW'_V(t)\ge b\tanh b$。又 $\cosh(t\sqrt u)$ 对 $u\ge0$ 凸，故 $b\ge t\sqrt v$。于是 $I_V(t)\ge b\tanh b-\log\cosh b$，根存在且唯一，根处 $b\le\lambda_c$，$t_c W_V'(t_c)=c+\log\cosh b\le p_c$。

以下 $V$ 为非负窗，故 GHS 给 $I_V(t)\le t^2v/2$。于是
$$
             \sqrt{2c}\le t_c\sqrt v\le\lambda_c,\qquad
             \frac{\sqrt v}{\lambda_c}\le L_c(V)
                             \le\frac{\sqrt v}{\sqrt{2c}} .         \tag{5}
$$
对任何另一非负窗读数 $A$，在相同倾斜下有
$$
       \frac{E_0 A^2}{3\cosh^2\lambda_c}
             \le\operatorname{Var}_{t_c}(A)\le E_0 A^2 .             \tag{6}
$$
上盖为 GHS。由共同翻号对称性，对任意实 $a$ 和 $t=t_c$，
$$
       E_0[(A-a)^2 e^{tV}]
          =E_0[(A^2+a^2)\cosh(tV)-2a A\sinh(tV)]
          \ge E_0\frac{A^2}{\cosh(tV)}
          \ge \frac{(E_0|A|)^2}{Z} .
$$
除以 $Z$，用 $Z\le\cosh\lambda_c$ 及 Wick 给出的 $(E_0|A|)^2\ge E_0 A^2/3$，再对 $a$ 取下确界即得。特别 (5)–(6) 的常数与站表和支撑形状无关。

## 单位的导数恰为截断二点的边缘

$L_c$ 正一次齐次。对 $V$ 沿 $A$ 变化，固定 $t$ 时 $D I_V(t)[A]=t^2\operatorname{Cov}_t(A,V)$，由隐式函数公式得
$$
        D\log L_c(V)[A]=
          \frac{\operatorname{Cov}_{t_c}(A,V)}
               {\operatorname{Var}_{t_c}(V)} .                      \tag{7}
$$
这是未除方差的原始磁化给出的逆剂量。所读的协方差都在非零场下计算。对 $V$ 的有限正分拆 $V=\sum_i V_i$，矩阵
$$
       \nu(i,k)=\frac{\operatorname{Cov}_{t_c}(V_i,V_k)}
                           {\operatorname{Var}_{t_c}(V)},\qquad
       \pi(i)=\sum_k\nu(i,k)
$$
非负、对称且总质量一，$\pi(i)$ 等于 (7) 在 $A=V_i$ 的值。对任何一部分 $B$ 记
$$
           T(B)=\nu(B,B^c)=\pi(B)-\nu(B,B).                        \tag{8}
$$
若把所有读数同时乘一个正数，$t_c$ 反向除以这个数，$\nu,\pi,T$ 不变。

将原格场沿任意实现列按固定探针的标准差转到一枚切线。由[格胞延拓 (2)](order.md#格胞窗与一枚参照场)，等权盒并的一切固定联合实指数矩及其导数传到切线。非空内部保证非退化，(4)–(5) 给根的紧性，严格单调给根的收敛，(6) 使分母不为零。故 (7)–(8) 的每一项沿该列均有切线上的对应极限。沿实半径列改到最近的任意固定整倍数列不改变切线。因此 C 给出 (3) 的必要性。

## 只从小块向外的质量恢复全边缘

现在把掩模缩回总体积一。任取体积一的二进网格立方体并 $E$，用边长 $2^{-j}$ 的立方体组成其细分 $\mathcal P_j(E)$，其中 $j$ 足够大。对 $B\in\mathcal P_j(E)$，令 $T_R(E;B)$ 为在总窗 $V_E$ 上施场时 (8) 的值，$2^j\mid R$。若 $B=2^{-j}(z+Q)$，格上平移及改记半径给精确等式
$$
          T_R(E;B)=T_{R/2^j}(2^j E-z).                             \tag{9}
$$
右侧正是 (2)。注意 $E$ 既定后，允许的细分层取无界子列即可。

定义 $l_B=\liminf_{2^j\mid R,\ R\to\infty}T_R(E;B)$，每次先固定 $j,B$。以下一侧条件已经等价于 C，
$$
 \boxed{\qquad
     \forall E,\qquad
     \limsup_{j\to\infty}\sum_{B\in\mathcal P_j(E)} l_B=1 .
      \qquad}                                                       \tag{10}
$$
这里 $j$ 可只沿允许的层取。先证 (3) 右侧蕴含 (10)。取[两端记录切线 $X$](order.md#格胞窗与一枚参照场)，它满足 $E_0 X(1_B)^2\le C 2^{-(3+\xi)j}$，其中 $\xi>0$。由 (9) 和各块收敛，$l_B=T_X(E;B)$。因此 (6)、(8) 给
$$
        1-\sum_{B\in\mathcal P_j(E)} l_B
             =\sum_B \nu_X(B,B)
             \le C_E\,2^{-\xi j}.
$$
实际上只假定所有 $l_B\ge T_X(E;B)$ 也够用。

反过来，任意两枚切线 $Y,Z$ 都满足 $\pi_Y(B)\ge T_Y(E;B)\ge l_B$，$Z$ 同理。故在每层上同时有
$$
 \begin{aligned}
      \tfrac12\sum_B|\pi_Y(B)-\pi_Z(B)|&\le1-\sum_B l_B,\\
      \frac{\sum_B E_0 Y(1_B)^2}{3\cosh^2\lambda_c\,E_0 Y(1_E)^2}
                       &\le\sum_B\nu_Y(B,B)\le1-\sum_B l_B .         \tag{11}
 \end{aligned}
$$
第二行用 (6)。第一行控制任意更粗的二进分拆，因为边缘对并可加。借 (10) 先固定粗层再取任意晚的细层，得到 $\pi_Y(A)=\pi_Z(A)$ 对 $E$ 内每个二进立方体并 $A$ 都成立。第二行又说明每一枚 $Y$ 的协方差位移测度在零点的原子 $\tau_Y$ 为零，因为 $E_0Y(1_B)^2\ge \tau_Y |B|$。这两步不要求不同候选的最优剂量相等。

## 从等权到任意正窗

令 $f,g$ 为紧支 Riemann 可积、介于零和一且积分一的两个密度，$u_s=(1-s)f+s g$，$0<s<1$。将两色密度取为 $u_s/2\pm\epsilon(g-f)$，$0<\epsilon<\min(s,1-s)/2$。按[微格着色 (4)](pressure-color.md)取同一列确定的等量掩模，同时逼近两枚候选场。上节已给所有候选 $\tau=0$，所以各色读数的极限就是相应密度的读数，没有独立高斯补项。用 (7) 传递正号颜色的边缘，得到
$$
        \tfrac12+\epsilon\,\frac d{ds}\log L_c(Y(u_s))
       =\tfrac12+\epsilon\,\frac d{ds}\log L_c(Z(u_s)).
$$
积分并用端点连续性，得 $L_c(Y(f))/L_c(Z(f))$ 与 $f$ 无关。

令 $Z$ 为两端记录场。对大盒概率密度 $r_M=M^{-3}1_{[0,M)^3}$，$Z(r_M)$ 的方差趋零，故 (5) 及上式给 $Y(r_M)$ 的方差亦趋零。于是可给任意非负紧支光滑窗先乘一小常数，再用远处平移的大盒密度补足积分一。补丁在均方趋零，指数矩由 Wick 一致控制，根依 (4)–(5) 连续。送去补丁，由齐性知存在 $a>0$，对全部这些窗有
$$
                     L_c(Y(f))=L_c(a Z(f)).                        \tag{12}
$$

最后说明一个固定 $c$ 何以足够。对任意 $k\ge1$，将 $f$ 的 $k$ 份远移副本相加，用[稀疏副本论证](absolute.md#从一个绝对矩泛函恢复场律)同时在两枚场上取极限。大盒平均方差趋零使各副本间的协方差可同时趋零，零场乘积比较给独立性。独立同律和的 $I(t)$ 为单份的 $k$ 倍，故 (12) 也给 $L_{c/k}(Y(f))=L_{c/k}(a Z(f))$。两个 $I(t)$ 在一列正点取相同的值 $c/k$，这些点由 (5) 趋零。两函数在零附近解析，故相同。由 $tW'-W=I$，$W(0)=W'(0)=0$，得两个 $W$ 在零附近也相同。对任意多个非负窗取正线性组合，再用联合指数矩的解析性，得到全场同律。因 $Y,Z$ 原在同一标准差单位，$a=1$。证明 (3)、(10)。

(10) 是对不同原格半径的一侧要求，(11) 把它与切线间总变差和接触项直接相连。尚未证明这份下极限总量实际趋于一。
