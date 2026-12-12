# 实轴倾斜与逐分位的膨胀序

ising-c4-10 内部 tilt。取固定实际磁切线的平面迹 $X$ 与任意固定场单位。记 $M(g)=E e^{X(g)}$，$L(g)=\mathcal L_X(e^{X(g)})/M(g)$，$B,R$ 沿用[单面稿 (1)–(3)](../plane/charge.md)。上游候选输入有该稿的平面磁荷取极限、t13t 的[反号删除 (1)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)、[正实压强 (1)–(2)](../../20261211-conformal-locality/choice/magnetic/pressure.md)和[右半平面表示 (2)](../../20261211-conformal-locality/choice/magnetic/odd.md)。完全单调指 $(-1)^k F^{(k)}(v)\ge0$ 对全部 $v>0,k\ge0$。本稿不要求磁切线已有尺度律。

## 指数混合

对光滑紧支非负面窗 $f\ne0$ 记 $I=\int f$、$f_s(z)=e^{-2s}f(e^{-s}z)$ 和
$$
      Q_f(v)=\frac{L(\sqrt v f)}{\sqrt v},\qquad v>0 .
$$
存在严格正的光滑密度 $p_f$，质量 $I$，使
$$
 Q_f(v)=\int_0^\infty e^{-vu}p_f(u)\,du,\qquad
 p_f(u)=\sum_j a_j r_j e^{-r_j u},\quad
 a_j>0,\quad \sum_j a_j=I .                                      \tag{1}
$$
这里 $r_j>0$ 是 $M(it f)$ 的部分正零点的平方，只取实际极点，可不假设分母单根或首根的分子不相消。事实上右半平面表示的证明对这种面窗也成立。在有限格上先用 Lee–Yang 和右半平面磁化实部非负，再按单面稿的磁荷逼近传递。复紧集收敛由 Wick 和远端泛函对局部一次范数的有界性给出。实部非负的奇亚纯函数 $L(zf)$ 有表示
$$
       L(z f)=a_0 z+\sum_j a_j\frac{z}{1+z^2/r_j} .
$$
各权非负，原点斜率为 $I$，紧支给 $L(t f)$ 在 $t\in\mathbb R$ 有界，故 $a_0=0$。代入得 (1)。$r_j$ 一致离零是对这枚固定窗而言。正半轴紧区间上可任意次求导。

## 对实窗的变分

对任意实光滑紧支面窗 $h$，有有限有号测度 $\Gamma_f[h]$ 支在 $[0,\infty)$，在 $h\ge0$ 时非负，满足
$$
 D_f Q_f(v)[h]=D L(\sqrt v f)[h]
       =\int e^{-vu}d\Gamma_f[h](u),\qquad
 \Gamma_f[h]([0,\infty))=\int h,\qquad
 \|\Gamma_f[h]\|_{\rm TV}\le\int |h|.                               \tag{2}
$$
确实，原图上 $D L$ 用一枚远站与一枚受扰站的带场截断二点，乘正归一因子。删除稿 (2) 首行表明它对 $v$ 完全单调。有限正和及取极限保留所有有限差分符号，极限在实正轴解析，在零点连续，故由 Bernstein 表示得正测度及其总质量。这里 Bernstein 表示也可直接由有限图的指数删除表示和有界正测度在 $[0,\infty]$ 上的弱紧性推出，零点连续性排除无穷远质量。Laplace 变换唯一性给线性，取逼近 $|h|$ 的光滑非负上盖得总变差界。于是 $\Gamma_f$ 连续延拓到 $L^1$ 方向。

