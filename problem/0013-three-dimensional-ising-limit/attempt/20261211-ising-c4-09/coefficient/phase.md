# 任意相移下的相位增量与最大根间距

有限连通铁磁二体 Ising 图，严格正键定义连通。实场 $h\ge0$ 非零，实向量 $y$ 任意。由 [Lee–Yang 输入](../tube.md#有限图输入)，$Z(h+\mathrm i y)\ne0$。定义
$$
      \phi_h(y)=\arg Z(h+\mathrm i y),\qquad \phi_h(0)=0 ,
$$
取连续提升。它奇且沿非负方向非减，因为 $\Re a_j(h+\mathrm i y)\ge0$，$a_j=\partial_j\log Z$。任取 $v\ge0$，若 $c=\phi_h(v)<\pi/2$，则
$$
 \boxed{\quad
         W(h,u):=\tfrac12\big[\phi_h(v+u)+\phi_h(v-u)\big]
                       \ge \phi_h(v)
                     \qquad(u\text{ 任意实向量}).\quad}             \tag{1}
$$
这是对[实背景相位中点上界](../tube.md)交换实、虚方向后的下界。两条证明各自只在参考相位小于 $\pi/2$ 处断言。对 $u$ 没有小量、符号和首根限制。

在 $h$ 沿一站趋零的极限，(1) 将给出零场任意虚相移后沿正窗方向的最大相邻根间距上界，见末节。

## 有限图准备

固定 $v$ 每站严格正，最后再逼近。若 $\phi_h(v)<\pi/2$，在图上接一枚无虚场的自由鬼站，键向量为 $h$。其特征函数沿 $sv$ 正比于 $\Re Z(h+\mathrm i s v)$。因为相位沿 $s$ 非减，$0\le s\le1$ 上该值严格正。删去鬼站得 $v\in\mathcal D_G$，即原图也在首根前。于是
$$
      \partial_{h_j}\phi_h(v)=\Im a_j(h+\mathrm i v)>0              \tag{2}
$$
由 [正虚场 (5)](../tube.md#删站后由相位得到无零域)。固定 $v$ 后，$W$ 对 $u$ 的每个坐标以 $\pi$ 为周期，因为提升相位平移 $\pi e_j$ 所加的常数在两端抵消。

按站数归纳，再按 $h$ 的严格正坐标数归纳。以下只用更小图的 (1) 及本图实场支撑更小时的 (1)。

## 条件角与单个实增量

对每站 $l$ 令 $D=G-l$，$J_l$ 为其接向余图的键。定义零场分解
$$
 \begin{aligned}
  M(y)&=E_0\cos(y\cdot\sigma)=A_l(y)\cos\theta_l(y),\\
  H_l(y)&=E_0[\sigma_l\sin(y\cdot\sigma)]=A_l(y)\sin\theta_l(y),\\
  A_l(y)&=|Z_D(J_l+\mathrm i y')|/Z_D(J_l)>0,\qquad
  \theta_l(y)=y_l+\phi^D_{J_l}(y').
 \end{aligned}                                                     \tag{3}
$$
撇号表示去掉 $l$。各余分量都接触 $l$，故条件配分从不为零。$\theta_l$ 沿 $v$ 严格增加，且由 $v\in\mathcal D_G$ 得 $0<\theta_l(v)<\pi/2$。小图归纳在 $D$ 的每个分量适用，因为相位非负，和小于 $\pi/2$。因此
$$
                  \theta_l(u+v)-\theta_l(u-v)\ge2\theta_l(v).      \tag{4}
$$
余图为空时直接相等。

若 $h$ 只有 $h_l>0$，设 $s=\tanh h_l$，$g_s(\alpha)$ 为 $\cos\alpha+\mathrm i s\sin\alpha$ 的提升辐角，在零处取零。由 (3)，$\phi_h(y)=g_s(\theta_l(y))$。$g_s'$ 为正、偶、$\pi$ 周期，在 $[0,\pi/2]$ 非减，因为它等于 $s/(\cos^2\alpha+s^2\sin^2\alpha)$。长度 $2\theta_l(v)\le\pi$ 的区间上的积分在中心为零时最小。这可将此导数按离 $\pi\mathbb Z$ 的距离分层，或直接微分滑动积分。由 (4) 与 $g_s$ 非减得 (1)。此步也包括单站图。

## 增键与边界

设 $h_j,h_k>0$，$j\ne k$，其余实场固定。使键 $J_{jk}=t$ 从原值 $t_0$ 增大，可从零开始。在增键图中仍保持
$$
                             \phi_h(v)=c .
$$
以 $T_*$ 为 $v$ 首次离开原图首根前区域的键强，允许为无穷。固定 $t<T_*$，若 $h_j,h_k$ 有一个降到零，则实场支撑归纳给 $W\ge c$。全实场同时为零与 $c>0$ 矛盾。

当 $h_j$ 大时，将其改为 $+\infty$。对任意 $y$，相位与钉正后的 $y_j+\phi_{h'+J_j}^D(y')$ 相差至多 $\arcsin e^{-2h_j}$，因为两条件项中第二项与第一项的模比至多 $e^{-2h_j}$，由 Lee–Yang 的单站系数比较。提升可沿 $s y$ 验证。误差与键强和相位无关。对参考 $v$，钉正后相位不超过 $c+\arcsin e^{-2h_j}<\pi/2$，故小图归纳给
$$
                      W(h,u)\ge c-2\arcsin e^{-2h_j}.              \tag{5}
$$
$k$ 同理。

若 $T_*=\infty$，极限图将 $j,k$ 合并，虚场、实场均按对应坐标相加。归一配分和各固定阶导数局部一致收敛。若极限仍在首根前，且 $h_j,h_k$ 留在固定有界区间，满足相位约束的极限实场不可能全零，故极限配分在所有虚相位上不为零。由相位连续提升和小图归纳，$W$ 的上列极限均至少 $c$。其余情形是终点首根碰撞，既含有限 $T_*$ 也含 $T_*=\infty$ 时的合并图碰撞。

## 碰撞端的相位

写 $m=M_t(v)\to0$，$p_l=H_{l,*}(v)>0$，星号为终点图，$M_t,H_{l,t}$ 沿用 (3)。由 (3)，在每站参考角 $\theta_{l,t}(v)\to\pi/2$，条件模趋于正值，合并时任一原坐标的导数等于合并坐标的导数。于是
$$
   \delta_{l,t}:=\pi/2-\theta_{l,t}(v)=m/p_l+o(m).
$$
由 (2) 的实场单调和单站公式
$$
           c\ge\phi_{h_l e_l}(v)=
                    \arctan\!\left(\tanh h_l\,H_{l,t}(v)/m\right)
$$
可知 $h_l=O(m)$。抽取任一列，利用周期性取 $u$ 有界且收敛到 $u_*$，再设 $h_l/m\to b_l\ge0$。在零实部展开至一次得
$$
                          \sum_l b_l p_l=\tan c=:Q>0.              \tag{6}
$$

记 $y_\pm=u\pm v$，终点记 $y_\pm^*=u_*\pm v$。考察终点实函数 $s\mapsto M_*(u_*+s v)$，$-1\le s\le1$。由 (3) 它各根单纯，因为 $\theta_{l,*}$ 沿 $v$ 严格增加，导数至少为 $v_l>0$。合并图按合并坐标理解。若开区间内有根，则
$$
              \liminf\,[\phi_h(y_+)-\phi_h(y_-)]\ge\pi .
$$
确实围住一枚根取小闭区间，两端终点配分实且异号，沿列两端相位差模 $2\pi$ 趋于 $\pi$，相位又单调。故这一情形已有 (1) 所需末端下界。

其余情形开区间无根。(4) 在终点给每个 $l$ 的角增量至少 $\pi$，故两个端点都必须为根，角增量恰为 $\pi$。以 $\varepsilon=\pm1$ 表终点开区间中 $M_*$ 的符号。于是存在 $p_l^\pm>0$ 使
$$
                  \varepsilon H_{l,*}(y_\pm^*)=\pm p_l^\pm .
$$
两组法向成比例。事实上 (4) 对所有 $u$ 都成立，终点在 $u_*$ 取等，故
$$
 \nabla\theta_{l,*}(y_+^*)=\nabla\theta_{l,*}(y_-^*),
                  \qquad p^+ /p_l^+ = p^- /p_l^- .                \tag{7}
$$
第二式从 (3) 在根处微分得到。条件角在终点的局部光滑性直接由 $M+\mathrm i H_l$ 非零。合并端可把合并图拉回原坐标，角从零提升后与极限一致。

设 $d_\pm=\varepsilon M_t(y_\pm)\to0$。由 (4)、(3) 在两端写余角，得到
$$
  \arctan\!\left(\frac{d_+}{\varepsilon H_{l,t}(y_+)}\right)
  +\arctan\!\left(\frac{d_-}{-\varepsilon H_{l,t}(y_-)}\right)
                       \le 2\delta_{l,t}.                          \tag{8}
$$
两余角允许负值。为核对提升，终点上 $\theta_l(y_+^*)=n_l\pi+\pi/2$ 与 $\theta_l(y_-^*)=n_l\pi-\pi/2$，近旁分别减去和加上 (8) 中的小角，$(-1)^{n_l}=\varepsilon$。

在两个实际端点上，
$$
       \varepsilon Z_t(h+\mathrm i y_\pm)
               = d_\pm \ \pm\mathrm i m B_\pm+o(m),\qquad
          B_\pm=\sum_l b_l p_l^\pm>0 .                             \tag{9}
$$
故两端相位差沿列的下极限至少为两枚 $\operatorname{arccot}(d_\pm/(mB_\pm))$ 之和的下极限，余切反函数取 $(0,\pi)$。具体地，在充分晚的每一步，上端在开上半平面，下端在开下半平面。两主辐角之差在 $(0,2\pi)$，提升差非负，故至少等于主辐角差。(9) 的 $o(m)$ 使每枚辐角误差为 $o(1)$。

若 $d_+/m$ 或 $d_-/m$ 趋于负无穷，辐角和下极限至少为 $\pi$。若一项趋正无穷，另一项由 (8) 必趋负无穷。余下只须沿子列设 $d_\pm/m\to D_\pm$ 有限。由 (8)
$$
                 D_+/p_l^+ + D_-/p_l^- \le 2/p_l .
$$
根据 (7) 有 $p_l^+/B_+=p_l^-/B_-=:\alpha_l$。于是
$$
          D_+/B_+ + D_-/B_-\le 2\alpha_l/p_l .
$$
乘 $b_l p_l$ 求和，因 $\sum b_l\alpha_l=1$ 和 (6)，得到左边至多 $2/Q$。任意实数 $x+y\le2/Q$ 都满足
$$
               \operatorname{arccot} x+\operatorname{arccot} y
                        \ge 2\operatorname{arccot}(1/Q)=2c.
$$
若 $x+y\le0$，和至少为 $\pi$。若和固定且为正，由直接微分知在相等时取最小值。用 $x=D_+/B_+$，$y=D_-/B_-$ 得证。故一切碰撞端序列都有 $\liminf W\ge c$。

## 极大值

反设初始点有 $c-W>0$。取 $R$ 大，依 (5) 把 $h_j,h_k$ 限于 $[0,R]$，使上边界的缺口至多为初始正缺口的四分之一。由末端论证，选有限 $T<T_*$ 使 $t=T$ 上的缺口同样足够小。优化域为该紧盒内的等相位截面和整个 $u$ 环面。等相位截面不会接触全零实场，故实际配分也不消失。

按 [切向二阶公式](../tube.md#切向二阶公式)，令 $x_l(y)=\Re a_l(h+\mathrm i y)$，$z_l(y)=\Im a_l(h+\mathrm i y)$，
$$
      r=z_k(v)/z_j(v)>0,\qquad
      L=\tfrac12(r\partial_{jj}-2\partial_{jk}+r^{-1}\partial_{kk}).
$$
导数只取实场变量，$r$ 在当前点固定。记 $P=\phi_h(v)$，则 $(\partial_t+L)P=0$。在 $W$ 关于 $u$ 的极小点，$x_l(v+u)=x_l(v-u)$。因此按该稿 (10) 对两端求和，
$$
        (\partial_t+L)W=d\cdot\nabla W,\quad
        d\cdot\nabla P=0,\qquad
        d=(x_k-r x_j,x_j-r^{-1}x_k),
$$
$x$ 取两端共同值。梯度只用 $j,k$ 两个实场坐标。

在所取紧集上 $r$ 正且有界离零，$d$ 有界。选 $K$ 大使 $\psi=e^{K h_j}$ 有 $L\psi-d\cdot\nabla\psi>0$。取充分小 $\epsilon>0$，$U=-W$，在约束 $P=c$ 下取 $U+\epsilon\psi$ 的最大点。由边界估计，只可能碰到 $t=t_0$ 这一面。$L$ 的方向切于截面，故存在乘子 $\lambda$ 使
$$
    \nabla(U+\epsilon\psi)=\lambda\nabla P,\quad
      L(U+\epsilon\psi)\le\lambda LP,\quad
          \partial_t U-\lambda\partial_t P\le0 .
$$
最后一项借 (2) 用隐函数定理向右改变 $t$。但由前式
$$
 \partial_t U-\lambda\partial_t P
       =d\cdot\nabla U-LU+\lambda LP
       \ge\epsilon(L\psi-d\cdot\nabla\psi)>0 .
$$
矛盾。完成归纳。$v$ 的零坐标由严格正逼近处理。

## 最大根间距

对连通有限图、$v\ge0$ 非零，设 $r$ 为 $M(t v)$ 第一正根。对任意实向量 $u$，
$$
                 M(u+t v)=0
                    \quad\text{在 }[-r,r]\text{ 至少有一根}.       \tag{10}
$$
先令 $v$ 每站严格正。固定任意 $l$，对 $0<s<r$ 用小图的 (1) 推出 (4)，把 $v$ 换成 $s v$。送 $s\uparrow r$，$\theta_l(rv)=\pi/2$，故区间内条件角增量至少 $\pi$，由 (3) 即得。一般 $v$ 取严格正近似，首根由实根性与整函数收敛连续，区间内根取子列。若图不连通，选给出最早根的一枚分量即可。因此实根表任意相邻间距不超过 $2r$，中央间距在 $u=0$ 时达到。

对题定无限自由态及任意实际切线上的实 Schwartz 窗 $u$ 和非零非负 Schwartz 窗 $v$，只要 $M(tv)$ 有有限首根，就能由有限图近似传递 (10)。近似根的极限落在闭区间内，相移后的特征函数若恒零，存在根的说法仍成立。对实际切线采用 [严格 Rayleigh](../../20261211-tangent-uniqueness/field/rayleigh.md) 可排除恒零并保证各根简单。此时各固定排名的相邻间距均受控，尚未得到各排名的角前缀和比较。
