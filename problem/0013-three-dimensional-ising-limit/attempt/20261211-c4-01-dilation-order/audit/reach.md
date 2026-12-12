# 截断误差与首极点的磁谱质量

本端 ising-01，Lacia。候选。接[径向截断 (1)–(4)](front.md)，用[两窗矩阵 (1)](block.md)、05 端[清环 (1)][barrier]和[无源小盒 (3)][reflux]。本页对密集外尾也给出截断误差估计。穿根时仍需把总质量的误差压小。

## 结论

先在一枚实际磁切线 $U$ 的固定正单位上操作。$g$ 表二点平方根。对非负局部有限测度 $\sigma$，记
$$
    B_r=\sigma|_{Q_r},\quad C_r=\sigma|_{Q_r^c},\quad
    M_r=|B_r|,\quad \delta_r=1-F_U(B_r).
$$
无界支撑取盒限制上确界。设
$$
       F_U(\sigma)=1,\qquad
       \lim_{r\to\infty} F_U(C_r)<1,\qquad
       \sup_x F_U(\sigma|_{Q_d(x)})\le1-\rho
                           \quad\text{某个 }d,\rho>0 .             \tag{1}
$$
由[截断稿 (4)](front.md#第一根与其它根分离)，充分大 $r$ 上定义 $p_r$ 为 $J_U(t B_r)$ 单腿正谱在首枚倒根的质量之半，$p_r\ge c>0$。有
$$
                 \boxed{\qquad \delta_r\le C g(r)p_r .\qquad}       \tag{2}
$$
常数允许依赖 $U,\sigma$。既不需要 $M_r$ 有界，也不需要 $g(r)M_r$ 趋零。若在有限半径已达到 $F_U(B_r)=1$，则 (2) 在以后所有半径上平凡成立。下文假定所有 $\delta_r>0$。

应用于[总质量稿 (1)、(3)–(5)][mass]的场对。若 $F_W(\sigma)\le1$，且 $W$ 满足 (1) 中后两条件，则在固定正宽截顶 $1<c\le\infty$ 下有
$$
 \boxed{\qquad
     \liminf_{r\to\infty}g_Z(r) M_r=0
                         \quad\Longrightarrow\quad F_Z(\sigma)<1 .
 \qquad}                                                           \tag{3}
$$
这允许在其它任意多层有稠密外尾。若只在 $c=1$ 有沿稀疏列的右下导数条件，(2) 仍成立，(3) 的步长问题见末节。

## 首根附近统一的二元估计

下文只读非负光滑紧支窗。考虑 $\sigma$ 的有限盒限制以同一正核磨光及其各个子窗，写 $F=F_U$。有统一的 $\gamma>0$ 使这些窗在磨光半径充分小时第二枚正倒根均至多 $1-2\gamma$。确实[截断稿 (4) 的证明](front.md#第一根与其它根分离)处理全窗时只用了 (1)，子窗同样可分为固定内盒的磨光及其外窗的磨光所上盖的两份。也可用[排名单调 (6) 后][block]。同一证明给出 $F$ 趋一时各窗首枚正谱质量之半有共同正下界。为避免零窗的例外，以下每次讨论的基窗都满足 $F\ge1-\gamma$，必要时减小 $\gamma$。

记 $\alpha_f(u)=D_u F(f)$。若 $F(f)\ge1-\gamma$，$\lambda_2(f)\le1-2\gamma$，$F(f)\le1$ 且 $F(u)\le1$，则对 $n\ge1$ 有
$$
       \left|[s^n]F(f+s u)\right|\le C_\gamma^n\,\alpha_f(u).
                                                                    \tag{4}
$$
这里 Taylor 展开取从 $s=0$ 的首枚单根延拓。另若 $f+u$ 也在上述族中，则
$$
  \boxed{\quad
   F(f+u)-F(f)\le C_\gamma\alpha_f(u),\qquad
        \alpha_{f+u}(u)\le C_\gamma\big(F(f+u)-F(f)\big).
  \quad}                                                           \tag{5}
$$

对 (4)，用 $f,u$ 的[两窗精确表示](block.md#一对窗的精确-hilbertschmidt-表示)，记
$$
   T=\begin{pmatrix}A&Q\\Q^*&E\end{pmatrix},\qquad
             \|T\|=F(f+u)\le2 .
$$
$e$ 为 $A$ 的首枚单位特征向量，$\lambda=F(f)$。在第一块上分出 $\mathbb R e$，对
$$
                T_s=\begin{pmatrix}
                         A&\sqrt s\,Q\\ \sqrt s\,Q^*&sE
                     \end{pmatrix}
$$
把正交补上的压缩记为 $L_s$。在 $|z-\lambda|<\gamma/3$，$|s|\le c_\gamma$ 时，$(z-L_s)^{-1}$ 范数至多 $C_\gamma$，因为 $L_0$ 有固定谱距且 $\|L_s-L_0\|=O(\sqrt{|s|})$。取 $a=(0,Q^*e)$，首枚特征值由
$$
                 z=\lambda+s\langle a,(z-L_s)^{-1} a\rangle
$$
给出。右侧关于 $\sqrt s$ 为偶，换第二块的号即可。取 $c_\gamma$ 充分小，在上述圆周用 Rouché 即有唯一根且全纯。这时 $|z-\lambda|\le C_\gamma|s|\|a\|^2$，而 $\alpha_f(u)=\|a\|^2/\lambda$，由 $L_0$ 在第二块为零得到。用 Cauchy 得 (4)。

证明 (5)。令 $b=(e,0)$，则 $\langle b,T b\rangle=\lambda$，$\|(T-\lambda)b\|^2=\|a\|^2$。按 $T$ 的谱分解，
$$
   \big(F(f+u)-\lambda\big)\big(\lambda-\lambda_2(f+u)\big)
                         \le\|(T-\lambda)b\|^2 .
$$
确实谱上 $(F(f+u)-x)(\lambda_2(f+u)-x)\ge0$，取 $b$ 的平均即可。得到第一式。对第二式，取 $T$ 的首枚单位特征向量 $v$，第二块投影记为 $P$。沿 $f+(1+s)u$ 在 $s=0$ 求导得
$$
       \alpha_{f+u}(u)=F(f+u)\|Pv\|^2,\qquad
       \|Pv\|^2\le1-|\langle b,v\rangle|^2
                 \le\frac{F(f+u)-\lambda}{F(f+u)-\lambda_2(f+u)} .
$$
最后一步仍用 $b$ 的谱平均。

## 一段参数的正规族

取 $0\le A\le f\le V$，其中 $V$ 是有限盒限制的磨光，$F(A)\ge1-\gamma$。令 $d_0=1-F(A)$。对任意 $0\le u\le V-A$ 有
$$
                     \alpha_f(u)\le C_\gamma d_0 .                \tag{6}
$$
确实由 (5) 有 $\alpha_V(u)\le\alpha_V(V-A)\le C_\gamma d_0$。对充分小的固定 $s>0$，由 (4) 求和给 $F(V+s u)\le F(V)+C_\gamma s d_0$。再由 $F(f+s u)\le F(V+s u)$ 及凸性即得 (6)。

若 $D+v\le V-A$，定义
$$
               P(z)=D_v F(A+zD)\qquad(0\le z\le1).
$$
则 $P(z)/d_0$ 在 $[0,1]$ 的一个固定复邻域内全纯且一致有界。事实上对固定 $z\in[0,1]$，用 $f=A+zD$、$u=D+yv$ 于 (4)、(6)。$[s^{n+1}]F(f+s(D+yv))$ 是 $y$ 的至多 $n+1$ 次多项式。局部联合全纯性由首根单纯及隐函数公式保证。在 $0\le y\le1$ 时该系数由 $C_\gamma^{n+2}d_0$ 上盖。用区间 Markov 多项式不等式于 $y=0$ 的一阶导数，得到
$$
             |P^{(n)}(z)|/n!\le 2(n+1)^2 C_\gamma^{n+2}d_0 .
$$
各固定半径的小圆在实轴重叠处取值一致，故给出所需延拓。

## 以很小的剂量填到窄带前

设 $R\to\infty$，$r=R/K$，$K$ 稍后固定。写
$$
                     H_R=\frac{g(R)p_R}{\delta_R}.
$$
先沿任何使 $H_R\to0$ 的序列论证。每个 $R$ 在取充分大 $L>R$ 后对 $\sigma|_{Q_L}$ 磨光，得 $V$。记 $A$ 为 $B_r$ 的相同磨光，$B$ 为 $B_R$ 的磨光。精度可使 $1-F(A)\sim\delta_r$、$1-F(B)\sim\delta_R$，且 $B$ 的首枚正谱质量之半 $p(B)\sim p_R$。均由[固定测度稿][charge]和共同谱隙传递。对每个固定 $R$ 可让 $L$ 任意增大、磨光足够细。

取 $0<h<1/20$，令 $K=L_0/h$，其中 $L_0$ 是充分大的固定数，独立于 $h$。在 $R/2<|x|_\infty<R$ 内取互不相交的 $\asymp h^{-1}$ 条径向窄带，每条厚 $hR$。各为半开层。从相应原测度限制的磨光中，按 $\alpha_V$ 选一条 $E$，使
$$
                  \alpha_V(E)\le C_\gamma h(1-F(A)).
                                                                    \tag{7}
$$
只用各带总和至多 $V-A$ 及 (5) 的第二式。写 $D$ 为带内侧除 $A$ 外各层的磨光，$v$ 为带外侧各层的磨光，于是 $V=A+D+E+v$。在下文磨光半径可预先取小于 $hR/100$。此时 $A+zD$ 与 $v$ 的支撑距离至少 $hR/2$。

对于 $0\le z\le1$ 记 $f=A+zD$，$p(f)$ 为首枚正谱质量之半。由 $f\le B$ 及磁荷各阶非负性有
$$
             p(f)F(f)^{2n}
                 \le p(B)+\tfrac12 M_R(1-2\gamma)^{2n}.
$$
取 $n=\lceil C_\gamma\log(1/\delta_r)\rceil$，其中常数使最后的幂至多 $\delta_r^2$。因为 $F(f)\ge F(A)$，有 $F(f)^{2n}=1-o(1)$ 一致。因此用球质量界 $g(R)M_R\le C$ 得
$$
           g(R)p(f)\le (1+o(1))g(R)p_R+O_\gamma(\delta_r^2)
                              =o(\delta_r).
                                                                    \tag{8}
$$
特别可取 $f=A$。最后一步使用 $\delta_R\le\delta_r$。

令 $a=hR$。在 $0\le z\le z_0(h)$ 上，取 $L_0$ 足够大、$z_0(h)>0$ 足够小，即可使
$$
             g(a)|f|\le C\big(L_0^{-\alpha}+ z h^{-\beta}\big)
$$
小于任一预先指定的常数。这里 $\alpha,\beta$ 为滑动下幂、上幂，使用 $a/r=L_0$ 和 $R/a=1/h$。取
$$
      s=C_1 g(a) p(f),\qquad
                    u=\frac{f}{F(f)+s} .
$$
$C_1$ 先固定充分大。由 (8)，$s\to0$。对每个窗 $p(f)>0$，故 $F(u)<1$。单腿分式和第二根缝隙给
$$
      g(a)J_U(u)\le C_1^{-1}+C_\gamma g(a)|f| .
$$
使右端小于[清环 (1)][barrier]及[无源小盒 (3)][reflux]所需的固定小量。此处 $L_0$ 可独立于 $h$ 选择。注意 $F(f)+s$ 可以小于一，所用的虚源仍在首根以前。

在 $Q_{4R}$ 中，$v$ 的每个支撑点有半宽 $c a$ 的完整无源邻域。将该点放入平移后的一段尺度为 $c'a$ 的清环中，对单位质量的局部探针用[截断稿 (3) 的证明](front.md#实移时加上一份外窗)。其上盖为 $C g(a)^2 J_U(u)$，乘 $v(Q_{4R})\le C/g(R)$ 得上盖 $C_h$。更远处用以 $R$ 为首层的二幂和，按同一证明得 $C g(R) J_U(u)\le C$，固定倍数的起始层可放在近区。于是 $m_v(u)\le C_h$。但其首极点正项给
$$
             m_v(u)\ge \frac{F(f)\alpha_f(v)}{s}.
$$
这里首枚在 $m_v(t f)$ 的 $1/(1/F(f)-t)$ 留数为 $\alpha_f(v)/F(f)$，化为倒根变量得到上式。因此
$$
       \sup_{0\le z\le z_0(h)}
          \frac{D_v F(A+zD)}{\delta_r}
                 \le C_h\sup_{0\le z\le1}
                               \frac{g(R)p(f)}{\delta_r}\to0 .
$$

## 沿实段传递并向内迭代

由 (6) 之后的正规族和解析唯一性，固定 $h$ 有
$$
                        D_v F(A+D)=o(\delta_r).
$$
这个小量可依赖 $h$，(7) 中的 $C_\gamma$ 则不依赖 $h$。由于 $B\ge A+D$，用 (5) 第一式于 $A+D,v$，再用凸性删掉 $E$，得
$$
 \begin{aligned}
  1-F(B)&\le 1-F(V)+\alpha_V(E)+F(A+D+v)-F(A+D)\\
        &\le 1-F(V)+C_\gamma h(1-F(A))+o(\delta_r).
 \end{aligned}
$$
$L$ 可大到使 $1-F(V)=o(\delta_R)$，取磨光精度保留所有上下盖，遂有
$$
                \delta_R\le(C_\gamma h+o(1))\delta_r .
                                                                    \tag{9}
$$
以上论证对任一 $H_R\to0$ 的序列成立。又由 (8) 在 $f=A$ 处，先取足够细的磨光，
$$
       H_{R/K}\le C K^\beta\big((1+o(1))H_R\,\delta_R/\delta_r
                                         +O_\gamma(\delta_r)\big).
                                                                    \tag{10}
$$

为明确迭代门槛，先取 $h$ 充分小，使 $C_\gamma h K^\beta$ 小于足够小的固定数，因 $\beta<1$ 可行。由 (9) 对所有趋零列成立，存在固定 $\tau>0$ 与 $R_0$，当 $R\ge R_0$ 且 $H_R\le\tau$ 时，均有 $\delta_R\le 2C_\gamma h\delta_{R/K}$。否则可取 $H_R\to0$、$R\to\infty$ 的反例。式 (10) 的第一项上盖来自 (8) 的前一个不等式，不需要 $H_R\to0$。因此选 $h$ 时可预令 (10) 在该门槛下第一项至多 $H_R/2$，再增大 $R_0$ 使第二项至多 $\tau/2$。于是
$$
   H_R\le\tau,\quad R\ge R_0
      \quad\Longrightarrow\quad
   H_{R/K}\le\tau,\qquad
       \delta_R\le q\delta_{R/K},\qquad q K^\beta<1 .
$$
如果有这样的 $R\to\infty$，向内迭代到首次小于 $R_0$，用 $\delta\le1$ 得 $\delta_R=o(R^{-\beta})$。然而 $p_R\ge c$、$g(R)\gtrsim R^{-\beta}$，故 $H_R\to\infty$，矛盾。证明 (2)。

## 稀疏半径

在 (3) 反设下两侧 $F_Z(\sigma)=F_W(\sigma)=1$。$W$ 的余量也适用于 $Z$。若在有限半径已有 $F_Z(B_R)=1$，由[截断稿 (4)](front.md#第一根与其它根分离)和[总质量稿 (2)][mass]直接排除。否则取使 $g_Z(R) M_R\to0$ 的子列。写 $p_R=p_{Z,R}$。由 (2)，
$$
              \delta_R M_R/p_R\longrightarrow0 .
$$
取 $s=\sqrt{\delta_R p_R/M_R}$，则 $s\to0$、$\delta_R=o(s)$、$s M_R=o(p_R)$。固定正宽截顶时可用所有充分小的 $s$ 作为[总质量稿 (3)][mass]中的 $\epsilon_j$，相应 $m_j=1$。由[截断稿 (12) 后的穿根](front.md#任意趋零步长都能穿根)即得矛盾。若 $c=1$ 只知一列稀疏的截顶步长，目前仍需 $g_Z(R)M_R$ 在适合该步长的半径上也小。[截断稿 (1)](front.md)给出了一个充分条件。本页未排除 $g_Z(R)M_R$ 在所有大半径上一致有正下界的情形。

[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[reflux]: ../walk/reflux.md
[mass]: ../rank/mass.md
[block]: ../rank/block.md
[charge]: ../walk/charge.md
