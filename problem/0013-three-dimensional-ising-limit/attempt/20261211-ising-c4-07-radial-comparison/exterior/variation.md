# 一整个远域的总变差控制

Lacia，ising-07。采用[递增外测试 (7)](first.md)、[05 清洁中转 (1)–(3)](../../20261211-ising-c4-05/relay.md)、[任意实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[整盒与远表相对密度](../../20261211-tangent-uniqueness/fk/mixing.md)及所列候选输入。物理尺度和单位约定同[递增外测试](first.md)。$Q_b(x)$ 是零面内的方片。$\mathcal B_D(x)$ 表距 $(x,0)$ 至少 $D$ 之外的三维体场资料，可加上该开外域内的真面读数。距离按最大范数。边界取开外域，内部紧支穷尽。

## 结论

存在固定 $L,C<\infty$ 使任一实际切线、$0<r\le b$ 的单点磁单位首态均有
$$
     \boxed{\qquad
       \left\|E[h_r^x-\Pi_b^x h_r^x\mid\mathcal B_{L b}(x)]\right\|_1
                    \le C\frac{r}{b}\,g_X(b).
       \qquad}                                                       \tag{1}
$$
等价地，在[线性误差 (1)](first.md)中取更大的固定分离比以后，上盖对**任意有号**有界外读数成立，左端取绝对值。特别在单位半径有 $O(g_X(b)/b)$。只给一次范数，不将它当成条件投影的二次范数上盖。

## 原格上一项可单独用的比较

以 $A$ 记原点半宽 $m$ 的底面方片，$B$ 为半宽 $L_0 m$ 的三维盒外任意有限组站，$L_0$ 固定充分大。对于只读底面的任何递增二次函数 $u$，设
$$
       W=u-E[u\mid A],\qquad
       D_B=\sup_{\substack{\|F\|_\infty\le1,\ F\ \text{递增}\\
                                  F\text{ 仅读 }B}} E[W F].
$$
则
$$
                 \boxed{\quad
                       \|E[W\mid B]\|_1\le C D_B .
                   \quad}                                          \tag{2}
$$
$C$ 不依赖站数、各图样的概率或 $u$。在以下证明中先假设 $B$ 非空。记 $\nu,\mu$ 为 $A,B$ 的边际，$\mu_a$ 为给出 $A=a$ 后的 $B$ 律，
$$
      p_a(z)=d\mu_a/d\mu(z),\quad q_a(z)=1/p_a(z),
      \qquad f_a(z)=E[u\mid A=a,B=z].
$$
由条件 FKG，$f_a$ 是 $z$ 的递增函数，$\mu_a$ 与 $\mu$ 均有关联性。$p_a,q_a$ 都有共同上下正界。并有
$$
                       E[W F]=\int \operatorname{Cov}_{\mu_a}
                                         (f_a,F)\,\nu(da).
                                                                    \tag{3}
$$

## 用一枚共同的递增函数控制密度变化

取 $H(z)=E[\sigma_0\mid B=z]/g_m$。它递增且有固定上确界，由清洁盒的全正、全负预测上盖。对任一 $j\in B$，有逐图样上盖
$$
                        |\nabla_j q_a|\le C\nabla_j H .
                                                                    \tag{4}
$$
这里 $\nabla_j$ 为全差。确实先固定 $B\setminus j$ 的任意图样，余图仍有以零为心、半宽为 $L_0m$ 的固定比例的清洁无场盒。在[05 清洁中转 (3)](../../20261211-ising-c4-05/relay.md#清洁中转盒)用外函数 $\sigma_j$，内端测 $A=a$，得该条件律下
$$
      |\operatorname{Cov}(\sigma_j,\mathbf1_{\{A=a\}})|
                       \le C\nu(a)\,
                            \operatorname{Cov}(\sigma_j,\sigma_0)/g_m .
$$
取 $L_0$ 足够大使 $A$ 装在所需比例的内盒。若该页按完整小盒图样书写，对包含 $A=a$ 的所有内盒图样相加即可，内盒半宽与 $m$ 只差固定倍。因 $p_a(z)=\Pr(A=a\mid B=z)/\nu(a)$，对二值 $\sigma_j$ 的条件均值差正比于上述协方差，两份比例因子相同。得 $|\nabla_j p_a|\le C\nabla_j H$，由 $p_a$ 下盖即得 (4)。

于是对每个 $a$，有
$$
 \begin{aligned}
   |E_\mu f_a-E_{\mu_a}f_a|
                   &\le C\operatorname{Cov}_{\mu_a}(f_a,H),\\
   \operatorname{Cov}_\mu(f_a,F)
                   &\le C\operatorname{Cov}_{\mu_a}(f_a,F+H)
                   \quad(F\text{ 递增},\ |F|\le1).
 \end{aligned}                                                       \tag{5}
$$
第一行用 $E_{\mu_a}q_a=1$ 及 $C H\pm q_a$ 递增。第二行由于
$$
     \operatorname{Cov}_\mu(f_a,F)
             =\operatorname{Cov}_{\mu_a}
                         (f_a,q_a(F-E_\mu F)).
$$
由 (4)，$C(F+H)-q_a(F-E_\mu F)$ 递增，故条件 FKG 给所述上盖。

## 在内外之间放一层完整格壳

以 $Y$ 记半宽 $2m$ 的完整三维格盒壁，律为 $\gamma$。给出该壁后，$A,B$ 条件独立。两处固定的相对间隙及全表比较给非负核 $k,l$ 一致有界，满足
$$
             p_a(z)=\int k_w(a)l_w(z)\,\gamma(dw),\qquad
         k_w=\frac{d\mathcal L(A\mid Y=w)}{d\nu},\quad
         l_w=\frac{d\mathcal L(B\mid Y=w)}{d\mu}.
                                                                    \tag{6}
$$
最小格宽时可扩大固定常数。以 $L^1(\mu)$ 计算
$$
             E[W\mid B=z]
                 =\int p_a(z)(f_a(z)-E_{\mu_a}f_a)\,\nu(da).
$$
先将 $E_{\mu_a} f_a$ 换为 $E_\mu f_a$，由 (5) 首行、$\int p_a d\mu=1$ 和 (3)，误差至多 $C D_B$。余下按 (6) 为
$$
        \int l_w(z)(G_w(z)-E_\mu G_w)\,\gamma(dw),
             \qquad G_w(z)=\int k_w(a) f_a(z)\,\nu(da).
$$
$G_w$ 仍递增。取 $F_w=\operatorname{sgn}(G_w-E_\mu G_w)$，也是递增且有界。故
$$
 \begin{aligned}
    \|G_w-E_\mu G_w\|_{L^1(\mu)}
       &=\int k_w(a)\operatorname{Cov}_\mu(f_a,F_w)\,\nu(da)\\
       &\le C\int\operatorname{Cov}_{\mu_a}(f_a,F_w+H)\,\nu(da)
        \le C' D_B .
 \end{aligned}
$$
第二步先用 (5) 次行，再用每份条件协方差非负及 $k_w$ 有界。$l_w$ 统一有界，积分即得 (2)。这避免了对给定不同 $a$ 的各自最优符号作一次求和。若原格 $B$ 可数无限，有限穷尽和条件鞅收敛给相同结果。

## 到实际切线

取 $m=2n$，按[递增外测试 (7)](first.md)及其记号，$D_B$ 对每个 $n$ 至多
$$
                      C\big(\kappa E[u\Xi_n]+\|e\|_2\big).
$$
该页上盖对所有原格有界递增 $Z$ 一致，容许其中的测试依赖 $u,n$ 和给定的核 $k_w$。因此先在原格应用 (2)，再以其强图恢复列 $u_n$ 传到真面。此时只用固定的有号有界连续体磁柱与面柱作外测试，无需传递 $G_w$ 或它的符号。强片迹投影给 $u_n-E[u_n\mid A]$ 的二次极限。取固定 $L>L_0$ 留一份几何余量，再按长度换元得 (1)。最后以同界连续柱逼近外域上的一般有界测试，使用一次对偶即证。