用 $Q_{cf}(v)=c Q_f(c^2 v)$ 及 (1)，
$$
 d\Gamma_f[f](u)=(-p_f(u)-2u p_f'(u))\,du .                       \tag{3}
$$
这是 $Q_f+2v Q_f'$ 的逆变换。积分分部时 $up_f(u)$ 在两端均趋零，由 (1) 的支配收敛即可，且 $\int_0^\infty u|p_f'|=I$。因此 $\sqrt u p_f(u)$ 非增。若 $h=0$ 几乎处处于 $\{f=0\}$，则 $\Gamma_f[h]$ 亦绝对连续。只需先取 $|h|\le C f$，再按 (2) 做 $L^1$ 逼近。特别地，$\dot f=-\operatorname{div}(zf)$ 满足这一条件。

## 伸缩和振幅

记 $P_f(u)=\int_0^u p_f(w)\,dw$，定义
$$
    b_f(u)=\Gamma_f[\dot f]([0,u]),\qquad
    d_f(u)=2u p_f(u).
$$
二者连续，且
$$
 \boxed{\quad b_f(u)\ge0,\qquad d_f(u)>0\qquad(0<u<\infty).\quad}     \tag{4}
$$
这两份密度直接读出两类响应。取 $G(d)=e^{\sqrt v\, d(f)}$，以 $d$ 表差场，
$$
 \frac{B(G)}{2v^{3/2}M(\sqrt v f)^2}
     =\frac{\partial_s|_0 Q_{f_s}(v)}{v}
     =\int_0^\infty e^{-vu}b_f(u)\,du,\qquad
 \frac{R(G)}{2v^{3/2}M(\sqrt v f)^2}
     =-2Q_f'(v)=\int_0^\infty e^{-vu}d_f(u)\,du .                  \tag{5}
$$
公式用单面稿 (3) 以及 (1)–(2)。第一式的 $1/v$ 对应取累积分布。非负性用下节证明第一项完全单调，Laplace 唯一性与连续性即给 (4)。两密度可积，质量分别为 $-\partial_s|_0 Q^{(3)}(f_s)/6$ 和 $Q^{(3)}(f)/3$，其中 $Q^{(3)}(f)=-D^3L(0)[f,f,f]$。该记号区别于 (1) 的 $Q_f(v)$。取 $v\downarrow0$ 及 $L$ 的 Taylor 级数即可核对。

## 第一项的完全单调性

先在有限图上说明，对同站集的有序非负键 $J\ge J'$，任何非负 $f$ 和站 $o$，函数
$$
        \frac{m_J(o;\sqrt v f)-m_{J'}(o;\sqrt v f)}{\sqrt v}
                                                                    \tag{6}
$$
完全单调。逐键积分 $\partial_{J_{ac}}m(o)=\partial_{h_o} E_h\sigma_a\sigma_c$，用删除稿 (2) 第二行，每一项除以 $\sqrt v$ 后是非负常数乘 $e^{-2A_K(\sqrt v f)}$ 与余图 $m(v';\sqrt v f)/\sqrt v$ 的积，两因子均完全单调。若直接删站且受删站上的 $f$ 为零并且 $o$ 保留，可以孤站补齐。

在[伸缩稿 (3)](../plane/opening.md)的两根删除中保留非负远窗，先用 $\sinh(\sqrt v\,d(f))$ 作奇测试。等价地用指数取奇部。固定 $z,w$ 后，第一项除去 $2 v^{3/2}M(\sqrt v f)^2$ 与远距二点归一之前，除非负空间权 $A(z,w) f(z)f(w)/2$ 外，按删图取平均的因子为
$$
  \frac{M_{J'}(\sqrt v f)}{M_J(\sqrt v f)}
       \frac{m_J(o;\sqrt v f)-m_{J'}(o;\sqrt v f)}{\sqrt v}.       \tag{7}
$$
这里用 $\Sigma,Z$ 在删图、完整图上独立，且 $E[(\Sigma(o)+Z(o))e^{\sqrt v (\Sigma-Z)(f)}]$ 等于两配分之积乘 $m_{J'}-m_J$。$m(o)$ 亦可包含原格场单位。由删除稿末节与 (6) 得 (7) 完全单调。所有权在固定网格及高度时与 $v$ 无关。

为说明极限次序，可先限 $|z-w|>\delta$，逐个固定 $v>0$，用伸缩稿的证明及完整图指数矩上盖传到格极限、两高度极限，随后令 $\delta\downarrow0$。指数测试的 Taylor 尾在固定远窗下按绝对窗的 Wick 指数上盖消失。碰撞带的控制仍用 $A\lesssim K$ 与固定远窗的一次插入。伸缩稿 (3) 的第二项在远窗送无穷远后为零，固定 $v$ 时原证明只需把有限阶矩上盖换成指数矩上盖。于是 (5) 首项满足所有完全单调有限差分，再用实轴解析性得到所需导数符号。整个论证无需单独构造连续删图，也没有对随 $v$ 变化的删图律取导数。

## 逐分位解释

若 $f_n\to f$、$h_n\to h$ 为共同紧支的光滑收敛，(2) 的测度弱收敛。先取非负方向，由 Laplace 收敛、零点总质量及紧化得到，任意方向用共同非负上盖拆分。结合 (3) 后的绝对连续性，在沿 $f_s$ 的光滑变化上，对每个 $u>0$，
$$
       \partial_s P_{f_s}(u)=b_{f_s}(u)\ge0 .                      \tag{8}
$$
具体地对 (2) 作 $s$ 积分，Laplace 唯一性先给测度的积分式。对区间 $[0,u]$ 取值时，$\Gamma_{f_s}[\dot f_s]$ 无原子。为避免有号弱收敛对区间指示的困难，拆为 $\dot f_s$ 的正负部，各自按 (2) 作 $L^1$ 逼近，保持弱收敛且极限均绝对连续，故分布函数连续依赖 $s$。这给 (8)。

对每个 $0<q<I$ 设 $P_{f_s}(u_s)=q$。由 (1) 的正密度，$u_s$ 唯一。局部 $u>0$ 时 $p_{f_s}(u)$ 联合连续，可由 (1) 中指数分布混合的弱收敛得到。具体地先在 $[0,\infty]$ 上抽取率 $r$ 的混合测度极限，用 $r/(r+v)$ 确定其唯一性，再对 $r e^{-r u}$ 积分。于是 $\partial_s\log u_s=-2 b_{f_s}(u_s)/d_{f_s}(u_s)$。常数 $\lambda$ 对所有正面窗及所有 $u$ 满足 $b_f(u)=\lambda d_f(u)$，当且仅当[单面稿](../plane/charge.md)中的 $B=\lambda R$。一向用 (5) 的 Laplace 唯一性，另一向先沿每条正射线展开指数系数，再以正组合极化，最后每个实窗写成两个非负窗之差。该稿遂给同一体切线的尺度律。

尚未由 (4) 证明各窗、各分位点的速度相等。
