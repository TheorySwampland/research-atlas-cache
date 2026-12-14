# 磁加权下截锥导数的精确临界幂极限

## 1　微分级的极限

用[全纯缺陷稿](rgplus.md)的记号与候选前提，加用 02 [磁加权 (1)–(2)][weight]、[全锥比较 (1)–(2)][cone]。本页只用满足
$$
  \int K_X(e^t) f(\sigma_t X)\,d\mu(X)
       =e^{-2dt}\int f\,d\mu
$$
的概率 $\mu$。它总可在任意非空紧不变集内选到，在极小集上有满支撑。用实际内部质量型在磁高斯波上可测的版本，见[对数 Poisson 稿的可测读法](anglepoisson.md)及[复线段稿第 4 节](boostloss.md)。也可把上述可测性单列为本页条件，周期轨道上只需沿同一条切线换单位。令
$$
    \delta=d-\tfrac12\in(0,\tfrac14),\qquad
    \bar k(R)=\int k_X^+(R)d\mu(X).
$$

**候选定理。** 若支撑中有非固定切线，则存在 $0<L\le+\infty$，使
$$
 \boxed{\qquad
    \lim_{R\to\infty} R^{1+\delta}\bar k'(R)=L,\qquad
    \lim_{R\to\infty} R^\delta[\bar k(aR)-\bar k(R)]
                   = L\,\frac{1-a^{-\delta}}{\delta}
                    \quad(a>1).
       \qquad}                                                     \tag{1}
$$
并有
$$
       \lim_{R\to\infty} R^\delta[\bar k(\infty)-\bar k(R)]=L/\delta .
$$
若支撑只含固定切线，则 $L=0$。这里的幂次极限不用截锥导数的先验正则变动。下文给 $L$ 的正谱公式，且分别给有限 $L$ 和有限 $\bar k(\infty)$ 的不同可积门槛。仅在不动点集之外存在异宿运动时，不一定有磁加权概率覆盖这些点，逐切线结论仍用[全纯缺陷 (1)](rgplus.md)。

## 2　用对数平均选相容的线性因子

沿用 $u_X(z)$，$H,Q,C$ 如全纯缺陷稿，$z$ 取右半平面。以 $u(z)$ 为形式符号，在有限线性组合上对 $H,Q,C$ 的矩阵元取 $\mu$ 平均，仍记这三份型为 $H,Q,C$。它们满足[全纯缺陷 (2)](rgplus.md)之前的非负铅笔条件，故存在辅助空间中的全纯向量 $a(z),b(z)$，使
$$
   \|(a+t b)[v]\|^2=(H+tC+4t^2Q)[v].
$$
这里 $v$ 是 $u(z)$ 的有限线性组合，左边取同一组合。确实，按 $H+4Q$ 的半范数除零完备，$C$ 有界；高斯图界给局部一致全纯性。只要平均型可测，不须逐切线选取可测因子。平均后的对角值来自第 3 节所用的 $T$ 和 $T'$，交叉核由两槽全纯性确定。

对 $c>0$，按缩放 $z\mapsto cz$，三份核分别乘 $c^{-1-\delta}, c^{1-\delta}, c^{-\delta}$。这是因为固定 $X$ 的换元先给共同因子 $n_X(c)=\sqrt c K_X(\sqrt c)$，再有 $H,Q,C$ 的因子 $1/c,c,1$，磁加权公式消掉共同因子和场的变换。令 $\gamma=(1-\delta)/2$。于是对每个 $l\in\mathbb R$，
$$
   a_l(z)=e^{(1-\gamma)l}a(e^l z),\qquad
   b_l(z)=e^{-\gamma l}b(e^l z)
$$
亦给相同的铅笔。两个独立 Gram 核不变，但交叉核未必不变。

