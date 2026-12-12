# 双副本的局部交换上界

本页与 [完整胞条件互信息](intrinsic.md) 共用记号。以下是抽象上界，尚未证明所需的模差衰减。两个副本只用于把无限代数的交换放在较大的缓冲代数中，最后取期望的仍是单副本模生成元之和。

## 一个包含关系

在 $\mathcal H$ 上取 $N\subset M$，$\Omega$ 对二者循环分离，$\omega$ 为其向量态。记 $K_L=-(2\pi)^{-1}\log\Delta_{L,\Omega}$，$\mathbf K_L=K_L\otimes1+1\otimes K_L$ 为自伴张量和。给 $A\subset N$。设有酉 $U\in N\bar\otimes N$ 使
$$
         U^*(A\otimes1)U=1\otimes A,\qquad
         U^*(1\otimes A)U=A\otimes1.
$$
令 $\Psi=U(\Omega\otimes\Omega)$，$\nu$ 为其态。只在 $\nu$ 对 $\omega^{\otimes2}$ 在 $M\bar\otimes M$ 上的相对熵有限时读右端，否则把上界定为 $+\infty$。若 $Q\subset N'\cap M$ 为有限矩阵因子，则
$$
 \boxed{\displaystyle
   I_\omega(Q:N)-I_\omega(Q:N\cap A')
       \le \pi\langle\Psi,(\mathbf K_M-\mathbf K_N)\Psi\rangle .}
 \tag{1}
$$
这里模期望差按两个有限二次型值相减。特别地，若 $A\subset L\subset N$ 且 $L$ 为 I 型因子，两个副本间交换 $L$ 的酉具有所需代数作用。分裂性本身未给出它的相对熵或能量界。

**证明。** 对 $L=N,M$，双副本相对 Tomita 算子 $S_{\Omega\otimes\Omega,\Psi}$ 在 $\mathcal L=L\bar\otimes L$ 上是 $U S_{\Omega\otimes\Omega}$。事实上令 $C=BU$，就有 $B^*(\Omega\otimes\Omega)=U C^*(\Omega\otimes\Omega)$。因而相对熵为 $2\pi\langle\Psi,\mathbf K_L\Psi\rangle$。在两代数之间插入 $(N\vee Q)^{\bar\otimes 2}$，相对熵单调性及对乘积参考态的链式法则给
$$
  2\pi\langle\Psi,(\mathbf K_M-\mathbf K_N)\Psi\rangle
    \ \ge\ I_\nu(N_1\vee Q_1:N_2\vee Q_2)-I_\nu(N_1:N_2).
 \tag{2}
$$
这里下标指副本。具体在两端分别把相对熵写成副本互信息与两个副本的边际相对熵之和，后两差分别非负。使用 [Araki 互信息链式法则](https://arxiv.org/pdf/2610.40874#page=6) 所依据的相对熵乘积恒等式。所有量由左侧较大区域相对熵的有限性控制。

(2) 右侧用链式展开并舍去最后的非负条件项，至少为
$$
 \sum_{i=1}^2
   \big[I_\nu(Q_i:N_1\vee N_2)-I_\nu(Q_i:N_i)\big].
$$
第一个量恰为 $I_\omega(Q:N)$。酉在 $N_1\vee N_2$ 内且与 $Q_i$ 对易，原来另一副本独立。第二个量至多为 $I_\omega(Q:N\cap A')$。例如 $U^*N_1 U$ 含在 $N_1\vee N_2$ 中且与 $A_1$ 对易，因为 $N_1$ 与 $A_2$ 对易。故
$$
             U^*N_1 U\subset (N\cap A')_1\bar\otimes N_2 ,
$$
右侧用张量积交换子公式。由乘积真空和互信息单调性得上界。两副本各得一次相同的差，证得 (1)。

## 条件互信息的两个方向

令 $X,B,Y$ 彼此对易，分别有[矩阵逼近](intrinsic.md)，所有用作模算子的代数均对 $\Omega$ 标准。若 $X\vee B=N$，$M=N\vee Y$，取上述 $N^{\bar\otimes2}$ 内的交换酉，要求 $N\cap A'\subset B$，则
$$
       d(X:Y\mid B)
        \le \pi\langle\Psi,(\mathbf K_{X\vee B\vee Y}
                               -\mathbf K_{X\vee B})\Psi\rangle .
 \tag{3}
$$
只需在 (1) 取遍 $Q\subset Y$ 并用 [单侧差 (3)](intrinsic.md)。该条件适用于交换区 $A$ 盖住 $X$ 且其外侧在 $N$ 内留有缓冲的情形，仍须核对 $N\cap A'\subset B$。这里不将存在缓冲自动视为对偶性。

另一个方向不需要该相对交换子假设。设 $U\in((B\vee Y)')^{\bar\otimes2}$ 交换 $X$，或者交换某个包含 $X$ 且含在 $(B\vee Y)'$ 内的代数 $A$。则
$$
 \boxed{\displaystyle
      d(X:Y\mid B)\le
        \pi\langle\Psi,(\mathbf K_{B\vee Y}-\mathbf K_B)\Psi\rangle.}
 \tag{4}
$$
此处只要求 $\nu$ 在 $(B')^{\bar\otimes2}$ 上对真空的相对熵有限。说明特别有用的量词，若对一列有限矩阵 $P_j\subset X$ 交换可得到 (4) 右端一致或渐近上界，且 $P_j$ 强星逼近 $X$，则左端仍可用完整 $X$。证明对每个 $P_j$ 独立作下述论证，再用 [单侧差 (3)](intrinsic.md)。

给定有限矩阵 $Q\subset Y$，对任意与 $Q$ 对易的 $R$ 有
$$
            I_\omega(Q:R)+I_\omega(Q:(R\vee Q)')=2S(\omega_Q).
 \tag{5}
$$
这是 [有限指数熵对偶，定理 1.3 及推论 1.4](https://arxiv.org/pdf/2610.00772#page=6) 的矩阵子系统情形。具体用 $R\subset R\vee Q\cong R\bar\otimes M_k$ 从 $Q$ 取归一迹的条件期望。指数 $k^2$，对偶的归一条件期望在 $(R\vee Q)'\subset R'$ 上同样取 $Q$ 的归一迹，由矩阵因子分解或迹的空间导数公式。两个相对熵各为相应互信息加 $\log k-S(\omega_Q)$，其和为 $2\log k$，即 (5)。这里只使用全空间上的纯向量态，不对几何代数作 Haag 对偶假设。

在 (1) 改取 $N_Q=(B\vee Q)'$，$M=B'$。因 $A\supset X$，
$$
 \begin{aligned}
 I_\omega(Q:X\vee B)-I_\omega(Q:B)
  &=I_\omega(Q:N_Q)-I_\omega(Q:N_Q\cap X')\\
  &\le I_\omega(Q:N_Q)-I_\omega(Q:N_Q\cap A').
 \end{aligned}
$$
$N_Q$ 含在 $B'$ 内且包含 $(B\vee Y)'$，故标准。右侧用 (1)，再用相对熵单调性把 $N_Q$ 缩成 $(B\vee Y)'$。交换子模算子满足 $K_{L'}=-K_L$。最后对 $Q$ 取上确界得 (4)。

## 仍缺的估计

在[相切盘尾项 (1)](ball.md)中，取 $X$ 为标记点的胞，$B$ 为小盘，$Y$ 为大盘比小盘多出的胞组。若 $X$ 与 $B$ 留有间隔，(4) 最自然。若 $X$ 与外部留有间隔，可尝试 (3)。通常 $X$ 与两侧都接触，这时可将 $X=X_1\vee X_2$ 分割，先对靠近外部的 $X_1$ 用 (4)，再对靠近 $B$ 的 $X_2$ 用 (3) 并把 $X_1$ 并入条件区。两个闭合边界接头处仍需控制。两式都要求实际模能差随远端改变而足够快地趋零，完整胞的分裂性质没有单独给出这个速率。
