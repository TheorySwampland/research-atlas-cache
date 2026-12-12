# 只新钉一个指定格站的单向判据

Lacia，ising-05。采用[分离全正钉 (2)–(5)](pin.md)、[原矩逐槽 (1)–(2)](bare.md)、[近点校正的原矩上盖](order.md)和 07[消慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)所涉候选输入。下文不需要临界指数已有极限，也不需源随强度的单调比。本页的单向估计仍待证。

## 同一次原格加钉

取任意 $0<c<1/8$，令
$$
       D=\{q\in\mathbb R^2: |q|>1-c,\quad\angle(q,e_1)<c\}
                                             \setminus\{e_1\}.
$$
取 $g=g_R=(E\sigma_0\sigma_{R e_1})^{1/2}$，$b_R=R e_1$，$T_q=(\sigma_{q+e_3}-\sigma_{q-e_3})/2$。对任意有限格面集合 $P$ 写 $Y_P=\prod_{q\in P}(1+\sigma_q)$，$F(P)=\{\sigma_P=+\}$，定义
$$
 \begin{gathered}
    N_R(P)=\sum_{q\in P}|q|^2 E[T_0T_q Y_{P\setminus\{q\}}],
        \qquad L_R(P)=E[\sigma_0 Y_P],\\
    J_R(P)=\frac{N_R(P)}{L_R(P)}
           =\frac{\sum_{q\in P}|q|^2
                         E[T_0 T_q{\bf1}_{F(P\setminus\{q\})}]}
                    {2 E[\sigma_0{\bf1}_{F(P)}]} .
 \end{gathered}
$$
第一处 $N_R$ 为读数，枚数直接写作 $\lfloor1/g\rfloor$。$P=P_R$ 取恰有 $\lfloor1/g\rfloor$ 枚格面站，$P/R$ 留在 $D$ 的某个固定紧子集，点间距至少 $\epsilon R\sqrt g$，紧集和 $\epsilon>0$ 可依赖序列。

完整 Comparator C 等价于
$$
       \boxed{\quad
       \limsup_{R\to\infty}
            \frac{J_R(P\cup\{b_R\})-J_R(P)}{g_R}\le0
                             \quad\text{对每列这样的 }P .
               \quad}                                              \tag{1}
$$
也可将此式改为下极限非负。若 C 失败，则这两个方向各有一份严格违反的图样，允许不同生成列。这里只用原格零场有限事件，新站固定在第一轴上。旧钉全部与新站方向接近，允许比新站远任意固定倍数。

## 两个正增量

写 $\Delta$ 为加钉后的值减去原值，令 $b=b_R$。有
$$
 \begin{aligned}
      \Delta L_R&=E[\sigma_0\sigma_b Y_P],\\
      \Delta N_R&=|b|^2 E[T_0T_b Y_P]
         +\sum_{q\in P}|q|^2 E[T_0T_q\sigma_b Y_{P\setminus\{q\}}].
 \end{aligned}                                                       \tag{2}
$$
两式中所有项都非负，由 GKS 和镜根删除。第二行第一项来自新根，不能漏去它。

令 $X$ 为一条实际切线，按单位距离二点为一，在真面上记
$$
 \begin{gathered}
   M(f)=E e^{\xi(f)},\qquad
   L(f)=M(f)m_f(0),\qquad
   N(f)=M(f)v_f(0),\qquad
   J(f)=N(f)/L(f),\\
   v_f(0)=\int |q|^2 f(q) K_f(0,q)\,d^2q.
 \end{gathered}
