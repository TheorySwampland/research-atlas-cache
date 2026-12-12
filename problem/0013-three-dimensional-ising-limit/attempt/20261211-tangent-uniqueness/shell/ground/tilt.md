# 同半径首态的虚水平位移与实推进

采用[双楔图核 (1)、(3)](core.md)的规范及其候选前提。固定一枚实际切线，轴距一的磁二点为一。所有真空补空间的积分按 $db\,dk/b$ 及内部 Hilbert 空间 $\mathcal K$ 的规范。$J$ 只表示推进，磁质量嵌入记为 $I$。采用 10 [对角与一次变化 (1)](../../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md)为**附加条件**。这里考察能否绕开该稿末节的异半径角度问题。后续[单点定标](anchor.md)另有一个尚未控制的实数。

## 输入与虚移

由 10 的 (2)，存在 $1<d<3/2$ 使 $K(R)=R^{-d}$，$\lambda_r=d$。取 $w_r=(2r)^{-d/2}v_r$，其中 $v_r$ 是 $B_r=r A+C/r$ 的正取向单位首态。$C$ 为真面的 $L_{|y|^2}$，这里 $y$ 可为二维。记水平平移 $\tau_{x,y}$ 的相位为 $Px-ky$。有
$$
 \begin{aligned}
   \langle w_r,\tau_{x,y} w_r\rangle&=(4r^2+x^2+y^2)^{-d/2},\\
   \langle D w_r,D\tau_{x,y} w_r\rangle
          &=2dr(4r^2+x^2+y^2)^{-1-d/2}.
 \end{aligned}                                                       \tag{1}
$$
以下只使用这几项结论，不另读半径导数。取 $0<\epsilon<1$，
$$
     r=(\epsilon^{-1}+\epsilon)/\sqrt2,\qquad
     l=(\epsilon^{-1}-\epsilon)/\sqrt2,\qquad r^2-l^2=2,
     \qquad X_\epsilon=e^{lP}w_r,\quad z_\epsilon=U_\epsilon X_\epsilon .
$$
$e^{lP}$ 是水平位移 $x=-il$。$U_\epsilon$ 与[图核稿](core.md)一致。置 $N=8^{-d/2}$。则
$$
 \boxed{\begin{aligned}
   \|z_\epsilon\|^2&=N,\qquad
   \langle z_\epsilon,A z_\epsilon\rangle=dN/(2\sqrt2),\\
   \langle z_\epsilon,e^{-iky}z_\epsilon\rangle&=(8+y^2)^{-d/2},\\
   c_\epsilon(z_\epsilon,z_\epsilon)&=d(1+\epsilon^2)N/2 .
 \end{aligned}}                                                      \tag{2}
$$
第二行特别给出任意阶横动量的共同图界。事实上这是正高度 $\sqrt2$ 的磁点预测 $u_{\sqrt2}$ 的同一横动量分布。

由 07 [水平解析 (2)–(3)](../../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)，$|\Im x|<r$ 时平移在 $A+C$ 型图解析。因此可在 (1) 取总位移 $-2il$，沿 $x$ 微分还给纵动量。由此
$$
       \langle X_\epsilon,(A,P) X_\epsilon\rangle
                     =(dN/4)(r,l) .
$$
$U_\epsilon^* A U_\epsilon=(rA-lP)/\sqrt2$，得能量一项。搬移本征式给
$$
    \left(2A+C+2ilJ-dr\right)X_\epsilon=0
$$
于型对偶。确实在实位移 $x$ 时 $C$ 的中心搬到 $x$ 产生 $-2xJ+x^2A$，两槽上的 $J$ 一次矩按[刚体推进 (2)](boost.md)使用。取 $x=-il$ 后自配，实部得 $\langle C\rangle_{X_\epsilon}=drN/2$，证 (2)。与任意推进域内的光滑测试配对时，$J$ 可移到测试槽，不要求 $X_\epsilon$ 在其算子域。具体可用[刚体推进核](boost.md)上的型等式，以及对有限次能量图和实推进参数同时卷积的逼近。也可按[角频率稿 (1)](angular.md)的共同图结论先对任意 $A+C$ 算子域测试，$J$ 的型配对由该测试的 $J$ 像给出。一般 $A+C$ 型域与 $J$ 算子域相交的测试，由型域向量 $X_\epsilon$ 在 $A+C$ 算子域的逼近和 $J$ 自伴性即能移槽。

## 极限方程

取 $\epsilon\downarrow0$ 的任意弱聚点 $z$。按 (2)、[图核 (3)](core.md)，
$$
      z\in\operatorname{Dom}\sqrt A\cap\operatorname{Dom}\sqrt Q .
