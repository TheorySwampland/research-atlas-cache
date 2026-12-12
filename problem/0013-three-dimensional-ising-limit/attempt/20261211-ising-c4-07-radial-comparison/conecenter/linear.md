# 有限高度的逐点极限与角能量所测的分位速度

Lacia，ising-c4-07。采用[通量 (2)–(5)](stream.md)、[传播分位 (1)–(5)](speed.md)、[窄包 (4)–(5)](edge.md)的候选上游。除标准端的下盖外不使用逆序形状支撑。与中间高度不同，本页处理 $K_N^+/N$ 的线性尺度和实频率的任意固定正高度。$A,C$ 为角能量及联络型。仍以 $x=M^2/b>0$ 表物理比值。

## 结论

沿任意 $N\to\infty$ 有子列，存在 $\mathfrak S\times(0,1]$ 上正测度 $P_x$，其总量至多一。$r$ 表传播长度与最速长度之比。对 $F\in C(\mathfrak S)$ 及 $\Im z,\Im w>0$，
$$
 \boxed{\begin{split}
   &\langle m(Nx+z),\mathcal B_{Nx}(F)m(Nx+w)\rangle\\
   &\qquad\longrightarrow
       \int F(\sigma_{\log r}X,p)\,r^{-i(w-\bar z)}
                                    dP_x(X,p,r)
                        \qquad\text{局部一致于 }(x,z,w).
 \end{split}}                                                       \tag{1}
$$
$\mathfrak S$ 的 $p$ 指无量纲形状。$P_x$ 中的 $X$ 取物理中心。它出现在测试中的 $\log r$ 来自质量和真长度两种中心定位之差。右端对任一 $r=0$ 处消失的连续联合测试亦给关于 $x$ 的连续读数。按 $(X,p)$ 投影有
$$
       Q_x(\,\cdot\,\times[0,\infty))\le P_x(\,\cdot\,\times\{1\})
                                                                  \tag{2}
$$
于[任一中间尺度](order.md)同一子列上的极限，$Q_x$ 用右连续代表。这里 $P_x$ 在 $r=0$ 的缺量不带位置标签。

