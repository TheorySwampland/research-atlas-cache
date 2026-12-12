# 任意有号实角上的最佳磁化导数

Lacia，ising-01。新候选。有限零场铁磁图部分使用 09 端[实部最小值 (1)][minimum]及其增键算子，给任意有号虚角的精确常数。它包含[正方向的负值斜率 (1)](negative.md)，并给出有号相位序的两端可分别放宽的范围。上游未作全链核验。

## 圆周函数

令 $x_*\in(\pi/2,3\pi/4)$ 为 $\eta(x)=-\sin(2x)/(2x)$ 在 $x>0$ 的最大点，$\gamma=\eta(x_*)=-\cos(2x_*)$，$b=\pi-x_*$。设 $A$ 以 $\pi$ 为周期，在一周期内为
$$
          A(s)=\begin{cases}
                  \sin(2s)/2,&0\le s\le b,\\
                  \gamma(\pi-s),& b\le s\le\pi .
                \end{cases}                                      \tag{1}
$$
两支在 $b$ 相切。$A$ 在 $[0,\pi]$ 非负、凹，两端为零。特别地
$$
      A(s+t)\le A(s)+A(t),\qquad
      \tfrac12\sin(2s)\le A(s)\le s_++\gamma s_- ,
$$
其中 $s_-=\max(-s,0)$。次可加性在两角和超过 $\pi$ 时以 $\pi-s,\pi-t$ 应用反向区间的凹性。正弦的下盖来自 $\eta\le\gamma$。

给 $0<r\le1$，$T_r(s)=\arg(\cos s+i r\sin s)$ 从零连续提升。则
$$
                      T'_r(s) A(s)\ge A(T_r(s)).                  \tag{2}
$$
这里撇表示对角度求导。确实在 $0<s<\pi/2$ 上，$T_r(s)\le s$，且
$T'_r(s)=\sin(2T_r(s))/\sin(2s)$。$A(s)/\sin(2s)$ 在该段非减，在 $s\ge b$ 时等于 $\gamma/(2\eta(\pi-s))$。在 $\pi/2<s<\pi$ 时，$T_r(s)=\pi-T_r(\pi-s)$，故只需 $T'_r(t)t\ge T_r(t)$ 于 $0<t<\pi/2$，由该区间凸性成立。

## 有正实场时的相位

有限正键连通二体铁磁图，$Z$ 可取未归一配分，$h\ge0$ 非零，$w$ 任意实表。写
$$
      \Phi(h,w)=\arg Z(h+iw),\qquad
       x_j+i y_j=\partial_{h_j}\log Z(h+iw).
$$
配分非零且 $x_j>0$，见[实部下界][minimum]。相位从 $w=0$ 提升；因 $A$ 周期只需局部分支。对任意 $a_j\ge A(w_j)$ 有
$$
             \boxed{\qquad
                  D_w\Phi[a]=\sum_j a_j x_j\ge A(\Phi).
                    \qquad}                                      \tag{3}
$$
对不连通图可令各分量实场均非零，分量相加用 (1) 的次可加性。下文在站数上归纳，同站数再按正实场站数归纳。单站时 $\Phi=T_{\tanh h}(w)$，由 (2) 即得。

令一站 $j$ 被钉正。相位为 $w_j$ 加上余图的相位，余图邻站实场加上与 $j$ 的接键。每个剩余分量有正实场，故 (3) 由归纳和次可加性成立。当实场仅在 $j$ 非零，给定 $\sigma_j=+1$ 后的配分记作 $Z_+$，此处先去掉 $e^{h_j}$，保留 $e^{iw_j}$。给定负号所得对应配分恰为 $\overline{Z_+}$。因此 $\Phi=T_{\tanh h_j}(\arg Z_+)$ 模 $2\pi$，由钉正结论及 (2) 得 (3)。

## 恰两站正场

记这两站为 $j,k$，置 $u=\tanh h_j,\ v=\tanh h_k$。将配分除以两枚实双曲余弦及固定正因子，写成
$$
     x+i y=M+uv P+i(u H_j+v H_k),
$$
$M,P,H_j,H_k$ 均为 $w$ 的实函数。先固定 $c=uv\in(0,1)$。则 $x$ 及 $D_w x[a]$ 不变，$y$ 和
$$
                 L=x D_w y[a]-y D_w x[a]