$$
在带 $b,Y,\Lambda$ 的光向表示中满足
$$
    \boxed{\qquad (Q+2b+2iJ-d)z=0,\qquad
                           (b\partial_k+k)z=0 .\qquad}              \tag{3}
$$
第一式的测试域是 $\mathcal G$，$J$ 读到测试槽，第二式按分布解释。为证首式，将本征式乘 $\sqrt2\epsilon$，再用推进共轭，得
$$
 \big[C_\epsilon+2(b+\epsilon^2a)+2i(1-\epsilon^2)J
                                   -d(1+\epsilon^2)\big]z_\epsilon=0 .
$$
先在[双楔测试](core.md)上使用。固定 $\epsilon$ 的检验合法，因这些测试有各阶物理能量、推进一次图及 $C_\epsilon$ 型上盖。用[图核 (3)](core.md)取极限，含 $\epsilon^2 a$ 的项由 (2) 消失，所有极限项都在 $\mathcal G$ 连续，故 (1) 的稠密性足够。

对次式，以 $L$ 表旋转的反自伴导数，取 $[L,P]=-k$、$[L,k]=P$。径向性给 $LX_\epsilon=-l k X_\epsilon$，由水平解析可直接在转动平移方向上微分。于是
$$
       \big[\sqrt2\epsilon U_\epsilon L U_\epsilon^*
                         +(1-\epsilon^2)k\big]z_\epsilon=0.
$$
在光向坐标，第一项为 $G+\epsilon^2 G'$，$G$ 是保持 $b$ 的零旋转，$[G,k]=b$。确实共轭后与 $k$ 的交换子是 $b-\epsilon^2a$，与 $b$ 的交换子是 $-\epsilon^2 k$，与 $a$ 的交换子是 $k$。这三式来自 Lorentz 李代数中普通空间转动的共轭，确定的是群代数元素，故连同自旋作用成立。用[横向 Weyl 对](../../../20261211-ising-c4-02-entropy/scalar.md#表示)选定的光面标架，$G=b\partial_k$，$G'$ 只在固定群光滑测试上使用。先在共同光滑域取极限，再延拓到 $G,k$ 的共同图域。为说明稠密性，先对任意共同图向量按 $G$ 的小实群卷积和 $k$ 的小平移相位卷积作磨光，两者的中心交换子为 $b$。可先限于 $b$ 的紧正段，或将 $b$ 的平移相位卷积一并加入。对该三维子群的紧支光滑核，全部一阶图范数由核导数一次范数控制，故磨光之前可用全群光滑向量作普通范数逼近。磨光之后仍是全群光滑向量，撤卷积在共同图收敛。取 $b,k$ 的紧支光滑窗乘任意内部向量即可读出次式。

## 只剩一份内部向量族

令 $\delta=(d-1)/2\in(0,1/4)$。由 (3)，必有一族 $v(b)\in\mathcal K$，与原来的单位首态 $v_r$ 分开记，使
$$
 \boxed{\begin{aligned}
     z(b,k)&=e^{-b-k^2/(2b)} b^\delta v(b),\\
     v(b)&=e^{-(b-c)\Lambda^2/2}\,v(c)
                                  &&(b>c>0),\\
     \int_0^1 b^{2\delta-3/2}\|M v(b)\|^2\,db&<\infty .
 \end{aligned}}                                                       \tag{4}
$$
这里 $M$ 是内部质量。第二式先对几乎处处的 $b,c$ 成立，再取强连续版本。具体地，由第二个一阶方程，$e^{k^2/(2b)} z$ 关于 $k$ 为常数。代回第一式，在 $b$ 的紧正段上，$-b\partial_k^2$ 对 Gaussian 给 $1-k^2/b$，而 $2b\partial_b$ 多给 $k^2/b$，故
$$
                   2\partial_b v(b)=-\Lambda^2 v(b).
$$
可先在 $\Lambda$ 的任意有界谱段上强解，再由单调穷尽得到第二式。末行由 $\langle z,a z\rangle<\infty$、$2ab=M^2+k^2$ 并积分 $k$。特别因为 $2\delta-3/2<-1$，存在 $b_j\downarrow0$ 使 $\|M v(b_j)\|\to0$。没有要求这些 $v(b_j)$ 的普通范数有界。

(3)–(4) 对弱零聚点也成立。不能单凭 (2) 的范数等式认定弱极限非零。下一页只通过[一项虚移配对](anchor.md)单独处理这一问题和归一系数。
