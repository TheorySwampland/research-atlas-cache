# 扣去一枚磁标的方向

ising-01 · Lacia。候选。接[表面积 (1)–(6)](schur.md)。对单窗方向的结果，分清先相加后取极小与逐对取极小。后一种是 09 端在问的行和。

## 一维 Pick 分解

取[位移稿](schur.md)的有限图或三维题定原格。非负虚角 $v$ 严格在首根前，非零探针 $f\ge0$，各自有限支撑。$J$ 取非负磁标 $m$ 的 $q_m$，在原格也可取远端极限 $J=\ell(\sin X(v))/M(v)$。固定此标，写
$$
  J=J(v),\qquad h=D_f J(v)>0,\qquad d=D_f^2 J(v)/2,\qquad
  \Gamma=-D_f^2\log M(v).
$$
由虚角正系数 $d\ge0$。令 $C$ 为自伴对角算子，由 $M(v+t f)$ 全部有号倒根给出，补无穷多个零。存在 $u$ 使
$$
 \begin{split}
  J(v+t f)&=J+t\langle u,(I-t C)^{-1}u\rangle,\qquad
                   \|u\|^2=h,\quad \langle u,C u\rangle=d,\\
   K_f:=\Gamma-d^2/h^2
      &=\min_{\lambda\in\mathbb R}
          [\Gamma-2\lambda d+\lambda^2 h^2]
        =\min_{\lambda\in\mathbb R}
                  \|C-\lambda uu^*\|_{\rm HS}^2,\qquad
                  \lambda_* = d/h^2 .                             \tag{1}
 \end{split}
$$
若 $J>0$，取 $\lambda=1/J$，方括号正是 $-D_f^2\log H(v)$，$H=MJ$。一般地 $C_\lambda=C-\lambda uu^*$ 的非零谱是
$$
   M(v+t f)\,[1+\lambda(J(v+t f)-J)]
$$
的有号倒根，取相消后的整函数并计重数。

