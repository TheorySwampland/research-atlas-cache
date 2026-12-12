# 用同一镜面反号流比较膨胀和振幅

本端 ising-c4-01。候选，固定一条实际磁切线 $X$。用[全尺度二点与换算][basis]、[反号单流删除 (1)–(3)][delete]及[第一正根单纯性][first]。本页把镜上源扩展到整个体内的镜偶源。再用平移恒等式，把[三维两种速度][velocity]在同一枚对称窗上实现为同一个正测度的两个显式空间权。其比不含场的单位。没有使用尺度协变。

## 一条轴

取非零、非负的实 Schwartz 窗 $f$，对第 $j$ 个坐标 $u=x_j$ 为偶，并在 $u>0$ 时单调非增。横向变量合写 $x'$。令
$$
 \begin{aligned}
 U&=X(f),\quad M(z)=E e^{zU},\quad G=-\partial_j f,\\
 B(x)&=\int_0^u f(x',r)\,dr,\qquad L(x)=u f(x),\\
 W_j&=X(\partial_j L),\qquad
       w_j(x)=\frac{L(x)}{B(x)}\quad (u>0,\ B(x)>0) .
 \end{aligned}
$$
$G,B,L$ 都关于轴坐标翻号。在正侧 $G\ge0$、$0\le L\le B$，约定 $B=0$ 处比为零。沿此轴按 $e^t$ 膨胀、保持窗质量的读数写 $U_t$，则 $U'_0=-W_j$。对实 $C^2$ 函数 $\phi$，连同前两阶导数允许至多指数增长，置
$$
   {\cal A}\phi=E[U\phi'(U)],\qquad
   {\cal D}_j\phi=-\partial_t|_0 E\phi(U_t)=E[W_j\phi'(U)] .
$$

**共同正测度。** 存在 $(x,s)\in\{x_j>0\}\times\mathbb R$ 上质量为 $E U^2$ 的有限正测度 $\Pi_j$，在 $s$ 上对称，使
$$
  \boxed{\qquad
    {\cal A}\phi=\int\phi''(s)\,d\Pi_j,\qquad
    {\cal D}_j\phi=\int w_j(x)\phi''(s)\,d\Pi_j .
  \qquad}                                                         \tag{1}
$$
具体地，对任意有界可测 $a$ 及实轴上至多指数增长的连续 $\psi$，
$$
             \int a(x)\psi(s)\,d\Pi_j
               =E[X(B a^{\rm ev})X(G)\psi(U)] .                    \tag{2}
$$
右边用紧支截断后的配对极限定义，$a^{\rm ev}$ 是 $a$ 的镜偶延拓。特别是**不要求** $B$ 本身是 $X$ 的有限方差测试。对 $0\le a\le1$ 定义
$$
          T_a(z)=\int a(x)e^{z s}\,d\Pi_j,\qquad
                    R_a(v)=T_a(\sqrt v)/M(\sqrt v).
$$
还有以下性质。

* $0\le T_a(t)\le T_a(0) M(t)$ 对实 $t$ 成立。原矩逐阶有 $0\le T_a^{(2n)}(0)\le T_a(0) E U^{2n}$。
* $R_a$ 在 $v>0$ 完全单调，且 $R_a(-v)$ 在 $v=0$ 的 Taylor 系数全部非负。若 $y$ 是 $U$ 的第一正特征根，则
$$
            T_a(i t)\ge T_a(0) M(i t)\ge0,\qquad 0\le t\le y .     \tag{3}
$$
    以上均可同时用于 $a$ 和 $1-a$。故包括 $w_j$ 与 $1-w_j$。
* 对所有非零这种轴偶单调窗，首根倒数随此轴膨胀严格下降，且下降的对数速度严格小于一。严格性可另用 [09 端严格曲率 (1)][strict]。对严格正且在 $u>0$ 严格递减的窗，严格性不需该输入。精确式及证明见下文。

## 正性和删除

有限镜像对称自由盒，以格站镜面实现反射 $\theta$。开正侧写 $T_p=(\sigma_p-\sigma_{\theta p})/2$，$S_p=(\sigma_p+\sigma_{\theta p})/2$。若 $f_R$ 为任意镜偶的格窗，则
$$
 U_R=\sum_p f_R(p)\sigma_p=
        \sum_{p\text{ 在镜上}} f_R(p)\sigma_p+
                         2\sum_{p\text{ 在正侧}} f_R(p) S_p .
$$
设 $p,q$ 在开正侧。沿用[单流删除][delete]在反号域内抽一份 $pq$ 电流，记含两点的分量为 $K$。$p=q$ 时用含此点的真空分量。流内所有 $S_r$ 都为零，故在 $K\cup\theta K$ 上**源自动消失**。其余部分重新求和，恢复删除后的图 $D_K$。对任何实函数 $\psi$ 得
$$
          E[T_p T_q\psi(U_R)]
                    =\sum_K c_{pq}(K)\,E_{D_K}\psi(U_R),\qquad
          c_{pq}(K)\ge0,\quad\sum_K c_{pq}(K)=E T_pT_q .            \tag{4}
$$
删去的站在 $U_R$ 中取零。可先对指数应用删流分解，再由有限表唯一性得 (4)。流的权是零场权，与 $\psi$ 无关。更一般可用任意有限张镜偶窗的联合读数。格上两枚镜奇窗若在正侧皆非负，分别给出 $T_p,T_q$ 的正线性组合。

对非负 $f_R$，每个删图的零场偶矩都不超过原图相应矩，由 GKS。并且 $M_{D_K}(\sqrt v)/M_R(\sqrt v)$ 完全单调，在纯虚轴作对数比后的各 Taylor 系数非负，见[删除稿第二、三节][delete]。这只需被删处的场在删图中取零，允许原来在这些站上有非零源。于是 (4) 对每对奇窗给出上述矩和系数结论。传递时先固定紧支的首枚奇窗 $b\ge0$ 于正侧，第二枚用 $G$。用保持镜像关系的格站采样，先自由耗尽再取网格极限。Schwartz 尾及读数插入用二点和 Wick 界，指数函数在复紧集上可一致传递。对实 $v$ 的任意阶导数和零处 Taylor 系数只在分母非零的复邻域传递。因此到首根前 $R_a(-v)$ 用非负系数下盖，取端点极限给 (3)。

给定任意实奇窗 $b$，记 $b^\sharp$ 为正侧取绝对值再镜奇延拓。对 $\psi\ge0$，(4) 使 (2) 型配对的绝对值由 $b^\sharp$ 的配对上盖。特别对 $|\psi(s)|\le C e^{C|s|}$ 有
$$
  |E[X(b)X(G)\psi(U)]|
     \le 2 C M(C)\int |b(x)|\, |G(y)| K_0(x,y)\,dxdy ,             \tag{5}
$$
其中 $K_0$ 为整空间磁二点。此处 $b$ 先紧支，(5) 再容许取 $|b|\le B^\sharp$ 于正侧并按绝对值截断。事实上
$$
             |B(x)|\le C_N(1+|x'|)^{-N},\qquad
             \int |G(y)|K_0(x,y)\,dy
                        \le C(1+|x|)^{-2\alpha},
                         \quad \alpha>1/2 ,
$$
用[滑动幂][basis]的下指数及近对角可积性，所以 (5) 的积分有限。对紧支有界可测窗可先作连续逼近，二点给相应均方收敛。由 (4) 的正性可在 $(x,s)$ 上得到 (2) 的正测度。具体先对正侧的空间集合 $C$ 用 $b=B\mathbf1_C^{\rm ev}$ 及紧支截断，右边给正测度于 $s$。由 (5) 及单调收敛，空间边际为 $2B(x)\int G(y)K_0(x,y)\,dy$ 乘正侧体积，$C$ 上可数可加。对 $s$ 的有理端点半直线取相对此边际的密度，统一去掉零测集使之单调，取右连续版本即得联合测度。这里的 $\mathbf1_C^{\rm ev}$ 表正侧指示的镜偶延拓。

## 平移分部积分

对紧支或 Schwartz 实窗 $b$，把 $X(b)\phi'(X(f))$ 中两窗同时沿轴平移并微分。平稳性给
$$
                    E[X(\partial_j b)\phi'(U)]
                          =E[X(b)X(G)\phi''(U)] .                  \tag{6}
$$
取 $b=L$ 即得 (1) 第二式。取 $b=\chi(u/N) B$，$\chi$ 为光滑偶截断，等于一于单位区间。导数中第一项趋于 $f$，第二项 $N^{-1}\chi'(u/N)B$ 的均方读数趋零。确实其 $L^1$ 范数有界，上确界趋零，先在二点核上去掉大距离尾，再由近处可积性处理。右边由 (5) 传递。于是得到第一式，$\phi(s)=s^2/2$ 给质量。若只需 (1) 而不用 (5) 的绝对积分，取单调截断与 $\phi''\ge0$ 也可直接取极限。

式 (1) 的另一种读法是 $s$ 边际为 $E[U\mathbf1_{\{U>s\}}]\,ds$，$w_j$ 加权版为 $E[W_j\mathbf1_{\{U>s\}}]\,ds$，即[速度稿 (4)][velocity]。所以在每个实阈值上，后一项介于零和前一项之间。无原子时逐点成立，一般用右连续性。

## 首根和全部阶数

以 $F(f)=1/y$ 表首根倒数，$f_{j,t}$ 表推前窗。写 $a$ 作 $T_a$ 的下标，常数一简写为 $1$。由 (1)
$$
             T_1(i y)=-\frac1y\frac d{dr}M(i r)\Big|_{r=y}>0 .
$$
根从正值单纯穿过零，故严格。再隐微分得
$$
 \boxed{\quad
   -\partial_t|_0\log F(f_{j,t})
                 =\frac{T_{w_j}(i y)}{T_1(i y)}\in(0,1).
 \quad}                                                            \tag{7}
$$
事实上 $\int\cos(ys)\,\Pi_j(dx,ds)$ 由 (3) 测得对所有空间集合均非负，且由 $\Pi_j$ 的空间边际控制。若 $0<w_j<1$ 在 $B>0$ 的正侧几乎处处成立，直接得到严格性。对一般 $f$，选正侧一小球，上面 $f,G$ 及 $L,B-L$ 均有正下界。这样的点可从某条非零纤维上取严格下降且函数仍为正的内点。取支在该球及镜像的非零光滑镜奇窗 $q$，在正侧非负，同时小于 $G,L,B-L$。由 (4) 及 (3) 对两条奇腿的双线性正性，在根处 $T_{w_j}$ 与 $T_{1-w_j}$ 各自不小于
$$
                     E[X(q)^2\cos(yU)]>0 .
$$
最后一步用[严格曲率][strict]，方向相切由镜奇，$|q|\le C f$ 由选球。由此给 (7) 的一般情形。

对 $v>0$ 及非零非负 $f$ 亦有
$$
 \begin{aligned}
  -\frac1v\partial_t|_0\log E e^{\sqrt v U_t}&=R_{w_j}(v),\\
       \frac1{\sqrt v}\partial_z\log M(z)\big|_{z=\sqrt v}
                                      &= R_1(v).
 \end{aligned}                                                      \tag{8}
$$
两行及下减上的差都完全单调。故在每个 $n\ge1$，若 $C_{2n}$ 是 $U$ 的原偶矩或带交替符号的偶累积量 $(-1)^{n-1}\kappa_{2n}$，则
$$
               0\le-\partial_t|_0 C_{2n}(U_t)
                                     \le 2n\, C_{2n}(U) .           \tag{9}
$$
对原矩用 (1) 及正测度，对累积量用 (8) 在零处的交替系数。膨胀后的窗仍在同类，所有结论可从任意位置重新应用。没有把 (7) 推到每个后续排名。

## 三轴共用的空间权

若 $f$ 对每一坐标偶且在各正半轴单调非增，可对三条轴依次用 (7)–(9)。另有三轴合起来的版本。置
$$
       H(x)=\int_0^1 r^2 f(r x)\,dr,\qquad
       b_j(x)=x_j H(x),\qquad w(x)=f(x)/H(x)\in[0,3] .
$$
在 $H=0$ 处约为零。用 $b_j$ 替换 (2) 的 $B$ 构造正测度，再把三份相加记为 $\Pi$。于是若 $\mathcal D$ 表总膨胀，
$$
 \boxed{\qquad
    {\cal A}\phi=\int\phi''(s)\,d\Pi,\qquad
    {\cal D}\phi=\int w(x)\phi''(s)\,d\Pi .
 \qquad}                                                          \tag{10}
$$
理由是 $\sum_j\partial_j b_j=f$，$w b_j=x_j f$，且 $b_j=O((1+|x|)^{-2})$，足以在 (5) 中积分。先乘空间径向截断，导数落在截断上的误差有界于 $C N^{-3}$，支在 $N\le|x|\le 2N$，相应的均方读数趋零。三轴测度的 $x$ 统一在各自正侧记录，$j$ 可作为额外有限标记。这里 $\Pi$ 的质量为 $EU^2$，每一枚 $\Pi_j$ 各自也为 $EU^2$，两种构造选的首枚奇窗不同。

## 比较的缺口

对总膨胀，方差单位的首根倒数的对数导数为
$$
  \frac{\int w\,d\Pi}{\int d\Pi}-
        \frac{\int w(x)\cos(y s)\,d\Pi}{\int\cos(y s)\,d\Pi}.        \tag{11}
$$
两个比各自都是 $w$ 在正的空间概率分布下的平均。处处相等会给对称窗上的定常首根比，参见[同窗变号判据][sign]和[对称窗的远隔恢复][cone]。尚不知道两者之差是否对一族足以识别全律的测试有一致方向。余弦只在积掉 $s$ 后给非负测度，不能直接作联合概率换权。

[velocity]: velocity.md
[basis]: ../../20261211-tangent-uniqueness/REFERENCE.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[first]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[strict]: ../../20261211-ising-c4-09/coefficient/tangent.md
[sign]: ../gauge/sign.md
[cone]: ../gauge/cone.md
