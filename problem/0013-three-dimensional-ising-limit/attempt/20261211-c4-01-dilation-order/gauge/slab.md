# 正实磁荷在一条轴上的精确上下速度

本端 ising-c4-01。候选。取任一实际三维临界磁切线 $X$，允许任意正常数单位。使用 t13s [磁响应 (1)–(5)][charge]和 t13t [镜像拉开的两域证明][open]。只要求膨胀轴上的各纤维分别偶、在正半轴非增，无需其它两轴对称，也无需三维联合水平集凸。上盖用截平纤维上的每一枚新增剂量作锚点。

## 结论

设 $u=x_j$，$x'$ 为另两坐标。$f(x',u)$ 是上述非负非零 Schwartz 窗。令 $Q(f)=\mathcal L_X(e^{X(f)})/E e^{X(f)}$，$\mathcal L_X(X(g))=\int g$，非紧支窗以[远端稿 (5)–(6)][remote]的截断定义。在本页只用其函数值与普通窗导数，不需不变测度。给定 $\lambda\ge1$，置
$$
     f_\lambda(x',u)=\lambda^{-1} f(x',u/\lambda),\qquad
     S(f)=Q(f)-DQ(f)[f],\qquad
     D_j(f)=-DQ(f)[\partial_j(u f)] .
$$
则有
$$
  \boxed{\qquad
             Q(f)\le Q(f_\lambda)\le\lambda Q(f/\lambda),
             \qquad
             0\le D_j(f)\le S(f),\qquad S(f)>0 .
      \qquad}                                                       \tag{1}
$$
两端点式与各窗微分式相互推出。$D_j$ 是保质量轴膨胀下 $Q$ 的对数尺度导数，未对 $Q$ 本身取对数。三轴有同样对称性时，各项相加给
$$
         0\le -DQ(f)[\operatorname{div}(xf)]\le 3 S(f).
$$
两种速度都在[镜面稿 (7)–(11)][mirror]相应首根速度的同一宽度区间内，尚未给出它们的互相次序。

## 两类正性

写 $s_h(x)$ 为 $DQ(h)$ 的密度。对非负实窗 $h$，
$$
         0\le s_h\le1,\qquad
         s_{h_2}\le s_{h_1}\quad(0\le h_1\le h_2).
                                                                    \tag{2}
$$
第一式按[磁荷稿 (4)][charge]。第二式来自 GHS 对有非负场的任一两点截断关联逐站单调，先取一条远腿再除以零场远端二点，传递到切线。在固定有界区域内，这也适用于有界可测非负密度。用二点局部可积和 $L^1$ 到指数矩的截断逼近即可，任取同一有界包络下几乎处处收敛的逼近，阶关系可用共同正磨光保持。非紧支 Schwartz 情形由截断。沿正射线 $q(t)=Q(tf)$，(2) 给凹性，$q(0)=0$，$q'(0)=\int f$。其三次系数严格负。紧支正子窗用[条带稿 (3)][strip]。从子窗加到全窗时，$t\int f-Q(tf)$ 由 (2) 非减，因此三次损失不减。故 $q(1)-q'(1)>0$。

另一类正性为
$$
      \text{若 $h$ 逐轴纤维偶且非增，则 $s_h$ 逐该轴纤维偶且非减。} \tag{3}
$$
给出镜上证明。在原格取一枚坐标站镜，正侧指含中心的那一侧。若镜像对的剂量满足 $h_p\ge h_{\theta p}\ge0$，则双域表示中等号域的磁源为 $h_p+h_{\theta p}$，反号域的磁源为 $h_p-h_{\theta p}$。镜上剂量非负。给定反号域 $D$，两域独立。其域权满足 FKG 格条件，按[镜像拉开稿][open]的 GKS 增域论证，两域的对数配分各自超模，取补也保持超模。令 $T_p=(\sigma_p-\sigma_{\theta p})/2$。对于任一镜上远站 $y$，$E_h[T_p\mid D]$ 随 $D$ 增大非减，$E_h[\sigma_y\mid D]$ 非增。前者在 $p\notin D$ 为零，加入该点后非负，随后由非负场 GKS。后者只看等号域，仍由非负场 GKS。于是
$$
                  \operatorname{Cov}_h(T_p,\sigma_y)\le0 .         \tag{4}
$$
自由耗尽后令 $y$ 沿镜面趋于无穷，得到 $s_h(p)\le s_h(\theta p)$ 的原格形式，归一远端分母相同。对于纤维偶且非增的窗，取经过 $u=a>0$ 的镜，$u<a$ 一侧恰有剂量较大。先取镜位置与格点对齐的逼近，再将 (4) 对非负小窗求和，使用[磁荷稿 (3)][charge]与局部解析性传递。即知连续场在每一固定反射下的几乎处处比较。对 $a$ 再用 Fubini，等价于沿几乎每条纤维在几乎每对 $0<u<v$ 上有 $s_h(u)\le s_h(v)$，可选单调版本。偶性由中心反射。此处只用站镜，极限前可选任意一列 $a_R\to a$ 的对齐站镜，固定源仍取以原点为中心的格采样。

按 (3)，分部积分立即给
$$
                  D_j(f)=\int u f\,\partial_j s_f\ge0 ,
$$
其中右端按纤维 Stieltjes 测度理解。也可直接把保质量膨胀后的读数对尺度求导。故 (1) 的左边成立。

## 截平平板给上盖

先设 $f$ 光滑紧支。取
$$
    h_a(x',u)= f(x',\max(a,|u|)),\qquad
    b_a(x',u)= -\partial_j f(x',a)\,\mathbf1_{\{|u|<a\}},
                         \qquad a\ge0 .