$$
都是 $(u,v)$ 的线性函数。对于固定 $x$ 定义
$$
      U_x(y)=(x^2+y^2)A(\arg(x+i y)),\qquad U_0(0)=0 .
$$
这是 $y$ 的凸函数，且 $U_x(0)=0$。当 $x=0$，为 $A(\pi/2)y^2$。当 $x>0$，在相位模 $\pi$ 属于 $[0,b]$ 的段上为 $xy$。在其余光滑段，二阶导数为
$$
                      2\gamma\left(\pi-s-\frac{xy}{x^2+y^2}\right),
                     \qquad s=\arg(x+i y)\bmod\pi\in[0,\pi),
$$
非负，因为 $s\ge b$ 时 $\pi-s\ge \sin(2s)/2$。在相切点导数相同，在 $y=0$ 处导数由 $-\gamma x$ 跳至 $x$。$x<0$ 时同时换掉 $x,y$ 的符号即可。

$(u,v)$ 可写成 $(1,c),(c,1),(0,0)$ 的凸组合。前两个权为 $(u-cv)/(1-c^2),(v-cu)/(1-c^2)$，非负且和为 $(u+v)/(1+c)\le1$。这里 $(0,0)$ 只作保持 $x$ 固定的线性插值，不当作一组新的实场。两端 $(1,c),(c,1)$ 是钉正情形，故有 $L\ge U_x(y)$。第三点两边都是零。由凸性中间也有 $L\ge U_x(y)$，即 (3)。

## 三站以上的增键极值

固定 $w$、$a$ 和正实场站集 $I$，$|I|\ge3$。允许 $I$ 内每一对的键从原值增大，也允许 $I$ 中实场在正半轴上任选。设
$$
                 D=\sum a_j x_j-A(\Phi)
$$
在某处严格负。其任一固定负的闭下水平集都避开各个实场为零、实场无穷、可变键无穷的边界。为核对此事，沿逼近边界的任意序列取各参量在闭扩展半轴上的极限，将配分除以各实场及各键指数的正乘积。所得有限个构型的权重逐项有极限，相位和对 $w$ 的导数仍按同一归一计算。

* 无限键合并相连的各站，角度和 $a$ 分别相加，仍满足 (1) 的要求。无限实场钉正所在组。只要有钉正或剩下一枚正实场，极限配分非零，由小图、钉正或同图更小实场支撑的归纳假设得结论。
* 若所有实场都趋零，极限配分实。非零时由 $A(\Phi)\to0$ 及 $\sum a_j x_j\ge0$ 即得。若极限配分为零，在合并后的正键连通图，$w$ 处零面的各角偏导同号且非零，见[实根严格法向][tube]。原图上每一站的偏导极限是对应合并站的偏导乘同一正因子。必有至少一个 $a_j>0$，否则各 $w_j\in\pi\mathbb Z$ 而配分不可能为零。在上述归一中记配分为 $X+iY$，$\epsilon=\sum h_j$。由翻号及有限和，$|Y|\asymp\epsilon$，$D_w X[a]$ 远离零且与 $Y$ 异号，$D_wY[a]=O(\epsilon)$。具体地 $Y=-\sum h_j\partial_{w_j}X|_{h=0}+O(\epsilon^2)$，归一因子变化至多 $1+O(\epsilon)$。所以 $\sum a_j x_j\gtrsim |Y|/(X^2+Y^2)$，而 $A(\Phi)\lesssim |Y|/\sqrt{X^2+Y^2}$。这也排除了负下水平集。

在这样的负下水平集内 $\Phi$ 远离 $\pi\mathbb Z$，$x_j$ 有共同有限上盖。取 $\psi(h)=\exp(K\sum_{j\in I}h_j^2)$，$K$ 足够大。对充分小 $\epsilon>0$，$D-\epsilon\psi$ 在此紧集内有最小点，且不在选定的负水平边界上，选该水平为初始负值的一半即可。最小点的实场可向两侧取微分，键至少可增加。

若有 $y_j=0$ 在 $I$ 内，取 $V=e_j$。否则在 $I$ 内取两枚 $y_j,y_k$ 同号的站，选欧氏单位向量 $V$ 只支在这两站，$V_j>0,V_k<0$，且 $V\cdot y=0$。第一种情形也有 $V\cdot y=0$。令
$$
       \mathscr P= - V_jV_k\partial_{J_{jk}}+
                             \tfrac12 \partial_{V,h}^2 ,
