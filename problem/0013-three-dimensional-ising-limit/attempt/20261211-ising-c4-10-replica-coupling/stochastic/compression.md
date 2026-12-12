# 由一枚向量的预解式序造保向量的压缩

这是[水平核反测](ultraviolet.md)的 Hilbert 空间引理。内积取实数，结论可复化。设 $\mathcal H=L^2(\mu)$ 可分，$\mu$ 为有限非零测度，$e=1$。真实参考算子 $X$ 乘以正函数 $x$，$X\ge c I$，且 $e\notin\operatorname{Dom}\sqrt X$。令 $B$ 为同型域的正自伴算子，$c_1 X\le B\le C_1 X$ 按型成立。令 $P$ 为到 $e^\perp$ 的正交投影。

假设存在固定 $0<\eta<1$，在所有 $q>0$ 上有
$$
 \boxed{\quad
 \langle e,(X+q)^{-1}e\rangle
       \ge \langle e,[Y+qG]^{-1}e\rangle,\qquad
           Y=(1-\eta)B,\qquad G=I-\eta P .
 \quad}                                                             \tag{1}
$$
则有一份辅助 Hilbert 空间 $\mathcal K$、其上非负自伴算子 $C$ 与等距映射 $V:\mathcal H\to\mathcal H\oplus\mathcal K$ 满足
$$
       Ve=(e,0),\qquad
          V^*(X\oplus C)V=B                                      \tag{2}
$$
第二式为闭型等式，含型域。若只有 $\eta=0$ 的预解式序，下面的收缩构造仍成立，补成等距时另需处理型的闭性。

## 两个范数的同时收缩

先造 $W:\mathcal H\to\mathcal H$，使
$$
           W^*e=e,\qquad W^* W\le G,\qquad W^* XW\le Y .            \tag{3}
$$
取型域任意有限多个线性无关向量 $h_i$，记 $G_{ij}=\langle h_i,G h_j\rangle$，$Y_{ij}$ 为相应型配对，$\ell_i=\langle e,h_i\rangle$。要求找一组 $w_i=W h_i$ 使两种 Gram 矩阵分别不超过 $G_{ij},Y_{ij}$，同时 $\langle e,w_i\rangle=\ell_i$。允许 $w_i$ 遍历型域，所得两张 Gram 矩阵各加任意半正定矩阵，与最后一列线性量组成的三元组形成闭凸集。凸性由范数平方的凸性，闭性由取有界型范数下的弱收敛子列及下半连续性。

若目标不在该集，可严格分离。因前两项能加半正定矩阵，存在两张非负矩阵 $S,T$ 和实向量 $c$ 使
$$
       \operatorname{tr}(S G+T Y)-2 c^{\mathsf T}\ell
         <\inf_w\int
          \left[w(a)^{\mathsf T}(S+x(a) T)w(a)
                                  -2c^{\mathsf T}w(a)\right]d\mu(a).
                                                                    \tag{4}
$$
左边的 $G,Y$ 取上述有限矩阵，$w(a)$ 是各 $w_i(a)$ 排成的列。给 $S,T$ 同加足够小的严格正对角量，右边不会变小，故可设两者严格正定。以共同可逆合同将 $S,T$ 化为 $I,\operatorname{diag}(\lambda_i)$，即同时更换 $w_i,h_i$ 的基，并对 $c$ 作对偶变换。此时右边各项为
$$
                      -c_i^2\langle e,(1+\lambda_i X)^{-1}e\rangle .
$$
左边第 $i$ 项由配方至少为
$$
                       -c_i^2\langle e,(G+\lambda_i Y)^{-1}e\rangle .
$$
由 (1) 取 $q=1/\lambda_i$，后者不小于前者，矛盾。

在型范数稠密的可数线性张成上用这一有限构造和对角弱收敛，再用两种范数的上盖延拓，得到 (3)。第一项与 $G\le I$ 给 $\langle e,W e\rangle=\|e\|^2$ 且 $\|We\|\le\|e\|$，故 $We=e$。

## 余下两种型

记 $L=(I-W^*W)^{1/2}$，$\mathcal K=e^\perp$。$L$ 消去 $e$，在 $\mathcal K$ 上满足 $\sqrt\eta I\le L\le I$。在 $L(\operatorname{Dom}\sqrt B)\subset\mathcal K$ 上定义
$$
             \mathfrak c[Lh]=B[h]-X[Wh] .
$$
该定义良好，因为 $\ker L=\mathbb R e$ 与型域只有零交。其域稠密，且
$$
                         \eta B[h]\le\mathfrak c[Lh]\le B[h].
$$
若 $Lh_n$ 按此型范数 Cauchy，则 $h_n$ 按 $B$ 型范数 Cauchy，极限 $h$ 仍属型域，且 $Lh_n\to Lh$ 按 $\mathfrak c$ 的型范数收敛，故该型闭。取对应自伴算子 $C$。置 $Vh=(Wh,Lh)$，即有 (2)。为核对完整型域，若 $Vh$ 属右侧环境的型域，则 $Lh=Lh_0$ 对某个 $h_0\in\operatorname{Dom}\sqrt B$，所以 $h-h_0=t e$。又 $Wh-Wh_0=t e$ 在 $X$ 型域，只可能 $t=0$。

这里未用任何高能端点的点质量。严格余量与 $e$ 不在型域这两个条件，使新增坐标上得到的是普通稠密闭型。
