# 稠密外尾接触时每段的磁谱质量增长

本端 ising-01，Lacia。候选。用[截断误差 (1)–(5)](reach.md)、[单极点分解 (4)](front.md)和[分离两盒 (2)–(3)][join]。这里限定[总质量稿 (1)–(5)][mass]的固定正宽截顶 $1<c\le\infty$，并取可能发生接触的单位，即 $M(c)=a$。

## 结论

设非负局部有限测度 $\sigma$ 有
$$
    F_Z(\sigma)=F_W(\sigma)=1,\qquad
       \lim_{r\to\infty}F_W(\sigma|_{Q_r^c})<1,\qquad
       \sup_x F_W(\sigma|_{Q_d(x)})\le1-\rho
                          \quad\text{某个 }d,\rho>0 .
$$
沿用[截断误差稿](reach.md)的记号 $B_r=\sigma|_{Q_r}$，$M_r=|B_r|$，$g=g_Z\asymp g_W$，$\delta_{U,r}=1-F_U(B_r)$，$p_{U,r}$ 为首枚正倒根上的单腿磁谱质量之半。则两场在所有充分大的半径上有
$$
  \boxed{\begin{gathered}
      g(r)M_r\asymp 1,\qquad
      \delta_{Z,r}-\delta_{W,r}\asymp\delta_{Z,r}\asymp\delta_{W,r}
                       \asymp g(r)p_{Z,r}\asymp g(r)p_{W,r},\\
      p_{U,T r}\ge(1+\kappa)p_{U,r},\qquad
                \delta_{U,T r}\le(1-\kappa)\delta_{U,r}
                        \quad(U=Z,W)
  \end{gathered}}                                                  \tag{1}
$$
其中 $T>1$、$0<\kappa<1$ 固定。常数允许依赖 $\sigma$ 和场对。特别存在 $\nu>0$，使
$$
       p_{U,r}\gtrsim r^\nu,\qquad
                 r^\nu g(r)\lesssim\delta_{U,r}\lesssim r^{-\nu}.
                                                                    \tag{2}
$$
这排除了只由静止内核给出有界绝对留数的机制，仍允许在各层同时增益的外尾。

## 两场的余量和留数