$$
$K_f$ 是法向混合二点，$\partial_a$ 指源的变分密度。沿实现 $X$ 且 $g\sum_{q\in P}\delta_{q/R}\Rightarrow f\,d^2q$ 的列，$f$ 是有界概率密度。由[单钉展开](pin.md#分离的全正钉点给正源)，
$$
 \begin{aligned}
        (N_R,L_R)/g&\to(N,L)(f),\\
        (\Delta N_R,\Delta L_R)/g^2
               &\to(\partial_{e_1} N,\partial_{e_1}L)(f),\\
        \Delta J_R/g&\to \partial_{e_1}J(f).
 \end{aligned}                                                       \tag{3}
$$
首行的 $N_R$ 直接省去根钉，故无需支付额外接触项。第二行在 (2) 中新增的一枚普通磁腿离原点及所有旧标签的缩放距离有共同正下界，分离格差和指数尾与单钉稿相同。新增根项只需在 $0,e_1$ 使用分离反号两腿。$\partial_{e_1} L=E[X(0)X(e_1)e^{\xi(f)}]$，第二行的两项恰为 $\partial_{e_1}N$ 中变分作用于显式源及指数的两份。$L(f)>0$，取商即得末式。

若 C 成立，逐槽式给 $N=2\Delta_X L$，变分系数亦然，故 (3) 末式为零，按紧性得 (1)。

## 去掉质量限制

反向假设有一个共同的 $\delta\in\{1,-1\}$，使 $\delta\partial_{e_1}J(f)\ge0$ 对全部实际切线和 $D$ 内的全部光滑概率密度成立。由 (1)、(3) 及[任意概率密度的实现](pin.md#每个光滑概率密度都能实现)，可取 $\delta=-1$，另一方向取 $\delta=1$。则该不等式亦适用于总质量在 $(0,1)$ 内的全部非负光滑紧支源。确实对 $a=e_1$，
$$
       m_f(0)\partial_a J(f)=
              |a|^2 K_f(0,a)+H_f(0,a)-J(f) E_f[X(0)X(a)] .         \tag{4}
$$
$H$ 为[未中心化响应](bare.md)。在 $D$ 内另选离原支撑和两端有正距的一点，用一枚趋窄的窗补足质量。$m,v$ 按[窄窗稿](opposite.md#加入窄窗后原有核的损失)不变至消失误差，$H$ 按[钉点稿 (5)](pin.md#将剩余质量集中在一枚小窗)同样成立。其余两项可在各自两腿的固定小壳上直接用相对混合，壳支撑同时避开旧窗及补量窗。由此得到结论。

现在允许原点旁的变分点 $a$ 为任意非零面点，要求源与 $a$ 的相对位置在上述锥内，即 $f$ 支撑中的 $q$ 满足
$$
             |q|>(1-c)|a|,\qquad \angle(q,a)<c,\qquad q\ne a .
                                                                    \tag{5}
$$
将 $a$ 变为 $e_1$，按[源换元](site.md#任意一处已足够)，变分只差正因子，源质量乘 $g_X(|a|)$。因此
$$
                      \delta\partial_a J(t f)\ge0                 \tag{6}
$$
对每个固定 $a$ 和满足 (5) 的窗，以及所有充分小的 $t>0$ 成立。允许上限依赖 $a$ 及窗。

## 一次项已定出二点

置 $\eta(r)=-rK'(r)/K(r)$，$K$ 是磁二点。由零源一次项，
$$
       \lim_{t\downarrow0} t\partial_a J(tf)
               =\frac{K(|a|)}{\int K(|q|)f(q)\,d^2q}
                \left[\eta(|a|)
                   -\frac{\int\eta(|q|)K(|q|)f(q)\,d^2q}
                                {\int K(|q|)f(q)\,d^2q}\right] .
$$
沿同射线在另一半径 $s$ 处压窄 $f$，只要 $s>(1-c)|a|$ 且 $s\ne |a|$，即得 $\delta[\eta(|a|)-\eta(s)]\ge0$。两半径充分接近时也能交换它们，故 $\eta$ 局部常数，从而在整个正轴等于同一 $\eta>0$。这一结论在每条切线上分别成立。

## 首个非零高阶不可能存在

令 $W=N-\eta L$。若它在当前切线上非零，取首个非零齐次阶 $n$，为奇数且 $n\ge3$。其多线性核与一次项记为
$$
     W_n(f)=\frac1{n!}\int
          (B_0-\eta)S_{n+1}(0,q_1,\ldots,q_n)
                                \prod_j f(q_j)\,d^2q_j,\qquad
                 L_1(f)=\int K(|q|)f(q)\,d^2q .
$$
$B_0$ 见[未中心化稿](bare.md)。分离点解析性及共面构形空间连通，保证可在 $e_1$ 附近的任意小开盘内取非负窗 $f$ 使 $W_n(f)\ne0$。否则在该盘内选互隔窗并极化，分离核先在开集为零，继而处处为零，Wick 及逐边积分上盖排除对角上的额外项。取盘足够小，使任何两枚不同点都满足 (5) 的严格半径及角度条件。

由 (6) 在 $t\downarrow0$ 的首项，
$$
         \delta\,[L_1(f)\partial_a W_n(f)-K(|a|)W_n(f)]\ge0 .
                                                                    \tag{7}
$$
为证，将 $\partial_a J=(L\partial_a W-W\partial_a L)/L^2$ 代入，取分子 $t^n$ 系数。对 $a$ 在盘内但落在源支撑上时，先挖掉 $a$ 的小邻域再恢复 (7)。固定 $a$ 的各变分系数由逐边及 Wick 控制，核至多含可积对角二点的配对乘积，故该恢复合法。无需使 (6) 中的强度上限对挖孔半径一致。现在用 $f(a)$ 积分 (7)，得
$$
                       \delta(n-1)L_1(f)W_n(f)\ge0 .                \tag{8}
$$

再让 $a=r e_1\to0$，固定原来的小盘。这些 $a$ 仍满足 (5)。有
$$
                       \frac{\partial_a W_n(f)}{K(r)}\to0 .         \tag{9}
$$
确实在 $S_{n+1}(0,a,Z)$ 中，两枚近点的原矩除以 $K(r)$ 趋于其余远标签的矩。$r^2 D_{0a}S_{n+1}$ 除以 $K(r)$ 同样趋于 $\eta S_{n-1}(Z)$，故这两项相消。证明只需两枚半径 $c' r$ 的互隔磁壳代表，导数的费用由 $r^2$ 支付，再作内外相对混合。其余每一份交叉项 $D_{0q}$ 按[逐边上盖 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)拿掉 $0,q$ 后只剩一枚近点，故积分有界。前两项在除以 $K(r)$ 后亦有与 $r$ 无关的可积 Wick 包络，因 $a$ 离远标签有固定正距。证 (9)。

把 (7) 除以 $K(r)$ 并取极限，得 $-\delta W_n(f)\ge0$，与 (8) 和 $W_n(f)\ne0$ 矛盾。故 $W=0$。按[逐槽及单面重建](pole-law.md#法向二阶与平面伸缩)，每条切线都有尺度律，再由 07 排慢漂移得 C。

**缺口。** 式 (2) 的正性保证 $N_R,L_R$ 对加钉各自不减。它没有比较 $\Delta N_R/\Delta L_R$ 与 $N_R/L_R$。后一个比较只需统一一个方向并允许 (1) 的渐近误差。
