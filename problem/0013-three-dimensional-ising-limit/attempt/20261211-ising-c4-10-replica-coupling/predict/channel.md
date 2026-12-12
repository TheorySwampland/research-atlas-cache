# 位置报告的精度与质量图

ising-max-10，Lacia。取[局部泛函](regular.md)的输入，另用 03 [条件采样](../../20261211-ising-c4-03-even-channel/action.md#任意次条件采样)（ceebb9b6）和 02 [内部型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)（117ab71c）。令 $\mathcal P$ 是实线上均值零的有限二阶矩概率，距离 $W_2$。$l(p)=\sqrt{p(x^2)}$，$l(\mu)=\Lambda$。以下允许单枚实际磁切线或任意概率直积分。$Z$ 用全自旋的低质量代表。

## 报告

允许任意标准 Borel 输出空间与概率核 $p\mapsto K_p$。用
$$
    d_{\rm H}(P,Q)^2=\int(\sqrt{dP}-\sqrt{dQ})^2
$$
表示未除以二的 Hellinger 距离平方，密度可取相对 $P+Q$。称精度上界为 $n>0$ 当
$$
    \boxed{\qquad d_{\rm H}(K_p,K_q)\le \tfrac12\sqrt n\,W_2(p,q)
                               \qquad(p,q\in\mathcal P).\qquad}        \tag{1}
$$
没有输入切线标签。可以按 $n$ 任意换核及其输出空间。以下均为例子。

* 任取取值于有限维 Euclidean 空间的 1-Lipschitz 映射，再加独立协方差 $I/n$ 的高斯噪声。特别可只报 $l(p)$。由高斯亲合度 $\exp(-n|x-y|^2/8)$ 即得 (1)。
* 从 $p$ 中独立取 $n$ 个位置，各加独立方差一的高斯噪声。先耦合两端的原始采样，保留该耦合为共同外变量，对平移高斯的平方距离积分，遗忘外变量只降低距离。取同分位最优耦合即得 (1)。这种观测可以使用整个随机概率的信息。
* 给定已报值的下一步若有共同的精度上界，则顺序组合时上界可相加。确实总亲合度按第一步的两边几何平均测度积分条件亲合度，故总亏损不超过两步各自亏损上盖之和。

给定有界实解码 $d$，置
$$
        A(p)=K_p d,\qquad V(p)=K_p(d-A(p))^2 .
$$
它们连续有界，且
$$
       \limsup_{q\to p}\frac{|A(q)-A(p)|}{W_2(p,q)}
                               \le\sqrt{n V(p)} .                    \tag{2}
$$
更具体地，写密度平方根差与和的乘积，对 $d-A(p)$ 用 Cauchy 得
$$
       |A(q)-A(p)|\le d_{\rm H}(K_p,K_q)
             \big(\sqrt{V(p)}+\sqrt{K_q((d-A(p))^2)}\big).
$$
右端第二个根号中被积量一致有界，(2) 的局部上盖可在每个小球上以趋零的统一误差使用。特别 $A$ 全局 Lipschitz。

## 乘在调和波上

令 $b(r)$ 光滑，支在 $0\le r<R$，零端附近为常数。记 $v=b(\Lambda) A(\mu) Z$，则 $v\in\operatorname{Dom}M$，且
$$
 \boxed{\quad
     \|M v\|^2\le
         2\|b'(\Lambda) A(\mu)Z\|^2+
                  2n\|b(\Lambda)\sqrt{V(\mu)}Z\|^2 .
       \quad}                                                       \tag{3}
$$
另有一项只在 02 [逆权容量 (1)](../../20261211-ising-c4-02-entropy/glancing/capacity.md)（86b2aa13）使用的二点逆权 $\tau$ 下成立。令 $\delta$ 是该权的指标减半，$B_X,c_X$ 如局部泛函稿。则
$$
       \boxed{\qquad
       \mathcal L(v):=\int (B_X+4\delta c_X)(v_X)\,d\tau(X)=0 .
            \qquad}                                                \tag{4}
$$
这是 02 [低质量代表的压缩 (2)–(3)](../../20261211-ising-c4-02-entropy/glancing/visible.md)（1d08ace9）向整份位置概率的连续报告和含零端测试的延伸。只用单条切线时，不预设 (4)。

## 逼近与零端

用独立 $k$ 次采样，$p_x$ 表样本 $x\in\mathbb R^k$ 的经验概率居中后所得。考虑 $a_k(x)=A(p_x)$。因 $W_2(p_x,p_y)\le |x-y|/\sqrt k$，由 (2) 在可微点
$$
       k|\nabla a_k(x)|^2\le n V(p_x).
$$
先对给定 $k$ 作 Euclidean 光滑卷积再截断，并用紧支光滑张量和同时逼近函数和梯度。取 $A_j(\mu)=\int f_j\,d\mu^{\otimes k}$，$f_j$ 为上述逼近。按条件采样链式及实调和波的质量式，有
$$
 \begin{aligned}
   \Gamma(A_j)&\le k\int|\nabla f_j|^2d\mu^{\otimes k},\\
   \|M b A_j Z\|^2
          &=\langle Z,\Gamma(b A_j)Z\rangle
           \le 2\|b' A_j Z\|^2+2\langle b Z,\Gamma(A_j)b Z\rangle .
 \end{aligned}
$$
此处在同一内积中 $b,b'$ 均为长度乘子。质量式只须取更大的紧长度截断的 $Z$，以局部调和性消掉 $H Z$ 项，在零端仍成立。去张量、空间大截断、卷积宽度时，梯度平方由卷积 Jensen 控制，$V(p_x)$ 连续，故对每个固定 $x$ 有上极限至多 $n V(p_x)$，可用全局一致上界。再令 $k\to\infty$，独立采样的 $p_x$ 在 $W_2$ 中几乎必然收敛至原概率。依次用支配收敛、闭型下半连续性，得 (3)。

对有限张量的逼近，用 02 的位置链式，
$$
       B_X(b A_j Z)=\int 2r\,\partial_r\big(b(r)A_j(r_*\nu)\big)
                                     d\langle Z_X,E_{r,\nu}Z_X\rangle .
$$
这里 $r=\Lambda,\ \nu=(1/r)_*\mu$，$r_*\nu$ 表缩放，$E_{r,\nu}$ 是联合谱测度。确实调和性和实性使配对只留 $\Gamma(Q,b A_j)$，$\Gamma(Q,\mu(g))=2\mu(xg')$。在逆权下，谱测度积分后为 $d(B r^{2\delta})\,d\mathbb P(\nu)$，$B=\int\|L_1 Z_X\|^2d\tau$，由 02 压缩稿 (2)。径向分部，在零点的端项因 $r^{2\delta}\to0$ 消失，得到 (4)。上述每层逼近都在普通范数强收敛并在一阶图有界，$B_X$ 的积分在共同长度带上图连续，故可逐次用图弱收敛，证毕。未从 (2) 的形式梯度直接推断任意有界 Borel 函数保图。
