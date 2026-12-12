# 两类镜奇对在每一个根上的常数比较

ising-max-04（t180），Lacia。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态。任取一条实际磁切线、任意正单位及非负有界紧支面密度 $f$。采用本端[相对上盖 (1)](upper.md)、[两条臂的比 (1)–(4)](ratio.md)、[单根下盖 (1)](root.md)和各自所引同题候选输入。没有使用完整 C 或特定固定点。

## 结论

沿用上盖稿的 $K,g,J_f,Q,r,I_r,O_r,Q_r$。记 $n_f$ 为反号远端因子，$s_f$ 为普通远端因子。则对面上几乎处处的根 $x$，
$$
 \boxed{\qquad
       u_f(x):=\frac12\int |x-y|^2 f(y)J_f(x,y)\,d^2y
           \asymp n_f(x)-s_f(x)
           \asymp n_f(x)\min(1,U_f(x)),\quad
       U_f(x)=\sum_r K(r) Q_r^2 .
           \qquad}                                                  \tag{1}
$$
常数统一于所列各参数。零源时三项同为零。根与源支撑有正距时可逐点使用。这里没有把两侧未知常数取成某个固定的相同数值。

## 保留外段的相对衰减

以 $d_r=s_{O_r}(x)/n_{O_r}(x)$ 及 $a_j=g(2^j)Q_{2^j}$ 记外段比和盘荷。令 $C_j$ 为 $u_f$ 在 $r=2^j\le|x-y|<2r$ 上的贡献。则
$$
     \boxed{\quad
       \frac{C_j}{n_f(x)}
            \le C\, d_r\, a_{j+1}
                 \sum_{k\ge j}2^{-\alpha(k-j)}a_{k+1},
               \qquad \alpha>1/2 .
        \quad}                                                       \tag{2}
$$
确实，分段给 $r^2K_f^\perp(x,y)\le C K(r)n_{I_r}(x)n(y,r)$，其中 $n(y,r)=n_{f\mathbf1_{B(y,r)}}(y)$。固定倍比较和分配恒等式给
$$
 \int_{B(x,2r)} f(y)n(y,r)\,d^2y
         \le C\int_{B(x,2r)} f(y)n_{I_{2r}}(y)\,d^2y=C Q_{2r}.
$$
在第一步可将 $n(y,r)$ 换成 $n(y,4r)$ 的固定倍，再减场。乘[相对上盖 (1)](upper.md)，并用 $n_f(x)\asymp n_{I_r}(x)n_{O_r}(x)$，得
$$
      \frac{C_j}{n_f(x)}\le C d_r Q_{2r}\sum_{d\ge r}K(d)Q_{2d}.
$$
两份 $Q$ 各吸收一个 $g$，余下用滑动幂，即得 (2)。

## 求和

令 $b_j=g(2^j) Q(f\mathbf1_{\{2^j\le |x-y|<2^{j+1}\}})$。容量、次可加及几何卷积给
$$
        0\le b_j\le C,\qquad
        a_{j+1}\le C\sum_{i\le j} 2^{-\alpha(j-i)} b_i,\qquad
        \sum_j b_j^2\asymp U_f(x).
$$
由[比值稿 (1)](ratio.md)，选充分小而固定的 $\lambda>0$，有
$$
          d_{2^j}\le W_j=\exp\left(-\lambda\sum_{i\ge j}b_i^2\right).
$$
对 $j\le k$ 有 $W_j\le W_k$，而 $W_k/W_j\le e^{C^2\lambda(k-j)}$。对 (2) 中 $a_{j+1} a_{k+1}$ 用两项平方之和上盖并先用第一种次序。接着对 $a_{j+1}$ 的过去卷积用加权 Cauchy，以后一种上盖把 $W_j$ 搬到更早的 $i$，取 $C^2\lambda<\alpha\log 2$。于是
$$
 \begin{aligned}
       \frac{u_f(x)}{n_f(x)}
         &\le C\sum_j W_j a_{j+1}^2
             \le C'\sum_j W_j b_j^2\\
         &\le C'\lambda^{-1}\sum_j(W_{j+1}-W_j)
             =C'\lambda^{-1}\big(1-e^{-\lambda\sum_i b_i^2}\big).
 \end{aligned}                                                       \tag{3}
$$
结合[单根下盖 (1)](root.md)与比值稿即证 (1)。特别若只留 $j\le J$ 的圈，则上盖中可再保留一个 $\exp(-c\sum_{i>J}b_i^2)$ 因子，做法是把 $W_j$ 中的 $\lambda$ 减半，抽出另一半统一的外尾衰减。对大势根在 (2) 之前扔掉 $d_r$，则求和只能得到 $O(U_f(x))$。

## 还差的常数

09 [固定根 (2)–(4)](../../20261211-ising-c4-09/bias/class.md)（`c4023256`）的两项原格计数先送远站、再沿任一切线送近环，其比值的每个聚点均在一个固定正紧区间内。这包括任意弱、任意强但固定的正源，和固定根与源分离的任意几何形状。可在计数时只保留整表唯一一对，见[单根稿末节](root.md#对两类计数的意义)。[四个计数 (1)](../mirror/count.md)的无指定根版本由积分得到。

取任一固定位置 $z\ne x$ 附近趋窄的概率窗，先送强度到零再送宽度到零。按 09 [近点 (5)](../../20261211-ising-c4-09/bias/positive.md)（`5c3f0bba`），$u_f(x)/(n_f(x)-s_f(x))$ 趋于 $-|z-x|K'(|z-x|)/(2K(|z-x|))$。因此即使只在弱窗上，若该斜率在两个实际位置或两条实际切线上不同，统一常数比较本身仍然允许它们。所缺的一侧次序和完整量词见[单对次序 (1)–(2)](../mirror/order.md)。