在 $[-N,N]$ 平均这对向量的联合 Gram 核，以 $dl/(2N)$ 为权。对角一致，故取可数稠密集和子列后，由 Cauchy 估计得到局部一致极限核。极限核正半定，仍给原铅笔，且平移平均区间的边界误差消失，因而按上述两种重权对一切 $l$ 不变。按核构造新的辅助 Hilbert 空间，仍记向量为 $a,b$。由 Gram 核全纯性、可分性及局部有界性得到向量全纯性。重权公式在向量张成上定义等距，逆步给满射。由连续性得强连续酉群 $V_l=e^{ilD_0}$，且
$$
    a(e^l z)=e^{(\gamma-1)l}V_l a(z),\qquad
    b(e^l z)=e^{\gamma l}V_l b(z).
$$

## 3　极限的正谱

取 $G(z)=z a(z)-i b(z)$，令 $\nu$ 为 $G(1)$ 对 $D_0$ 的正谱测度。用有限谱窗延拓上式至 $|\Im l|<\pi/2$，再放大谱窗，即得
$$
 \|G(1-iy)\|^2=(1+y^2)^\gamma
            \int_{\mathbb R} e^{2p\arctan y}\,d\nu(p).               \tag{2}
$$
若 $\nu=0$，则 $G$ 处处为零。取 $z=1-iy$，
$$
     \|b(z)\|^2-|z|^2\|a(z)\|^2=-8\int P_y(X)\,d\mu(X)
$$
迫使全部平均压力为零，故 $\bar k(R)=-2d/(8R)$。但按 02 [磁网比较][cone]，支撑含移动点时磁网的平均全锥值严格正，增广网逐截面不小于磁网，矛盾。这里 02 所用的高度一与本页的半单位高度只差固定正缩放与磁权，因加权公式不改变严格性。故在定理的移动情形 $\nu\ne0$。

由[全纯缺陷 (3)](rgplus.md)平均，$y>0$ 时有
$$
      2y^2\bar k'(y/2)-1
          =\|y a(1-iy)+b(1-iy)\|^2.
$$
有限 $y$ 紧段交换导数由高斯图界与两槽 Cauchy 估计给出。右边的平方根与 $\|G(1-iy)\|$ 相差至多 $\|a(1-iy)\|=\sqrt{2\delta}$。在 (2) 中让 $y\to\infty$，在 $p>0$ 单调收敛，其余支配收敛，得到
$$
      \boxed{\qquad
              L=2^{-2-\delta}\int e^{\pi p}\,d\nu(p)>0 .
               \qquad}                                             \tag{3}
$$
事实上 $2 y^2=8R^2$，$(1+y^2)^\gamma\sim(2R)^{1-\delta}$。平方根的有界误差不影响极限，允许无穷。按半径积分即得 (1) 余下断言，包括当 $L=\infty$ 时对任意大常数先作下盖。固定情形直接用固定端的 $\bar k(R)$。

## 4　有限全锥值只需一份较弱的谱矩

以上估计也给出
$$
  \bar k(\infty)<\infty
     \quad\Longleftrightarrow\quad
  \int_1^\infty e^{\pi p} p^{-\delta}\,d\nu(p)<\infty .             \tag{4}
$$
确实在取 $dy/y^2$ 的平方积分时，两种向量范数的有界差不影响可积性。对 (2) 作 Tonelli，$p\le1$ 的部分因 $2\gamma<1$ 有限。$p>1$ 的内层积分满足
$$
   \int_1^\infty (1+y^2)^\gamma e^{2p\arctan y}\,\frac{dy}{y^2}
     \asymp e^{\pi p}\int_1^\infty e^{-2p\arctan(1/y)}y^{-1-\delta}\,dy
     \asymp e^{\pi p}p^{-\delta} .
$$
最后用 $v=p/y$ 即得。因而有限整锥值与 (1) 的系数有限是两个不同的谱矩条件，本页未断言真实模型必能分离二者。即便临界矩有限，也仍可能留下非零 $L$。没有由该谱表示推断唯一性。

[weight]: ../../20261211-ising-c4-02-entropy/weight.md
[cone]: ../../20261211-ising-c4-02-entropy/charge.md