把 $P_x$ 的 $r$ 边际补足为零处可有原子的概率。按[传播分位](speed.md#结论)，它可取为 $R_x=p_x/x$ 的律，$p_x$ 是同一概率空间上的非负 $1$-Lipschitz 路径。对每个 $y>0$，下列两式沿相同子列在 $x>0$ 上局部弱星成立，
$$
 \boxed{\begin{aligned}
    \frac{A[m(Nx+iy)]}{(Nx)^2}
        &\longrightarrow
           \mathbf E\!\left[
               R_x^{2y}\big((1-R_x)^2+2 R_x(1-\partial_x p_x)\big)
                                    \right],\\
     \frac{C[m(Nx+iy)]}{Nx}
        &\longrightarrow
               \mathbf E\!\left[R_x^{2y}(R_x\partial_xp_x-1)\right].
 \end{aligned}}                                                     \tag{3}
$$
若另有[单原子排除 (1)](../commutator/exclude.md)给迹列无零长度，第一行在 $y=0$ 也成立，按 $R_x^0=1$。这时 $A$ 在边界的全部 $N^2$ 级能量等于两个非负项，第一项记录已落后的距离比，第二项记录即时速度差。没有把 $A$ 或 $C$ 当作物理质量的谱函数。

## 高度一以上的一致水平导数

先固定 $F\in\mathcal G$ 实。在 $t>0$ 及 $1\le y\le B$，
$$
       \left|\frac d{dt}
           \langle m(t+iy),\mathcal B_t(F)m(t+iy)\rangle\right|
                       \le C_{F,B}/t .                              \tag{4}
$$
只须取 $F=G^2$。由[通量 (4)](stream.md#高度一条带的通量)，将等式与 $a=m(t+is)$ 配对，乘回 $w=t+i(s+1)$ 后取实部，得到
$$
       (A+2t C+t^2)[a]\le C_B(1+t^2),\qquad
                    A[a]\le C'_B(1+t^2),\quad 0<s\le B+1 .
$$
第二式用联络的对角 Cauchy 上盖。此时 $t$ 可取全实轴。

暂将 $D=\mathcal B_{t_0}(F)$ 固定，取 $y>1$。令
$$
        H(\zeta)=\langle m(\bar\zeta+iy),D\,m(\zeta+iy)\rangle,
                      \qquad |\Im\zeta|\le1 .
$$
上边界把 (4) 所引递推用于 $a=m(t+i(y-1))$。该递推除以 $w=t+iy$ 后，右侧配对的虚部为
$\Im[(w+9/(4w))H(t+i)]$。左侧用[通量 (2)–(3)](stream.md#乘子图)，有上盖
$$
        C_{F,B}\left(1+
         \frac{A[a]+1}{1+t^2}+\frac{\sqrt{A[a]}}{1+|t|}\right).
$$
其中联络的虚部只用一次中心导数。于是 $|\Im H(t+i)|\le C_{F,B}/(1+|t|)$，常数与 $t_0$ 无关。

$H$ 在实轴实值，且在带上有界。将
$(\pi_{\rm c}/2)^2\operatorname{csch}^2(\pi_{\rm c}(\zeta-t_0)/2)H(\zeta)$ 沿条带矩形积分，竖边趋零，中央极点的留数为 $H'(t_0)$。故
$$
             H'(t_0)=\frac{\pi_{\rm c}}4
                 \int_{\mathbb R}
                     \operatorname{sech}^2
                         (\pi_{\rm c}(t-t_0)/2)\Im H(t+i)\,dt .
$$
右端至多 $C_{F,B}/(1+t_0)$。恢复中心乘子对 $t_0$ 的导数只多 $C_F/t_0$。由 $y\downarrow1$ 的内点连续性得 (4)。这也给出[03 实轴 Lipschitz 结论](../../20261211-ising-c4-03-even-channel/support/strip.md#一族半条带正性)之外的联合测量导数界。

## 两个固定频移的极限

先将 $x$ 限在正紧段。由 (4)，$z=w=iy,\ y\ge1$ 时，(1) 左侧对 $x$ 等度连续。若 $z=w=z_0$ 且 $\Im z_0\ge1$，将 $t$ 改为 $Nx+\Re z_0$ 并在中心乘子改回 $Nx$，同样成立。对其它内点由全纯唯一性给出等度连续性。具体若 $x_N-x_N'\to0$，两个 $x$ 处的核之差关于 $(\bar z,w)$ 局部一致有界，任何全纯聚点的对角在 $\Im z>1$ 为零，因而恒为零，且对所有内紧片一致。再用连续函数的一致逼近即可允许一般 $F$。

由此取子列，在紧片上对可数稠密表一致收敛再延拓。把 $z,w$ 一同加实数 $a$ 等于把 $x$ 改为 $x+a/N$，中心乘子误差趋零。极限核只依赖 $(w-\bar z)/(2i)$，且对 $F\ge0$ 仍为非负核。由[条件模谱的正核恢复](order.md#从正核恢复有限模谱)，有总量至多一的测度 $\widetilde P_x$，使 (1) 右侧先按 $F(X,p)$ 与该测度成立。具体将该稿的 Laplace 变量 $b$ 改为 $r=e^{-b/2}$。再作
$$
               P_x=((X,p,r)\mapsto(\sigma_{-\log r}X,p,r))_*
                                                      \widetilde P_x
$$
即得 (1)。任意连续联合测试若在 $r=0$ 消失，换回后仍有相同性质。它可由 $F(X,p)r^{2n}$、$n\ge1$ 的有限和一致逼近，故有关于 $x$ 的连续性。对 $F=1$ 取整数高度，由[传播分位 (1)](speed.md)的全部整数矩已辨认，先得几乎处处，再用两端连续性得到每个 $x$ 的半径律。

## 实际标签和跨尺度比较

取[窄包稿](edge.md#窄质量波)的 $W_T(v)$，$T=Nx$，$\epsilon=N^{-3/4}$，$l=T\epsilon$。沿上述子列，对每个 $x>0$，
$$
 \begin{split}
  &\big\langle W_T(v),\,K(X,\nu,\min(1,\Lambda/T))W_T(v)\big\rangle\\
  &\hspace{35mm}\longrightarrow\int K(X,p,r)\,dP_x(X,p,r)
 \end{split}                                                        \tag{5}
$$
对任意在 $r=0$ 消失的连续 $K$ 成立。具体先取
$K(X,p,r)=F(\sigma_{\log r}X,p)\,r^{2n}$。退回 (4) 所引窄包的原长度坐标，中心动作 $\sigma_{\log\Lambda}$ 恰抵消 $\beta(f_{-\log(T\Lambda)})$ 中的 $\log\Lambda$。这里 $\Lambda$ 已指放大前的真长度。截到一的误差趋零，因原波支在 $\Lambda\le e^\epsilon$。于是同[窄包 (5)](edge.md#从-mellin-包得到-3)只需取实高度 $n$。实频平移 $u/\epsilon$ 相对 $N$ 趋零，故由 (1) 的局部一致收敛直接读出 (5) 的所需值。联合测试按上一段一致逼近即可。特别 $P_x$ 有限部分的中心投影至多为 $\omega_v$，取逐渐趋一的半径截断即可。

若另有任一中间尺度 $\mathcal R_N$，用对应的 $\epsilon=(Nh)^{-1/2}$ 同时实行两次窄包论证。此选取满足 (5) 所用的 $N\epsilon\to\infty,\ N\epsilon^2\to0$。对非负连续 $F(X,p)$、$q>0$ 和整数 $n\ge1$，充分大时
$$
                    e^{-q r_{N,x}}\le\min(1,\Lambda/T)^{2n}
$$
在任一正紧 $x$ 段一致。用同一测量及 (5)、[窄包 (3)](edge.md#窄质量波)，先以 $x$ 紧支非负测试取极限，得
$$
        \int F(s)e^{-qb}\,dQ_x(s,b)
                 \le\int F(X,p) r^{2n}\,dP_x(X,p,r).
$$
右侧连续，左侧右连续，故所有 $x$ 成立。令 $q\downarrow0,\ n\to\infty$ 得 (2)。

## 由净通量恢复角型值

写 $d_y(x)=\mathbf E[R_x^{2y}]$，约定 $d_0=1$。在[通量 (5)](stream.md#高度一条带的通量)取 $F=1$，原变量 $t=Nx$。此时 $E_F=0$。对任一固定 $y>0$，有
$$
                 \frac1N J_1(Nx,y)\longrightarrow x d_{y+1}(x).
$$
确实在 $0\le s\le1$ 的积分内，两枚向量来自高度 $y+1\pm s$，(1) 的平移不变核只见平均高度 $y+1$。前因子除以 $N$ 趋于 $x$。于是 (5) 的导数在分布中取极限，给
$$
    \frac{A[m(Nx+iy)]}{(Nx)^2}
       \longrightarrow d_y-d_{y+1}
                     -\frac{x}{y+1}\partial_x d_{y+1} .            \tag{6}
$$
项 $(y+1)/(t^2+(y+1)^2)$ 中的分母已换成 $t^2$，误差趋零，因 (4) 前的粗界。整个左侧局部一致有界，故也是弱星极限。再在[通量 (4)](stream.md#高度一条带的通量)乘回 $w$，配对取实部，用 (1) 消去跨高度的槽，得到
$$
       \frac{C[m(Nx+iy)]}{Nx}
                \longrightarrow d_{y+1}-d_y+
                       \frac{x}{2(y+1)}\partial_x d_{y+1}.
$$
$d_{y+1}$ 在每个正紧段 Lipschitz，因 $p_x$ 逐份有该上盖且 $2(y+1)>1$。对路径求导后用 Fubini 即得 (3)。

若无零长度，$\|m(t)\|=1$ 于实轴几乎处处。可先采用 [03 边值论证](../../20261211-ising-c4-03-even-channel/support/strip.md#取边值)得到 $\mathcal V_A$ 弱边值及实轴的型递推。为核验 $A$ 本身的极限，在高度趋零时对 (4) 所用递推乘回 $w$ 再配对，得
$$
   (A+2tC+t^2)[m(t+iy)]
       =(1+y)^2\|m(t+iy)\|^2
              +\Re\!\left[(w^2+9/4)
                       \langle m(t+iy),m(t+i(y+2))\rangle\right].
$$
右边由普通强边值趋于同一式在 $y=0$ 的值，该值由弱型递推再配对就是左侧的实轴值。虚部也给 $C$ 对角值的收敛，故 $A$ 对角值有同一结论。由局部一致粗界可先在固定 $N$ 时把通量等式传到 $y=0$。$J_1/N$ 的积分在此时仍可用 (1) 及支配收敛，内点只漏掉单个 $s=1$。于是 (6) 对 $y=0$ 仍成立，推出 (3) 的首行。此步未要求 (1) 自身在两槽一实一复时成立。

## 可直接检验的分支

若 $D(Nx)\to0$ 弱星，则 $d_1(x)=1$，每条子列的 (1) 均只见 $r=1$。所以所有固定正高度的模平方都局部一致趋一，且 (3) 第一行趋零，因其非负也是 $L^1_{\rm loc}$ 收敛。这里的 $D$ 是[单窗稿](../nulljump/window.md)所用的归一化损失。相反，在该稿 (9) 的 $D(Nx)\to d>0$ 分支，弱星可加强为局部一致，若另无零长度，则实边界 $A[m(Nx)]/(Nx)^2$ 的弱星极限恰为 $d$。这些结论没有排除该分支的实际存在。

## 满速部分的形状也有次序

对 $P_x$ 的满速部分记 $P_x^{\rm f}=P_x(\,\cdot\,\times\{1\})$。进一步有
$$
 \boxed{\quad
            P_{x_2}^{\rm f}\le P_{x_1}^{\rm f}
                             \qquad(0<x_1<x_2).
       \quad}                                                       \tag{7}
$$
仅从半径的分位比较只能得到总量的同一结论。本式保留整个联合标签。

在 (1) 依次取 $z=w=i j q x$，$j$ 为正整数，$q>0$。固定 $j$ 时局部一致收敛。再令 $j\to\infty$，右侧由支配收敛趋于 $P_x^{\rm f}(F)$，也在 $L^1_{\rm loc}(dx)$ 收敛。对可数稠密的 $q,F$ 及正紧段对角选择 $h_N=j_N$ 充分慢趋于无穷，使 $h_N/N\to0$，仍有同一 $L^1_{\rm loc}$ 极限。对这份 $h_N$ 应用[条件模谱 (1)–(2)](order.md#结论)。所得 $Q_x$ 几乎处处就是 $P_x^{\rm f}\otimes\delta_0$，所以在同一满测时刻集上有 (7)。

对所有 $x$ 的恢复要取**左**连续性。每份分位路径的 $x-p_x$ 连续、非负、非减，故 $\mathbf1_{\{p_x=x\}}$ 左连续。总量 $\|P_x^{\rm f}\|$ 也左连续。若 $0\le F\le1$ 连续，$P_x^{\rm f}(F)$ 是 $P_x(F r^{2n})$ 的递减极限，故上半连续。用 $1-F$ 的同一事实和总量的左连续性，得该读数左连续。由此 (7) 在所有时刻成立。

特别在 $D(Nx)\to0$ 弱星的任一子列极限中，$P_x$ 全支在 $r=1$，故 $P_x^{\rm f}$ 是与 $x$ 无关的同一联合概率。代回 (1)，所有固定上半平面频移都给同一个带标签的常值核。它的中心边际为 $\omega_v$，因为已有该上盖而两边总量相等。这个论证未要求整锥标准。不同子列之间仍可能给不同的形状律。