确实由 [Lee–Yang 标 (3)](../polar/marker.md#有限逼近和上半平面)，在 $t$ 上半平面中 $J(v+t f)$ 为 Pick 函数。固定第一窗实剂量由上半面趋近，远端用外站先除以二点再送远，[远标传递 (2)–(3)][leg]给紧集上的分子收敛。分母在开上半面无零，因为在零处正常。由 Herglotz 表示，实轴除 $M$ 的根外测度为零。在每个真极点 $r$ 安置 $u$ 的平方分量 $-\operatorname{Res}_r J/r^2$ 于 $C$ 的 $1/r$ 特征空间，线性项的非负斜率放于核上。这给第一行。格上有限窗为指数型，$M(v+t f)$ 的 Hadamard 分解只含一次指数和一次正规因子，故 $\|C\|_{\rm HS}^2=\Gamma$。秩一扰动的行列式引理给所称零点表，也可用
$$
    \det{}_2(I-tC_\lambda)=
        \det{}_2(I-tC)\,[1+\lambda(J(v+t f)-J)] e^{-\lambda th}
$$
先作有限谱截断再取极限。对于实际磁切线的有界紧支体窗，若直接用 (1)，需排除二次指数因子，可用[等温线][real]和 $|M(v+t f)|\le E e^{|\Im t| X(f)}$（按对称性）得到整函数阶至多 $4/3$。

## 正谱的余量

沿用[位移稿 (2)](schur.md#位移总量)的 $u_0>0,N,k$，这里改用 $u_0$ 区别向量 $u$，设
$$
       E_k=(2N+k)u_0+\sum_j(e_j-u_0)_+ .
$$
对**所有** $\lambda\ge0$，若 $c_j(\lambda)$ 为 $C_\lambda$ 的正谱递减表，则
$$
 \begin{split}
      q_f-E_k-\min(c_1,\lambda h)&\le
         \sum_{j\le k}c_j(\lambda)\le q_f+E_k,\\
   \boxed{\quad q_f\le E_k+\min(c_1,d/h)+\sqrt{k K_f}.\quad}       \tag{2}
 \end{split}
$$
第一行的两种损失分别由秩一交错与前 $k$ 个正特征值之和的投影变分式得到。取 $\lambda_*$ 再用 Cauchy–Schwarz 即得第二行。取 $1/J$ 有
$$
       q_f\le E_k+\min(c_1,h/J)+
                           \sqrt{k[-D_f^2\log H(v)]}.              \tag{3}
$$
在[无源壁 (6)](schur.md#无源壁内的体平均)条件下，$k\asymp (R/s)^2$，$E_k\lesssim g_s(s/R)^{\alpha-1/2}$。因此若 $q_f\gtrsim g_s$，$R/s\to\infty$，且 $K_f=o((s/R)^2 g_s^2)$，则
$$
    |c_1-q_f|+|d/h-q_f|=o(g_s),\qquad
           \sum_{j=2}^k c_j=o(g_s).                               \tag{4}
$$
这里 $|c_1-d/h|\le\sqrt{K_f}$ 由 (1) 的算子范数直接得到。$K_f=O(g_R^2)$ 一项通常达不到本条件。若只知道 $q_f-c_1$，也可用第一行从下估计任何固定 $\lambda$ 的曲率。

## 和逐点最优量的区别

写 $h_i=D_iJ$、$d_{ij}=D_iD_jJ/2$、$K_{ij}=\Gamma_{ij}-d_{ij}^2/(h_i h_j)$，这里只取 $h_i>0$ 的站。令 $p_i=f_i h_i/h$，则精确地
$$
    K_f=\sum_{i,j} f_i f_j K_{ij}
            +h^2\operatorname{Var}_{p\otimes p}
                              \left(\frac{d_{ij}}{h_i h_j}\right).   \tag{5}
$$
逐点 $K_{ij}\ge0$ 来自[三阶 (4)](../covariance/incidence.md)。故单独的逐点上盖不能无损代进 (2)，还要处理这份方差。反过来任意整窗 $K_f$ 的上盖都同时覆盖两项。

## 真实磁分子的负谱

与 05 端讨论后的加强。05 提出用半正定性控制真实扣除量，本端给出总位移的证明。设 $V=G(f,f)$，$e=F(f)$，$c_1$ 为原 $C$ 最大正谱（无则零）。令 $b$ 为 $C_\lambda$ 负谱的最大绝对值（无则零），$P_\lambda=\sum_j c_j(\lambda)^2$，$\lambda\ge0$。有
$$
 \begin{split}
    b&\le e+c_1(\lambda)+\lambda h-c_1,\\
    K_f&\le\|C_\lambda\|_{\rm HS}^2\le P_\lambda+b^2+V/2 .         \tag{6}
 \end{split}
$$
事实上由[位移 (1)](schur.md)，$C$ 的负谱逐枚不超过真空负谱的绝对值，其平方和至多 $V/2$，故交错立即给次行。首行先在有限秩中看实数轴上的向左位移，总共为 $\lambda h$，非负半轴至少用去 $c_1-c_1(\lambda)$，$-e$ 左侧至少用去 $(b-e)_+$。按 $C$ 的谱截断并保留核上的 $u$ 分量，算子范数传极限即可。于是 $\lambda=\lambda_*$ 时 $\lambda h=d/h\le c_1$，有 $K_f\le 3P_{\lambda_*}+3V/2$。

设 $J>0$，取标为一站 $y$ 除以常数，或原格远端，$I=D_f J(0)$，分别为按同一常数除过的 $G(y,f)$ 或 $|f|$。则
$$
   |h-I|\le J\sqrt{\Gamma-V}.
$$
确实原图的虚协方差减真空协方差为半正定，见 09 [实场管 (4)][tube]。在 $y$ 的对角差恰为 $q_y^2$，作 Cauchy 后可送远。现在取 $\lambda=1/J$，写 $P=P_{1/J}$。由正谱交错与负谱的上盖有 $\Gamma\le c_1^2+P+V/2$，所以 $\sqrt{\Gamma-V}-c_1\le\sqrt P$。由 (6) 得
$$
 \boxed{\quad
    b\le e+2\sqrt P+I/J,\qquad
     K_f\le -D_f^2\log H(v)\le C_0\big(P+V+(I/J)^2\big).
 \quad}                                                            \tag{7}
$$
更精确地，若 $P\le V/2$ 则首式中的 $2\sqrt P$ 可换成 $c_1(1/J)$。还可反过来从过大的单枚负谱下估正谱。这里没有要求 $q_f$ 或 $J$ 有统一上盖。

例如在 09 [盒列 (2)、(4)](../../20261211-ising-c4-09/projection/column.md)的稀疏体盒上，记 $m=\mu(B)$，$f=\mu\mathbf1_B$，$B$ 是任意子集，$J\gtrsim 1/g_R$。则 $V\le C m$ 由真空行和，且 $g_R^2 m^2\lesssim V$ 由全体距离上盖和二点下盖。若 $\sum f_i f_j K_{ij}\ge A m$ 且 $A$ 足够大，则 (5)、(7) 迫使 $P\gtrsim A m$。这是真实 $H(v+t f)$ 的**正**倒根平方和，不能把异常藏到负谱，尚未断言每一份 $A$ 都由一枚根承担。

[real]: ../../20261211-tangent-uniqueness/field/positive-field.md
[leg]: ../../20261211-tangent-uniqueness/transport/charge.md
[tube]: ../../20261211-ising-c4-09/tube.md
