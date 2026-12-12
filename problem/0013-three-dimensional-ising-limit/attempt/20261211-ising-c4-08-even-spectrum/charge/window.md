# 远长度的单边上盖只须在平方根宽度的窗中检验

Lacia，ising-c2-08。采用[远长度压力 (3)–(4)](parity.md#一项渐近单侧条件)、[两端图分解 (5)](../cluster/graph.md#质量平滑与长度截断)和 02 [长度有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)的候选输入。在任意指定的切线上，只用居中、翻号偶的内部质量平方 $H=\mathsf M^2$ 和真实长度 $\Lambda$。不使用联络的算子实现，也不必用伸缩不变测度。

## 结论

以 $U_X(L)$ 表[奇偶传递稿 (3)](parity.md)的单侧上确界。记
$$
    U_X^\infty=\lim_{L\to\infty} U_X(L)\in[0,\infty].
$$
对 $B\ge1$，正整数 $n$，取
$$
   I_{B,n}=\{\lambda>0:|\sqrt{1+\lambda}-nB|\le2B\}.
$$
记 $U_X(B,n)$ 为相同的上确界，但改用长度支在 $I_{B,n}$ 的测试。明确地，测试 $z$ 在全部质量幂域中，正长度支撑紧，且 $\|z\|+\|H^2 z\|\le1$，取
$$
         \mathcal J_X(z,z)
              =2\Re\langle\Lambda H^2 z,\Lambda z\rangle
                           -2\|\Lambda H z\|^2+8\langle z,H z\rangle .
$$
各上确界含零波，故非负。存在与 $X,B$ 无关的常数 $c$，使
$$
 \boxed{\quad
     \limsup_{n\to\infty} U_X(B,n)
         \ \le\ U_X^\infty
         \ \le\ c\limsup_{n\to\infty} U_X(B,n)+c B^{-2}.
       \quad}                                                       \tag{1}
$$
特别 $U_X^\infty=0$ 等价于
$$
               \liminf_{B\to\infty}\limsup_{n\to\infty}
                                         U_X(B,n)=0 .
$$
外层可只沿任意固定发散序列。$B$ 固定时这些窗在长度 $R$ 附近的宽度为 $O(B\sqrt R)$，相对宽度趋零。上式允许先取远端、再放大这个宽度常数。

## 有限传播的有界分解

记 $\eta$ 为实偶 Schwartz 函数，Fourier 支撑紧，$\eta(0)=1$。令 $l(t)=(1-\eta(t))/t^2$，在原点连续补值。取
$$
      F_0=\eta(\mathsf M),\qquad F_1=(\eta l)(\mathsf M),\qquad
       F_2=l^2(\mathsf M),\qquad I=\sum_{j=0}^2 F_j H^j .            \tag{2}
$$
每个 $H^a F_j$ 在 $0\le a,j\le2$ 时有界且有共同有限传播距离 $r$。与[图分解稿](../cluster/graph.md)相比这里只用两步，因最高项 $H^2 F_2=(1-\eta(\mathsf M))^2$ 是恒等加两项有界有限传播算子。$l$ 的 Fourier 变换支撑紧，由 $(1-\cos(st))/t^2$ 的三角窗表示即可。其余符号是这些有界算子的乘积或 Fourier 紧支的偶 Schwartz 函数。

对于底空间中的有界长度支撑向量 $u,v$，定义
$$
             \mathfrak b_{ij}(u,v)=\mathcal J_X(F_i u,F_j v)
$$
用对角型的极化读取。波不必有零端余量，这里只用压力四项的普通 Hilbert 配对。记 $P_m$ 为 $m\le\Lambda<m+1$ 的投影，$m=0,1,\ldots$。则
$$
 \begin{aligned}
  \mathfrak b_{ij}(P_m u,P_l v)&=0 && (|m-l|>2r+2),\\
  |\mathfrak b_{ij}(P_m u,P_l v)|
         &\le c(1+m)\|P_m u\|\,\|P_l v\|
                                           && (|m-l|\le2r+2).
 \end{aligned}                                                      \tag{3}
$$
第一式由支撑。第二式的要点是压力中三处 $\Lambda^2$ 均可换成 $\Lambda^2-m^2 I$，常数项的系数和由
$$
       \langle H^2 x,y\rangle-2\langle H x,H y\rangle
                                      +\langle x,H^2 y\rangle=0
$$
恰好消失。对 $x=F_i P_m u,y=F_j P_l v$，所有必要质量幂均支在离 $m$ 有界的长度带，故该差乘子的范数至多 $c(1+m)$。末项 $8\langle x,H y\rangle$ 只用普通范数。常数只依赖所取的固定分解。若不用这个抵消，粗略的 $O((1+m)^2)$ 上界只能给与长度同阶的窗。

## 慢变平方分割

取实 $\omega\in C_c^\infty(-1,1)$，使 $\sum_{n\in\mathbb Z}\omega(t-n)^2=1$。可从在 $[-1/2,1/2]$ 上为正的窗除以平移平方和的平方根得到。置
$$
       \chi_n(\lambda)=\omega(\sqrt{1+\lambda}/B-n).
$$
对 (3) 的任一相邻带对，把 $\chi_n$ 同减去 $\chi_n(m)$，记作 $d_n$。在两带上皆有
$$
      |d_n|\le c/(B\sqrt{1+m}),
$$
且非零的 $n$ 仅有一致有界个。对简记的 $u=P_m u,\ v=P_l v$，直接展开得
$$
 \begin{aligned}
  &\sum_n\mathfrak b_{ij}(\chi_n u,\chi_n v)
                                -\mathfrak b_{ij}(u,v)\\
  &\qquad=\sum_n\left\{
       \mathfrak b_{ij}(d_n u,d_n v)
       -\tfrac12\mathfrak b_{ij}(d_n^2 u,v)
       -\tfrac12\mathfrak b_{ij}(u,d_n^2 v)\right\}.
 \end{aligned}                                                      \tag{4}
$$
这里各乘子作用于 $\Lambda$，没有和质量平方交换。由 (3)，右端至多 $c B^{-2}\|u\|\,\|v\|$。对各带求和只有固定个相邻指标，可用 Cauchy，故同一误差上盖对任意有界长度支撑的 $u,v$ 也成立。

给定 (3) 上确界意义中的原始高长度测试 $z$，写
$$
                        z_n=\sum_{j=0}^2 F_j\chi_n H^j z .
$$
这里原始测试是 $U_X(L)$ 的任意一枚允许波。由 (2)、(4)，
$$
 \boxed{\begin{aligned}
        \left|\mathcal J_X(z,z)-\sum_n\mathcal J_X(z_n,z_n)\right|
             &\le c B^{-2}(\|z\|^2+\|H^2 z\|^2),\\
       \sum_n\big(\|z_n\|+\|H^2 z_n\|\big)^2
             &\le c(\|z\|^2+\|H^2 z\|^2).
 \end{aligned}}                                                     \tag{5}
$$
首式把 (4) 对 $u=H^i z,v=H^j z$ 的九个结果相加，次式由有界算子 $H^a F_j$、平方分割及 $\|H z\|^2\le\|z\|\,\|H^2 z\|$ 即得。形式上的 $n$ 和在原始紧长度支撑下均为有限和。

## 窗口与极限次序

每个 $H^j z$ 的支撑都不超出原长度支撑，可在传播余弦的零时取强导数。固定 $B$ 后令 $L\to\infty$，非零的 $n$ 因此一致趋向正无穷，$\chi_n$ 所给的 $\sqrt{1+\lambda}$ 余量为 $B$。$H^a F_j$ 的固定传播长度 $r$ 仅使该坐标增加或减少 $O(r/\sqrt L)$。所以 $z_n,H z_n,H^2 z_n$ 支在 $I_{B,n}$，而且还可容许一次至多一的传播。若 $z_n$ 没在全部质量幂域，以 $\eta(\delta\mathsf M)$ 再作小时间光滑化。其支撑仍在该窗内，且在该固定窗的 $\|\cdot\|+\|H^2\cdot\|$ 图中收敛。因 $\Lambda$ 在固定窗有界，压力也收敛。故
$$
          \mathcal J_X(z_n,z_n)\le U_X(B,n)
                               (\|z_n\|+\|H^2 z_n\|)^2 .
$$
用 (5) 取上确界，再令 $L\to\infty$，得 (1) 右式。左式因各窗下端趋无穷而直接成立。

因此在[奇偶传递稿 (4)](parity.md#一项渐近单侧条件)中，可用本页的双极限代替各 $U_{X_n}^\infty$。一项更易表达但要求一致性的充分条件，是取任意 $\alpha\in(1/2,1)$，在长度 $R$ 左右宽 $R^\alpha$ 的窗中有
$$
       \limsup_{R\to\infty}\sup_{X\in\mathcal K}
           \ \sup_{\substack{\operatorname{supp}_\Lambda z
                     \subset[R-R^\alpha,R+R^\alpha]\\
                 z\in\mathscr D_X,\ \|z\|+\|H^2 z\|\le1}}
                                      \mathcal J_X(z,z)\le0 .       \tag{6}
$$
确实每个固定 $B$ 的远端窗都包含于上述形式的窗，取 $R=(nB)^2-1$ 即可。该条件只用一份实数参数。还可在[伸缩换元](../parabola.md#几何生成元)下把 (6) 写成单位长度附近的高质量估计，
$$
       \limsup_{R\to\infty}\sup_{X\in\mathcal K}
         \ \sup_{\substack{\operatorname{supp}_\Lambda z
                  \subset[1-R^{\alpha-1},1+R^{\alpha-1}]\\
                    z\in\mathscr D_X,\ \|z\|+R^{-4}\|H^2 z\|\le1}}
                             R^{-2}\mathcal J_X(z,z)\le0 .          \tag{7}
$$
由原切线转入 $\sigma_{\log R}X$ 时，$\Lambda$ 除以 $R$，$H$ 乘 $R^2$，$\mathcal J$ 乘 $R^2$，而全部实际归一切线集在伸缩下不变。这里的 (7) 仍是缺少的单侧上界，未由缩窗本身推出。
