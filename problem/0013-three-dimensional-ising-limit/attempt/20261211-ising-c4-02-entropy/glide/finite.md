# 每个有限竖线位置的比较维数

Lacia，`ising-02`。沿用[回归负部及参照公式 (1)–(6)](average.md)的题定临界自由态及候选输入，另用[一次等号](../../20261211-conformal-locality/escape/length/upper.md#一处等号)的结论。下述根在 $s=0$ 即为[中点回归](../../20261211-conformal-locality/escape/length/README.md)的根。本页取整个 $0\le s<\infty$。

## 核与结果

设 $P_s=P_X(1,1/2+is)$，$F_D(v)=e^{2Dv}K_X(e^v)$，置
$$
 \begin{gathered}
    \omega(v)=\frac{e^v\mathbf1_{v<0}}{2\pi\sqrt{1-e^{2v}}}
                       \quad\text{按负半轴上的密度作零延拓},\qquad
    L(t)=\tfrac12\log(1+4t^2),\\
    \chi_s(v)=\mathbf1_{v<0}\int_{-\infty}^v\omega(q)dq
                   +4\int_0^s\frac{s-t}{1+4t^2}\omega(v-L(t))dt,\\
    \Psi_s(D,X)=\int_\mathbb R\chi_s(v) F_D'(v)dv .
 \end{gathered}                                                      \tag{1}
$$
$\Psi_s$ 关于 $D>1/2$ 严格递增，有唯一根 $D_s(X)$。在根处令 $B_s(X)=\partial_D\Psi_s(D_s(X),X)$。则 $D_s,B_s$ 对固定 $s$ 连续，$D_s$ 沿伸缩可微，而且有不依赖 $s$ 的 $c,C>0$ 使
$$
   1/2<D_s(X)\le C,qquad B_s(X)\ge c(1+s).
$$
对每枚非固定切线，
$$
          \boxed{\quad P_s(X)/B_s(X)>\dot D_s(X).\quad}             \tag{2}
$$
因而若 C 失败，取[回归负部稿](average.md)的同一测度 $m$，则
$$
        \boxed{\qquad
             \int P_s(X)/B_s(X)\,dm(X)>0
                      \qquad(0\le s<\infty).
                    \qquad}                                       \tag{3}
$$
正无穷暂允许，负部一定可积。至少在靠近中点的一段，正部也可积，见[实线段上盖](real.md)。任何一个有限 $s$ 上的反向平均均足够排除非固定切线。

## 证明

将[参照公式 (5)](average.md#有限竖线的参照)的 $u$ 换为 $e^{2q}$，得到密度 $\omega(q)$，总质量 $1/4$。对首行用 $F_D'(0)-F_D'(q)=\int_q^0 F_D''(v)dv$，故
$$
      E_D(X,s)=\int_\mathbb R\chi_s(v) F_D''(v)dv,
                       \qquad P_s+E_D(X,s)\ge0 .                  \tag{4}
$$
对每个固定 $s$，右侧等式和不等式对全部 $D>1/2$ 仍成立。确实参照公式中只用到 $u\downarrow0$ 有 $2\beta-2D<1$，正端长度至多 $L(s)$。单幂验证可取 $0<\eta<\min(1/4,D-1/2)$。[全角矩阵稿](../ray/matrix.md#参照热波)的 $j_{\nu+1}$ 估计同样适用于任意 $\nu=D-1/2>0$。

若 (4) 取等，则[参照热波](../ray/matrix.md#参照热波)的 $W_z$ 在 $z=(1/2+is)/(4l)$ 或其共轭的几乎处处 $l>0$ 上为零。向量值函数 $W_z$ 在 $\Re z>0$ 全纯，由[负部稿](average.md#有限竖线的参照)中 $G_{z,T}$ 的局部二次上盖和投影有界性。因此对全部实正 $z$ 也为零。由[一次等号](../../20261211-conformal-locality/escape/length/upper.md#一处等号)及[纯幂选择](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)得整场固定。对非固定切线，(4) 在每个 $D,s$ 都严格。

关键为 $\chi_s$ 在负半轴严格递增，在 $0<v<L(s)$ 严格递减。前者因 $\omega$ 在其负半轴递增。后者用
$$
    u=\sqrt{(1+4t^2)e^{-2v}-1},\qquad
    t(v,u)=\tfrac12\sqrt{e^{2v}(1+u^2)-1}
$$
改写为
$$
   \chi_s(v)=\frac1{2\pi}
      \int_0^{\sqrt{(1+4s^2)e^{-2v}-1}}
               \left(\frac{s}{t(v,u)}-1\right)\frac{du}{1+u^2}.
$$
被积式正且严格递减，上端点也递减。核在负无穷端为 $O_s(e^v)$，零点两侧至多 $O_s(1+|\log|v||)$，最后一项可在原积分的 $t$ 近零处估计 $(4t^2+1-e^{2v})^{-1/2}$ 得出。分两侧分部积分，
$$
     \partial_D \Psi_s(D,X)
            =-2\int_{v\ne0} v\chi_s'(v) F_D(v)dv>0 .
$$
这里 $v\chi_s(v)\to0$ 于原点，$F_D(v)$ 在负端为 $O(e^{(2\beta-2D)|v|})$，指数 $2\beta-2D<1$。负半轴取 $-2<v<-1$，$\chi_s'$ 由首项和第二项的 $0<t<1/2$ 给出 $c(1+s)$ 的下界，后者仅在 $s\ge1$ 时使用。

在 $D=1/2$，$F_D$ 是质量 Laplace 积分且严格递减，故 $\Psi_s<0$。$D$ 充分大时，由 $Q_X'=\partial_v\log K_X(e^v)$ 一致有界，$F_D'$ 处处正。由此有唯一根和 $D_s$ 的上界。刚才导数下界用在根处即得 $B_s\ge c(1+s)$。连续性和关于流的求导由同样的两个端点上盖得到。由 $F_{D,\sigma_x X}(v)=F_{D,X}(v+x)/F_{D,X}(x)$，在根处
$$
                   B_s\dot D_s=-E_{D_s}(X,s).
$$
结合 (4) 即得 (2)。

## 施加回归平衡

固定 $s$，先证 $\dot D_s$ 可积。由[负部稿的有限表控制 (3)](average.md#有限表控制)，取其 $H,\theta$。在 $H$ 充分小时，$D_*=-Q_X'(0)/2$ 落在 $(1/2,3/4)$ 的固定紧段内，且
$$
        |\Psi_s(D_*,X)|\le C_s H(X),\qquad
        |D_s-D_*|\le C_s H(X).
$$
首式将 $F'_{D_*}=F_{D_*}(Q_X'-Q_X'(0))$ 代回 (1)，负端 $e^v$ 可付滑动幂和 (3) 的小指数。第二式用导数的统一下界。故在 (4) 使用负部稿末节估计得 $|E_{D_s}(X,s)|\le C_s H^\theta$。在其余区域只用 $D_s$ 的上下界，$E_{D_s}$ 对 $X$ 一致有界，该区 $m$ 测度有限。由此 $\dot D_s$ 可积且有界，按[回归平衡 (6)–(7)](../balance/return.md#正性和较弱的端点条件)得其积分为零。负部由 (2) 控制，即得 (3)。

## 无穷竖线的核验

对 $v\ne0$，
$$
  \frac{\chi_s(v)}s\ \longrightarrow
   \chi_\infty(v)=\frac{\operatorname{arctanh}(e^{-|v|})}{\pi}.
$$
确实第二项除 $s$ 后单调趋于 $4\int_0^\infty \omega(v-L(t))dt/(1+4t^2)$。置 $x=2t$，再对 $v>0$ 用 $x=\sqrt{e^{2v}-1}\cosh u$，对 $v<0$ 用 $x=\sqrt{1-e^{2v}}\sinh u$，最后令 $y=\tanh u$ 即得。对 $D\in(1/2,3/4)$，负部稿 (5) 中的绝对收敛上盖允许求极限。两次分部积分，$\chi_\infty'(v)=-1/(2\pi\sinh v)$，在零处先合并两侧并减去常数，得
$$
      \lim_{s\to\infty}\frac{E_D(X,s)}s
           =\int_0^\infty\frac{\cosh v}{2\pi\sinh^2v}
                     [F_D(v)+F_D(-v)-2]dv .
$$
按 $\log t\le t-1$，(4) 下界的此极限不强于[相对熵稿 (1)](entropy.md)，后者还多一非负熵项。本页的用途是有限 $s$ 可直接取严格符号，不必送 $s$ 到无穷。
