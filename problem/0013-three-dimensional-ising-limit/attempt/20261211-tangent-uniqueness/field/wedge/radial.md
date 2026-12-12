# 高角频带中伸缩频率小于平方根尺度

用[小片与纵向集中 (1)–(3)](critical.md)、[迹窗 (1)](frame.md)、[角频带首项 (1)–(7)](shell.md)和[联合谱表示](mellin.md#联合谱)的候选输入。下文的 $\mu$ 是不变平均上的整数角频率 $j$ 和实伸缩频率 $\lambda$ 的联合谱，$\pi$ 是 02 的小幂回归测度。

## 结论

若 C 失败，对 $0<A<B<\infty$，
$$
 \boxed{\qquad
     \lim_{R\to\infty} R
        \int_{\{A\le |j|/R\le B\}}
                    \min(1,\lambda^2/R)\,d\mu(j,\lambda)=0 .
 \qquad}                                                           \tag{1}
$$
等价地，对每个 $\delta>0$，该带中 $|\lambda|>\delta\sqrt R$ 的质量是 $o(1/R)$。结合[首项 (2)](shell.md)，即对 $\phi\in C_c(\mathbb R\setminus\{0\})$ 和任一有界连续 $\chi$ 有
$$
       \lim_{R\to\infty} R\int \phi(j/R)\chi(\lambda/\sqrt R)\,d\mu
                  =c_* \chi(0)\int\phi(x)\,\frac{dx}{x^2}.
                                                                    \tag{2}
$$
故一次逆尺度的全部首项都可留在某个 $o(\sqrt R)$ 的伸缩频率窗中。没有给出固定宽度频带中的下盖。

## 第一槽固定质量窗的移动

按[迹窗稿](frame.md)取 $h(m)=F(m)-F(2m)$，$U_r$ 为单点标架的迹等距。对任一单切线有
$$
 \boxed{\quad
   \lim_{R\to\infty}\sup_{|\sigma|\le C/\sqrt R}
       \int_1^2\|U_{e^\sigma Rs}h-U_{Rs}h\|^2ds=0
                       \qquad(C<\infty\text{ 固定}).
 \quad}                                                            \tag{3}
$$

取迹窗稿 (5) 前的 $P_R=P_R[\psi]$ 和 $W_R$。在普通二次空间有 $\|P_R-W_R\|=O(R^{-2})$。采用 $\epsilon=(\sqrt2 R)^{-1}$，由[纵向集中 (3)](critical.md)，对每个 $\delta>0$ 有
$$
        \left\|\mathbf1_{\{|x|>\delta/\sqrt R\}} W_R^\vee\right\|
                                                   \longrightarrow0 .
$$
这里 $\vee$ 是 $(n,k)$ 上的空间逆变换。取纵向光滑平均
$\widetilde W_R=\eta_{\sqrt R}*_n W_R$，核由固定紧支光滑概率密度按宽度 $\sqrt R$ 归一。则
$$
        \|W_R-\widetilde W_R\|+\sqrt R\,\|\partial_n\widetilde W_R\|
                                                    \longrightarrow0 .
$$
确实两项在位置侧的乘子是有界函数在 $\sqrt R x$ 的取值，都在零处连续取零。

取 $H_0(k)$ 在小紧段 $I$ 上有正下盖。在 $k\in I,\ r=\sqrt{n^2+k^2}\in[R,2R],\ n>0$ 上换 $n$ 为
$$
                 n'=\sqrt{e^{2\sigma}(n^2+k^2)-k^2}.
$$
此变换及沿直线插值后的 Jacobian 均有固定正下盖，且 $|n'-n|\le C'\sqrt R$。由上一式先换平滑后的函数，再用均值积分，得
$\|W_R(n',k)-W_R(n,k)\|_2=o(1)$，对允许的 $\sigma$ 一致。将第一项标量窗 $H(n'/R)$ 换成 $H(n/R)$ 只多 $O(R^{-1/2})$。两个动量的方向角之差至多 $C R^{-3/2}$。将两个单点向量旋到同一条射线上，额外平方误差以
$$
        C R^{-3}\int_1^2
              \sum_j j^2\|\Pi_j U_{e^\sigma Rs} h\|^2 ds
                                                \le C' R^{-1}
$$
控制，这里用[迹窗 (1)](frame.md)及固定多个倍比段。沿 $r$ 的换元 Jacobian 与一可比，$H$ 在相应正紧段有正下盖，得到 (3)。

## 先固定两端的质量截断

令 $P_R^{\rm ang}=\sum_{A\le |j|/R\le B}\Pi_j$。固定 $T\in 2^\mathbb Z$，按[首项稿 (4)](shell.md)前的换单位，(3) 也可将 $h$ 改成 $h_T(m)=h(m/T)$。参数 $C$ 可随 $T$ 变化。允许同时将第一项乘 $e^{-\sigma/2}$，额外误差由等距估计。对 $\pi$ 使用支配收敛，因两项平方均有 $C T a(X_{[1/T]})^2$ 上盖，这个函数可积。若要处理上确界，标架强连续允许只取有理参数。于是每个有限质量和的径向差在 $\pi$ 平均下仍一致趋零。

再按[首项稿 (5)、(7)](shell.md)先投到 $P_R^{\rm ang}$，从有限质量和换回 $D_X$。移动过的半径 $e^\sigma Rs$ 只改变正紧段，(7) 的高、低两端上盖仍可按范数求和，并且一致于 $R,\sigma$。因此
$$
     \sup_{|\sigma|\le 1/\sqrt R}\int_1^2 ds\int d\pi(X)
       \left\|P_R^{\rm ang}\!
           \left(e^{-\sigma/2}D_X(e^\sigma Rs)-D_X(Rs)\right)\right\|^2
                                                       \longrightarrow0 .
$$
上确界在两份积分之外。由联合谱表示，给定 $\sigma$ 时内层的 $\pi$ 积分正是
$$
            Rs\int_{A\le|j|/R\le B}|e^{i\lambda\sigma}-1|^2d\mu .
$$
对 $\sigma$ 作所示区间的均匀平均，因 $1-\sin v/v\asymp\min(1,v^2)$，得到 (1)。用首项稿的共同有限带质量上盖，(1) 与 (2) 的衔接只需 $\chi$ 在零点连续。按 $\delta=1,1/2,\ldots$ 做对角选取给所说的一份收窄窗，未给定其速率。