$$
从 $a=+\infty$ 向零铺源，$-\partial_a h_a=b_a\ge0$。由链式法则
$$
                         Q(f)=\int_0^\infty DQ(h_a)[b_a]\,da .
                                                                    \tag{5}
$$
在 $L^\infty$ 一致上盖的紧支区域，此路径在二点范数下绝对连续，除边界零测集外普通差商趋于所写导数。由 Wick 和[磁荷稿 (3)][charge]可将微分传进局部指数。也可用 $0\le DQ(h)[b]\le\int b$ 对正增量先作有限分割。

写 $H_{a,\lambda}(x',u)=h_a(x',u/\lambda)$，$f^\lambda(x',u)= f(x',u/\lambda)$，这里保留原密度。对 $b_a$ 支撑中的任一锚点 $x=(x',v)$，置 $x^\lambda=(x',\lambda v)$。对每个增量 $z=(z',w)$ 都有
$$
      H_{a,\lambda}(x^\lambda+z)
           =f(x'+z',\max(a,|v+w/\lambda|))
            \ \ge\ h_a(x+z),                                     \tag{6}
$$
因为 $|v|\le a$，$v+w/\lambda$ 在 $v$ 与 $v+w$ 的线段上。用 (2) 和平移不变性得 $s_{H_{a,\lambda}}(x^\lambda)\le s_{h_a}(x)$，对几乎每个锚点成立。严格地，对两侧读一个以锚点为中心的同形光滑非负概率小窗。比较源时整体平移到共同锚点，(6) 使比较对每一个锚点均成立。再用 Lebesgue 微分定理，固定可逆线性换元保持零测集。

对 $f^\lambda$ 应用 (5)，将新增平板上的 $u$ 换成 $\lambda v$。于是
$$
           \lambda^{-1}Q(f^\lambda)
                =\int_0^\infty\!\int b_a(x)
                       s_{H_{a,\lambda}}(x^\lambda)\,d^3x\,da
                  \le Q(f) .                                      \tag{7}
$$
代 $f/\lambda$ 即得 (1) 上盖。也可以在 $\lambda=1$ 对 (7) 求右导数得 $Q(f)+DQ(f)[u\partial_j f]\ge0$，恰为 $S-D_j\ge0$。反过来在任一起点重用微分式，沿两条膨胀曲线积分即得有限倍率。Schwartz 窗用沿轴偶且非增的紧支截断，再在横向另截断，所有需要的函数值和导数按[远端稿][remote]逼近。

## 两项余量

对光滑紧支窗还可以把上盖的余量写成只含正二次配对的积分。记 $R_h=-D^2 Q(h)$，对两个非负方向 $R_h$ 非负。令 $G_a=-\partial_j h_a$。于是
$$
 \begin{aligned}
         S(f)&=\int_0^\infty R_{h_a}[b_a,h_a]\,da ,\\
         S(f)-D_j(f)
              &=\int_0^\infty\!\iint b_a(x)(z_j-x_j)G_a(z)
                                      R_{h_a}(x,z)\,d^3x\,d^3z\,da .
 \end{aligned}                                                       \tag{8}
$$
第一式对 $Q(h_a)-DQ(h_a)[h_a]$ 沿 (5) 的路径微分。第二式在 (6) 的共同锚点坐标下微分，源导数为 $(z_j-x_j)G_a(z)$。它非负，因为 $|x_j|\le a$，有贡献的 $z$ 处 $|z_j|\ge a$，$G_a(z)$ 与 $z_j$ 同号。

说明第二行的点核。局部固定有界剂量下，$R_h$ 是一份局部可积核。展开二阶导数，带两枚点腿的项按[磁荷稿 (3)][charge]可在同一盒用有界边际权代表，但单独的有界权不足以直接给出逐点上盖。可先把磁荷取成有缓冲的外壳代表，因其在更远磁腿的配对上定义，[开壳条件独立][markov]让其在全部内读数的配对中只需读外壳。对指数作 Taylor 展开，将所有互异磁腿换到各自的小壳，绝对值由 $C^n\prod d_i^{-\beta}$ 控制。按[磁阶稿的计数][forest]在所有变量积分，固定两条额外的标记腿只多固定多项式，得到局部绝对收敛的核展开。对 $h$ 一致有界、支撑在共同有界盒的情形，所有这些绝对值有共同可积核上盖，且对 $h$ 的一致范数变化满足同样的 Lipschitz 上盖。

也可完全避开随锚点改变的零测集。在 (7) 中先固定 $a$，对 $s_{H_{a,\lambda}}(x^\lambda)$ 的源和读出位置分别作差。源的差商在局部 $L^1$ 收敛到 $-R_{h_a}[\cdot,z_j G_a]$ 的密度，因为 $H_{a,\lambda}$ 的差商有界且几乎处处收敛，使用上述可积核上盖及沿线段积分即可。读出位置的差分用平移恒等式
$$
                  \partial_j s_{h_a}=R_{h_a}[\cdot,G_a] .
$$
它在分布意义成立，对源的平移作同样的差商即可，故这一弱导数局部可积。于是 $s_{h_a}(x^\lambda)$ 的差商在局部 $L^1$ 收敛到 $x_j\partial_j s_{h_a}(x)$，可先光滑逼近，再沿纤维积分。源的差商再与 $x\mapsto x^\lambda$ 复合也不改变其 $L^1$ 极限。将两项乘有界的 $b_a(x)$ 积分，因 $a$ 在固定紧区间内且上盖一致，得到 (8) 第二行。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[open]: ../../20261211-conformal-locality/choice/magnetic/opening.md
[remote]: remote.md
[markov]: ../../20261211-tangent-uniqueness/box/markov.md
[forest]: forest.md
[mirror]: ../motion/mirror.md
[strip]: strip.md