第一行的质量界分别由[稀疏半径 (3)](reach.md#稀疏半径)及球质量上盖给出。由[截断稿 (4) 后](front.md#第一根与其它根分离)有 $\delta_{Z,r}>0$。先证两侧余量可比。固定充分大 $r$，在两场取相同的光滑磨光 $f$ 和 $u$，分别来自 $B_r$ 和 $B_L-B_r$，$L\to\infty$。取磨光趋零，$V=f+u$ 在两场都有 $F_U(V)\to1$，且 $F_U(f)\to F_U(B_r)$。

任取子列使 $\alpha_{U,V}(u)=D_uF_U(V)$ 在两侧有极限。则两极限相同。确实对正负小 $s$ 均有 $V+s u\ge0$，由 $F_Z\le F_W$ 和[解析界 (4)](reach.md#首根附近统一的二元估计)，
$$
       F_Z(V)+s\alpha_{Z,V}(u)
             \le F_W(V)+s\alpha_{W,V}(u)+O(s^2).
$$
先传极限，再从两侧送 $s\to0$ 即得。由凸性及[同稿 (5)](reach.md#首根附近统一的二元估计)，
$$
       F_U(V)-F_U(f)\le\alpha_{U,V}(u)
                       \le C_\gamma(F_U(V)-F_U(f)).
$$
因此 $\delta_{W,r}\asymp\delta_{Z,r}$，常数与 $r$ 无关。此步与[共同法向 (9)][normal]的支撑概率法相容，这里只读一个固定尾部的数值。

令
$$
      \Delta_r=F_W(B_r)-F_Z(B_r),\qquad P_r=\max(p_{Z,r},p_{W,r}).
$$
声称 $P_r\lesssim M_r\Delta_r$。否则沿一列有 $\Delta_r M_r/P_r\to0$。可取 $s\to0$ 使 $\Delta_r=o(s)$ 且 $s M_r=o(P_r)$。记 $a_U=F_U(B_r)$。在 $B_r/(a_W+s)$ 上由[首根前序 (4)][mass]和[单极点分解 (4)](front.md#第一根与其它根分离)得
$$
                     p_{W,r}\ge p_{Z,r}-o(P_r) .
$$
因此 $p_{W,r}=(1+o(1))P_r$。在 $v=B_r/(a_Z-s)$，两场都恰过一根。取固定的 $1+\epsilon<c$，则 $F_W(v)<1+\epsilon$，且
$$
       -J_W(v)\sim p_{W,r}/s\gg M_r,\qquad
          J_W(v/(1+\epsilon))\le C_\epsilon M_r .
$$
这里 $\gg$ 表两者比值趋于无穷。由[反向条件 (5)][mass]，$-J_Z(v)\ge b(-J_W(v))$，其中 $b>1$。同乘 $s$ 即与 $p_{Z,r}\le P_r$ 矛盾。前后两次比较都是先在充分细的共同磨光窗上做，因读数位置严格避根且两场第二根有共同余量，最后才取磨光极限。这个论证容许 $\Delta_r=0$ 沿子列出现，因而也排除了该情形。

现有
$$
    P_r\lesssim M_r\Delta_r\le M_r\delta_{U,r}\,C
                           \lesssim M_r g(r)p_{U,r}
                           \lesssim p_{U,r}
$$
其中用[截断误差 (2)](reach.md)。得 (1) 首行。特别两侧均有 $g(r)p_{U,r}\to0$。

## 一枚远胞的选择

以下只用一场 $U$，省略下标，$g$ 暂取该场自身的二点平方根。设 $\gamma>0$ 为前述第二根余量，缩小到使有关窗第二枚正倒根至多 $1-2\gamma$。给定小常数 $\ell>0$，固定大的 $L$，再取充分大的固定 $K$。由 (1) 首行与滑动下幂，在
$$
                  L r\le |x|_\infty\le K L r
$$
内的质量至少为 $c/g(KLr)$，其中 $K$ 只需依赖 (1) 的比较常数和模型。用固定数目的小盒覆盖此环，每个小盒半宽小于 $\ell L r/4$。有一枚小盒中心 $x$ 位于环内，$n=|x|_\infty$，盒内限制窗的质量乘 $g(n)$ 至少为固定的 $c_{\ell,K}>0$，与 $L$ 无关。乘一枚不超过 $1/4$ 的常数，得到 $u_0\le B_{T r}-B_r$，$T=2 K L$，使
$$
          g(n)|u_0|=\eta,\qquad F(u_0)\le1/4 ,
$$
其中 $\eta>0$ 可预先任取充分小的常数。磨光后记为 $u$。记 $B_r,B_{T r}$ 的同核磨光为 $f,V$，故 $f+u\le V$。取磨光足够细使 $u$ 支在半宽 $\ell n$ 的小盒，$f$ 支在 $Q_{2r}$。用 $p(f)$ 记其首枚正谱质量之半，取精度使 $p(f)/p_r\to1$，$1-F(f)\sim\delta_r$，$p(V)/p_{Tr}\to1$。

按次序先取 $\ell$ 足够小，再依次取 $\eta$ 足够小、$\xi>0$ 充分小于 $\eta$，最后 $L$ 取充分大。所有数在 $r\to\infty$ 之前固定。令
$$
       s=\frac{g(n)p(f)}{\xi},\qquad t=\frac1{F(f)+s},
          \qquad q=J(t f),\qquad q_u=J(u).
$$
由 (1) 首行 $s\to0$，$t\to1$。由单极点分解和单腿正分式，
$$
       \xi\le g(n)q\le \xi+C_\gamma g(n) M_r\le2\xi,\qquad
       \eta\le g(n)q_u\le2\eta .                                  \tag{3}
$$
最后选 $L$ 大就可使 $g(n)M_r\lesssim L^{-\alpha}$ 小于任一预定常数，$\alpha$ 为滑动下幂。两窗满足[两盒相对式 (2)–(3)][join]。以下所需的相对误差小于 $1/2$，只须 $\ell,\eta,1/L$ 取够小。记 $K_{12}=G_U(0,x)\asymp g(n)^2$。

## 先算首根移动

在两盒配分比公式中把第二盒换为 $a u$，$0<a\le1$。除以 $a$ 后令 $a\downarrow0$，相对误差上盖不变，故
$$
         m_u(t f)=-D_u\log M(t f)\asymp K_{12} q |u|
                                    \asymp \xi\eta .
$$
另一方面，按该磁化的首极点及余谱上盖，
$$
        m_u(t f)=\frac{F(f)\alpha_f(u)}s+O_\gamma(G_U(f,u)).
$$
交叉二点至多 $C g(n)^2 M_r |u|$，取 $L$ 充分大使余谱项较 $\xi\eta$ 任意小。故
$$
              \alpha_f(u)\asymp p(f)g(n)\eta .
                                                                    \tag{4}
$$
特别，由凸性和[截断误差 (5)](reach.md#首根附近统一的二元估计)，
$$
 \begin{aligned}
  1-F(V)&\le 1-F(f)-c\,p(f)g(n)\eta ,\\
  F(t f+u)&\le t F(f)+C_\gamma p(f)g(n)\eta .
 \end{aligned}                                                      \tag{5}
$$
第二式也适用 $t>1$。事实上 $\alpha_{tf}(u)=\alpha_f(u)$，$t f+u$ 与 $f+u$ 的差的首根倒数趋零。按[任意排名上盖 (3)][sector]，第二根余量仍可留 $\gamma$，故[截断误差 (5)](reach.md#首根附近统一的二元估计)证明的首个谱不等式仍适用。第一行先送磨光极限，再用 $\delta_r\lesssim g(r)p_r$ 和 $g(n)\gtrsim_{K,L}g(r)$，即得
$\delta_{Tr}\le(1-c_{K,L}\eta)\delta_r$。

## 再算磁谱质量

令 $A=t f+u$，$a_0=1-tF(f)=t s$。由 (5)，
$$
           1-F(A)\ge a_0(1-C_\gamma\xi\eta)>0 .
$$
在两盒磁荷公式对第一盒求导，亦即只将 $t f$ 乘以实参数在一处求导。由[分离两盒 (3)][join]和 (3)，
$$
       D_{t f}J(A)\ge D_{t f}J(t f)
                 \big(1+\tfrac12 K_{12}q_u(2q+q_u)\big)
                  \ge (1+c_1\eta^2)D_{t f}J(t f).                 \tag{6}
$$
令 $p(A)$ 为 $A$ 的第一枚正谱质量之半。非负方向的磁荷导数非负，故 $D_{t f}J(A)\le D_A J(A)$。径向导数的正分式给
$$
    D_A J(A)\le \frac{p(A)}{(1-F(A))^2}
                      +C_\gamma M_{T r},\qquad
       D_{t f}J(t f)\ge\frac{t\,p(f)}{a_0^2}.
$$
确实在 $\lambda$ 处的每份对称谱原子，径向导数对应 $1/(1-\lambda)^2$ 和 $1/(1+\lambda)^2$。总质量为 $|A|\le2 M_{Tr}$。且
$$
           \frac{a_0^2 M_{Tr}}{p(f)}
                   \le C_{\xi,K}\,g(n)p(f)\longrightarrow0 .
$$
代回 (6) 得
$$
       \frac{p(A)}{p(f)}
             \ge(1-C_\gamma\xi\eta)^2
                            \big((1+c_1\eta^2)t-o(1)\big)
                   \ge1+c_2\eta^2 .
$$
最后一步预先取 $\xi\le c_\gamma\eta$，再令 $r$ 充分大。式 (4)–(6) 中先于 $L$ 选取的常数均不依赖 $L$，$L$ 只用来确保 (3) 的上盖和 (4) 的余谱误差足够小。

令 $A'=A/\max(1,t)$，则 $A'\le V$，$p(A')=p(A)/\max(1,t)$，且 $1-F(A')=O_{\xi,K,L}(\delta_r)$，后者用 (1) 首行。为将 $p(A')$ 传到 $p(V)$，取 $j=\lceil C_\gamma\log(1/\delta_r)\rceil$，用磁荷系数逐项单调，
$$
         p(A')F(A')^{2j}
              \le p(V)+\tfrac12 M_{Tr}(1-2\gamma)^{2j} .
$$
取 $C_\gamma$ 大到使最后的幂至多为 $\delta_r^2$，则最后一项为 $o(p(f))$，因为 $M_{Tr}\lesssim_{T}1/g(r)$、$\delta_r\asymp p_r g(r)$。且 $F(A')^{2j}=1-o(1)$。所以
$$
                     p(V)\ge(1+c_3\eta^2)p(f).
$$
送磨光极限，得 (1) 第二行余下的结论。两场可同时选取上述常数和 $T$，各场可单独选择该环中的小盒。最后从任意充分大的 $r$ 向内按 $T$ 迭代至某个固定有界半径区间，用 $p_r\ge c$ 与 $\delta_r\le1$ 得 (2)。这里没有假定 $p_r$ 随半径单调。

## 范围

以上所有结论都在局部和远尾有固定首根余量、且有固定正宽截顶的假想接触上。所取远胞的幅度可以极小，因而本页只给某个正幂，尚未将增长下盖和衰减上盖推进到互相矛盾。

[mass]: ../rank/mass.md
[normal]: ../check/unique.md
[join]: ../rank/join.md
[sector]: ../rank/sector.md
