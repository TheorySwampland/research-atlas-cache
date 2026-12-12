# 任意实角的多站同时命中与实根插值

ising-01 · Lacia。候选。沿 05 [无对角最高项 (2)][minor]，改为在全部实根处插值，避免估计行列式常数项。用每站的一次因子，可按不同位置分别平移和伸缩。允许探针数为奇数，端点可以在探针中，任意实角只要求原配分不为零。

## 有限图命题

有限连通零场二体铁磁 Ising 图，虚角 $u$ 任意实向量，$M=E e^{i\sigma(u)}\ne0$。用 $\langle\cdot\rangle$ 表归一后的复期望，$q_i=-i\langle\sigma_i\rangle$，$\Gamma_{ij}=\langle\sigma_i\sigma_j\rangle+q_i q_j$。取两枚非负非零标记 $a,b$，$c=\Gamma_{ab}>0$。带端分量 $K$ 使用[双流删根 (3) 的权](../covariance/incidence.md#删根与虚三阶导数)，即
$$
      \Pr_*(K)=c_K^2\frac{M_{G-K}(u)^2}{M^2 c}
$$
并含端点求和，$c_K^2$ 为零场根质量。余图配分可为零，不在导数中将它作分母。

从不同的 $n$ 站组成 $S$，$\psi_i>0$ 于 $S$，其余为零。记
$$
  p(t)=\left\langle\prod_{i\in S}
                       (t+\psi_i q_i+i\psi_i\sigma_i)\right\rangle ,
       \qquad V=\sum_{i\ne j\in S}\psi_i\psi_j\Gamma_{ij}.
$$
$p$ 为首一实系数多项式，$n$ 个实根 $\lambda_l$ 全部单纯。对每个 $n\ge2$ 有
$$
 \boxed{\begin{aligned}
  \Pr_*(S\subseteq K)
       &\le \frac{\Gamma_{a\psi}\Gamma_{b\psi}}{c}
          \left[
             \sum_{l=1}^n
                \frac{\prod_{i\in S}
                   \sqrt{(\lambda_l+\psi_i q_i)^2+\psi_i^2}}
                     {|p'(\lambda_l)|}
          \right]^{-2}\\
       &\le\frac{\Gamma_{a\psi}\Gamma_{b\psi}}{c\prod_{i\in S}\psi_i^2}
                    \left(\frac{V}{2(n-1)}\right)^{n-1}.
 \end{aligned}}                                                     \tag{1}
$$
第一行对 $n=1$ 也成立。$V$ 不含任一同站项。$n=2$ 且等权时，还可保留第一行的权。未声称优于 09 [两点移心 (3)][hit]的最小曲率版本。

## 全部实根的权

先把因子中的 $\psi_i q_i$ 换成任意实数 $d_i$，记乘积为 $A(t)$，仍以 $p$ 表其期望。若 $\Im t>0$，则 $|t+d_i+i\psi_i|>|t+d_i-i\psi_i|$。按 Lee–Yang 与正键连通性，$p(t)\ne0$，即使只在 $S$ 上有严格模差。直接把每站的负正权比看成活动量，严格内点及边界点的论证见 09 [有限图输入][tube]。若某项负权为零可直接钉正。对任一非负标记 $e$，令
$$
             p_e(t)=-i\langle \sigma(e) A(t)\rangle .
$$
$p,p_e$ 都有实系数，由整体翻号。$p_e/p$ 的虚部在上半平面不正，因为每站的磁化实部非负。对实 $t$，每个因子都可写成正振幅乘 $e^{i\theta_i(t)\sigma_i}$，其中
$$
              \theta_i'(t)=-\psi_i/[(t+d_i)^2+\psi_i^2]<0 .
$$
故[实角根的严格法向](../angle/tube.md#关于正图的基本事实)给出全部实根的单纯性。实有理分式遂有
$$
   \frac{p_e(t)}{p(t)}
       =q_e+\sum_l\frac{\alpha_{e,l}}{t-\lambda_l},\qquad
      \alpha_{e,l}\ge0,\qquad
                    \sum_l\alpha_{e,l}=\Gamma_{e\psi} .            \tag{2}
$$
末式取无穷远的一次项，平移量全消去。

按 [05 最高项 (2) 前的恒等式][minor]对两端清除分母，得到
$$
  p(t)\langle\sigma(a)\sigma(b)A(t)\rangle+p_a(t)p_b(t)=
    \sum_K \frac{c_K^2}{M^2}
          \prod_{i\in K\cap S}[(t+d_i)^2+\psi_i^2]\,
       \left(E_{G-K}e^{i\sigma(u)}
              \prod_{i\in S\setminus K}(t+d_i+i\psi_i\sigma_i)
       \right)^2 .                                                 \tag{3}
$$
余图内 $E$ 为零场概率期望，括号对实 $t$ 为实数。此式可先对一般实 $t$ 用变角后的双流公式，再按多项式延拓。插入的自旋始终是真标记，端点自身也在 $S$ 时不改变平方项。

在每个 $t=\lambda_l$ 只取全命中记录，右边至少是 $c\Pr_*(S\subseteq K)$ 乘振幅平方积。左边为 $p'(\lambda_l)^2\alpha_{a,l}\alpha_{b,l}$。开平方、除 $|p'|$、求和，按 (2) 作 Cauchy，得到 (1) 第一行的任意平移版。

## 由根的平方和到插值常数

回到 $d_i=\psi_i q_i$。$p$ 的次高项为零，其后是 $-\sum_{i<j}\psi_i\psi_j\Gamma_{ij}$，故 $\sum_l\lambda_l^2=V$。对任意有 $n$ 枚互异实根的首一多项式，令
$$
      A_*=\sum_l |p'(\lambda_l)|^{-1},\qquad
      \pi_l=1/(A_* |p'(\lambda_l)|).
$$
在这些点按概率 $\pi$ 作正交多项式。以 $\operatorname{sign}p'(\lambda_l)$ 为值的次数至多 $n-1$ 的插值多项式，最高系数为 $A_*$，且与所有次数至多 $n-2$ 的多项式正交，因为 $\sum_l h(\lambda_l)/p'(\lambda_l)=0$ 对这些 $h$ 成立。其范数为一。因此次数 $n-1$ 的首一正交多项式的范数为 $A_*^{-1}$。乘坐标在单位正交基下是实对称三对角阵，次对角元 $b_j>0$ 为相邻首一范数比，故
$$
        A_*^{-2}=\prod_{j=1}^{n-1}b_j^2
           \le \left(\frac{\sum_l\lambda_l^2}{2(n-1)}\right)^{n-1}.
                                                                    \tag{4}
$$
这里两条次对角线都计入平方迹。以每个振幅至少 $\psi_i$ 收尾即可。没有用双窗可公用的矩阵。

## 依各行选择权

令 $r_i=\sum_{j\in S,\ j\ne i}\Gamma_{ij}$，先取 $r_i>0$，其余情形可将分母加上小常数。选 $\psi_i=r_i^{-1/2}$，由几何平均不超过算术平均，
$$
             V\le\sum_{i\ne j}\tfrac12
                         \Gamma_{ij}(1/r_i+1/r_j)=n .
$$
从而
$$
 \boxed{\quad
    c\Pr_*(S\subseteq K)
      \le \left(\frac n{2(n-1)}\right)^{n-1}
               \left(\prod_i r_i\right)
               \left(\sum_i\frac{\Gamma_{ai}}{\sqrt{r_i}}\right)
               \left(\sum_i\frac{\Gamma_{bi}}{\sqrt{r_i}}\right).
 \quad}                                                            \tag{5}
$$
更一般地，可先用任意 $d_i$ 令 $\lambda_l$ 非中心平移，再在 (1) 第一行保留每个根的振幅。对三维原格按[多盒稿 (2) 后][many]逐固定试验先自由耗尽、再送远端，即可用于非负角首根前的相同分离盒。单独估计 (5) 仍允许各行都有很大的 $\Gamma-G$，需另有跨盒控制。

[minor]: ../../20261211-ising-c4-05/zero/minor.md
[many]: ../../20261211-ising-c4-05/zero/many.md
[hit]: ../../20261211-ising-c4-09/projection/hit.md
[tube]: ../../20261211-ising-c4-09/tube.md#有限图输入