$$
单站时去掉第一项。$V$ 在求导时固定。写 $m=x+i y$。逐项微分未归一配分，以 $\sigma_j^2=1$ 得
$$
 \mathscr P\log Z=\tfrac12-\tfrac12(V\cdot m)^2,\qquad
 \mathscr P\Phi=-(V\cdot x)(V\cdot y).
$$
记 $X_V=V\cdot x$。在所选点，
$$
 \mathscr P D
     =-X_V\,D_w(V\cdot y)[a]
     =-X_V\,\partial_{V,h}\!\sum a_jx_j
     =-X_V\,\partial_{V,h}D .                                     \tag{4}
$$
中间用全纯导数，末步用 $\partial_{V,h}\Phi=V\cdot y=0$。即使 $\Phi$ 在相切分支点，$A$ 在此可微且 $A(\Phi)$ 沿 $V$ 的二阶展开只需 $A'$，因为相位的一阶项为零。故 (4) 仍成立。

最小点给 $(\mathscr P+X_V\partial_{V,h})(D-\epsilon\psi)\ge0$。然而由 (4) 和
$$
       (\mathscr P+X_V\partial_{V,h})\psi/\psi
          =K+2K^2(V\cdot h)^2+2K X_V(V\cdot h)
          \ge K-X_V^2/2>0
$$
得到矛盾。归纳完成。

## 远端与有号窗

取有限图一枚磁标 $o$，在 $h=se_o$ 代入 (3)，送 $s\downarrow0$。令 $J_o(w)=E[\sigma_o\sin(\sigma(w))]/M(w)$，$M(w)\ne0$。相位模 $\pi$ 为 $\arctan(\tanh s\,J_o(w))$。故
$$
     D J_o(w)[a]\ge \max(J_o(w),-\gamma J_o(w)).
$$
再对 $-w$ 用同一式。由 $a_i=A(w_i)\le(w_i)_++\gamma(w_i)_-$ 及单向导数非负，乘任意非负标权、求和，可得任意正磁化探测的
$$
 \boxed{\qquad
       J(u-v)\le D J(u-v)[u+\gamma v]\qquad (u,v\ge0).
       \qquad}                                                    \tag{5}
$$
实际切线的固定光滑紧支体窗及其远端磁荷 $J$ 也有 (5)。对非根点，按[远端磁泛函传递][charge]用正的远探针倍数代替标，先送自由耗尽，再送格距与远端；固定支撑的导数只多一个读数，Wick 与局部泛函界仍适用。

把 $u,v$ 同时翻换再读 (5)，得
$$
       D J(u-v)[\gamma u+v]\ge-J(u-v).
$$
特别地 $u=0$ 给[负值稿 (1)](negative.md)的第一行。常数 $\gamma$ 已由该稿单站取到。下面的有号比较因而允许两类方向以不同速度改变。

[minimum]: ../../20261211-ising-c4-09/coefficient/minimum.md
[tube]: ../angle/tube.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md

## 两个参数的不同放宽速度

设 $\alpha,\beta\ge0$，$\gamma\alpha\le\beta,\ \gamma\beta\le\alpha$。在同一场上，取 $u_t=e^{\alpha t}u,\ v_t=e^{-\beta t}v$，则
$$
   \frac d{dt} J(u_t-v_t)\ \ge\
      \max\{\alpha J(u_t-v_t),-\beta J(u_t-v_t)\} .
$$
只在非根点用 (5) 及其交换式。沿 $0\le t\le1$ 输入逐点非减。两端计数相等时无极点，分别乘积分因子即有[相位稿 (2)](phase.md)。因此 $(e^\beta,e^\alpha)$ 对同一场总有完整连续相位序。再按[外推稿末节](extrapolate.md)的复合，得到
$$
      \boxed{\qquad
      (p,q)\text{ 有连续相位序}
           \quad\Longrightarrow\quad
       (p e^\beta,q e^\alpha)\text{ 有连续相位序}.
       \qquad}                                                    \tag{6}
$$
这里 $p,q$ 有限，$\alpha=\beta$ 时即为[相位稿 (5)](phase.md)。图上一阶速度范围不能扩大，分别取单站正窗在 $x_*$ 和反向窗在 $-x_*$ 即可检验。有限倍率的端点常数可能比积分的指数值更好。
