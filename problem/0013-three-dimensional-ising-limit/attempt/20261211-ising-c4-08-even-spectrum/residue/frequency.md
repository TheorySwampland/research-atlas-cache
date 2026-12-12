# 每条轨道上有限频率窗内的负向角波

Lacia，ising-c2-08。采用[物理反对偶的全频判据](../pencil/dual.md)及其物理候选上游，另用[逆长度稿](../cluster/rate.md)与[先选时刻再磨光](window.md#先选时刻再磨光)。本页把全频稿的必要条件局部化到每一条典型轨道、大尺度的每一段，并给出对数频率的上界。不要求 $C$ 在任何角域上已有底空间代表，也不使用[算子线条件](domain.md)。

## 条件结论

在所选的非固定不变 Radon 测度 $m$ 上，允许总量无穷，沿用全频稿的角型
$$
 \begin{gathered}
  P_\xi=A+2\xi C+\xi^2,\qquad T=iC,\qquad
  K_\xi[u]=2\Re T(P_\xi u,u),\\
  a_{E,\xi}(u)=\|(1+P_\xi/E)^{3/2}u\|,\qquad
  b_{E,\xi}(u)=\|(1+P_\xi/E)^{-1/2}T u\|,\qquad
  G_{E,\xi}^2=a_{E,\xi}^2+b_{E,\xi}^2 .
 \end{gathered}
$$
这里 $u\in\operatorname{Dom}(1+P_\xi)^{3/2}$，$Tu$ 按反对偶。对 $m$ 几乎处处的 $X$，存在正整数 $n$ 及 $R_0<\infty$，使对所有 $R\ge R_0$、每个含 $\sigma_{\log R+[-n,n]}X$ 的中心开集 $G\subset S$，皆有实数 $\xi$ 和上述域中的 $u$ 满足
$$
 \boxed{\quad
          |\xi|\le nR,\qquad \beta(\mathbf1_G)u=u,\qquad
       G_{R^2,\xi}(u)=1,\qquad -K_\xi[u]\ge R^2/n .
       \quad}                                                       \tag{1}
$$
$\beta$ 为 07 [角中心表示](../../20261211-ising-c4-07-radial-comparison/orbit/center.md#中心在角空间上的作用)。这个结论只在所列物理上游成立时适用，尚未证明真实角空间没有这些负向角波。

同期[全频稿 (9)](../pencil/dual.md#任意固定宽度的频率窗)也独立给出下文的频率截断原理。按该稿的换尺度方法，(1) 对任意给定的 $a_*>0$ 都可将频率上界换成 $|\xi|\le a_* R$。具体在获得原来的 $n$ 后取 $l=\max(1,n/a_*)$，以 $R/l$ 作 (1) 的尺度，角中心段只移了 $-\log l$。由谱定理，$G_{R^2,\xi}\le l G_{R^2/l^2,\xi}$。故重新归一以后
$$
                    -K_\xi[u]\ge R^2/(n l^4) .
$$
将原来的 $n$ 换成不小于 $\max(n+\log l,n l^4)$ 的整数即可。这里同一满测集同时适用于任意 $a_*>0$，所需角中心段放大至多依赖原来的 $n$ 和这枚倍率。

## 有权的全频图

取全频稿的 $y_R,\ z_R=b^2 y_R$，加有限和。中心支撑紧，尺度光滑，第二簇经推进高斯。设 $h$ 为实有界、沿流光滑的紧支中心权。下文 $z=h z_R$，$\mathscr W$ 为物理质量平方根图。可以取一个固定 $f\in L^2(m)$，记
$$
      B(h)=\|h\|_m^2+\|\dot h\|_m^2+\|h f\|_m^2 .
$$
对任意所需的有限个平移多项式 $p_0$，
$$
   \|p_0 z\|_{\mathscr W}+\|T_{\rm phys}p_0 z\|_{\mathscr W^*}
                     +R^{-1}\|G_\lambda p_0 z\|\le c\sqrt{B(h)} .   \tag{2}
$$
这是[全频稿 (2)–(4)](../pencil/dual.md#将同楔反对偶提高半阶)的带权版本。具体 $T_{\rm phys}p_0 z_R$ 在物理反对偶中的逐中心范数由各固定单簇的 $\mathcal H_{-1/2}(a)$ 范数乘另一簇在该图的一致算子上盖及有限个平移导数支配。取这些单簇逐中心范数之和为 $f$，由同楔精确乘积公式及该稿从 $\mathcal H_{-1/2}(a)$ 到 $\mathscr W^*$ 的动量权换算即得。中心微分额外一项是 $\dot h$ 乘原波。其余两项由每簇的共同定位及几何导数展开给出。没有将角侧的 $T$ 在单一纤维上当作算子。

固定 $0<\delta<1/4,\ N>4$，用全频稿的有限传播分解，取 $\chi_R=\chi(\Lambda/R)$，光滑窗在 $[\delta,N]$ 上一，支在 $[\delta/2,2N]$。记
$$
       \psi_R=\sum_{j=0}^5 F_j \chi_R H^j z,\qquad
               v_R=R\,\mathcal T^{-1}\psi_R,\qquad E=R^2 .
$$
全频稿 (5) 可用逐中心的一致版本
$$
   \|(1-\chi_R^2)H z\|_{\mathscr W}
          \le [C(\delta+N^{-1})+C_{\delta,N}/R]\|h\|_m .
$$
对 $H z_R,H^2 z_R$ 的普通范数用[回归稿 (4)](return.md#带中心权的双簇)，再用质量乘子等式，导数只付 $C_{\delta,N}/R$。故由全频稿 (6)–(8) 的同一证明，
$$
 \begin{aligned}
   \left|\mathcal J(z,z)+4E^{-1}\int
                            K_\xi[\widehat v_R(\xi)]d\xi\right|
        &\le [C(\delta+N^{-1})+C_{\delta,N}/R] B(h),\\
      \int G_{E,\xi}(\widehat v_R(\xi))^2 d\xi
        &\le C_{\delta,N} B(h).
 \end{aligned}                                                      \tag{3}
$$
各图估计对原输入线性齐次，所有伸缩微分只用 (2)。在对数长度处，$v_R$ 支在 $\log R+[\log(\delta/3),\log(3N)]$，只要 $R$ 比固定传播半径充分大。

## 频率截断

还有
$$
         \int |\xi|^2 a_{E,\xi}(\widehat v_R(\xi))^2d\xi
                                      \le C_{\delta,N} R^2 B(h).    \tag{4}
$$
令 $p=-i\partial_x$，则 $p v_R$ 为 $R\mathcal T^{-1}$ 作用于 $-i(G_\lambda-1)\psi_R$。这个新输入及其 $H,H^2$ 像仍支在原来的传播带，普通范数均至多 $C_{\delta,N}R\sqrt{B(h)}$。确实在每个 $H^l F_j\chi_R H^j z$ 上微分，$0\le l\le2$，伸缩移过 $H^l F_j$ 只额外产生其符号的对数导数，仍是有界有限传播算子。$D_\lambda\chi_R$ 有界，$G_\lambda H^j z$ 由 (2)。$H^l$ 与伸缩的齐次换位可先用群差商在 $H^l$ 的图中核验。于是 $(G_\lambda-1)\psi_R$ 满足全频稿 (8) 第一项的各个输入上盖，只多 $R\sqrt{B(h)}$。将该计算施于 $p v_R$ 即得 (4)。没有微分 $T_{\rm phys}$。

由 $E^{-1}|K_\xi[u]|\le 2 a_{E,\xi}(u)b_{E,\xi}(u)$ 及 Cauchy，
$$
          E^{-1}\int_{|\xi|>nR}
                      |K_\xi[\widehat v_R(\xi)]|\,d\xi
                          \le C_{\delta,N} n^{-1} B(h).             \tag{5}
$$
有限频率窗中的中心支撑可一次读取。若对 $h(X)\ne0$ 的中心有 $\sigma_{\log R+[-n,n]}X\subset G$，且 $[-n,n]$ 包含 (3) 后的对数长度偏移段，则 $v_R(x)$ 支在角中心 $G$，因为在原物理坐标中心乘子与 $F_j,\Lambda,H$ 对易。按 $\beta(h\circ\sigma_{-x})$ 换元后，整份 $v_R$ 都由**同一**角投影保持，故 $\widehat v_R(\xi)$ 几乎处处仍支在 $G$。没有将随 $x$ 变化的投影移过 Fourier 变换。

## 每条轨道的全部大尺度

令 $b_n(R,Y)$ 为所有开集 $G\supset\sigma_{[-n,n]}Y$ 上的下确界，其中每个开集的读数是
$$
     \sup_{\substack{|\xi|\le nR,\ \beta(\mathbf1_G)u=u\\
                      G_{R^2,\xi}(u)\le1}}
                         (-K_\xi[u])_+/R^2.
$$
对固定 $R$ 它关于 $Y$ 上半连续。对 $R'\le R$，将读数的 $R$ 换成 $R'$ 至多增加到原值的 $(R/R')^4$ 倍。确实频率段缩小，$G_{R'^2,\xi}^2\ge(R'/R)^2 G_{R^2,\xi}^2$ 由谱定理直接得到。记
$$
       E_*=\bigcap_n
           \{X:\liminf_{s\to\infty}b_n(e^s,\sigma_s X)=0\}.
$$
实时间可换成整数时间。若一枚实 $s$ 对 $n+1$ 给小值，令 $j=\lfloor s\rfloor$，同一开集对 $j,n$ 有效且读数至多多 $e^4$ 因子。故 $E_*$ 为 Borel 集。它也对流不变。将时间原点移动 $t$，在原轨道用 $s$ 时刻，在移动后的轨道用 $s-t$，中心相同。频率段的固定倍率变化可先将 $n$ 放大到至少 $n e^{|t|}$，两个 $G$ 范数及 $R^2$ 分母则只变固定倍率。

固定 $\delta,N$ 后取足够大的 $n$。在整数 $j$ 的好中心集用 $b_{n+1}(e^j,Y)<1/n$，按[短窗稿的先分割后磨光](window.md#先选时刻再磨光)对 $E_*$ 选择首个整数、见证开集和相应的沿流光滑权 $h_{j,l}$。由支撑余量、(3)、(5)，取 $R=e^j$ 有
$$
  \mathcal J(h_{j,l}z_R,h_{j,l}z_R)
      \le \left[C(\delta+N^{-1})+
                  C_{\delta,N}(e^{-j}+n^{-1})\right] B(h_{j,l}) .
$$
对全部权求和的费用由短窗稿 (9) 一致控制。按该稿同样次序送首个整数下限、$n$ 到无穷，再取 $\delta\downarrow0,\ N\to\infty$，得到 $E_*$ 上的同楔双簇压力极限非正。这次每簇各含一次 $\partial_b$，总光向动量为五次幂。按[全频稿末节](../pencil/dual.md#一列尺度即可)在不变片上消项，若 $m(E_*)>0$，则该片的非固定迹余项为零，矛盾。故 $m(E_*)=0$。

因此几乎处处有某个 $n$ 的读数从某个尺度起始终有严格正下界。再增加 $n$ 使其倒数严格小于原下界，频带和轨道段扩大只会增加读数，故每份见证开集都有符合 (1) 的 $\xi,u$。这一步允许 $\xi,u$ 随尺度和开集改变。
