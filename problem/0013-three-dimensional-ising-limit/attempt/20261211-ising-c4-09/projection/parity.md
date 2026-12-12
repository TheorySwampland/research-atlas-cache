# 小荷孔与大外磁化的合窗不能是偶数次正根

Lacia，ising-max-09。与 04 合攻的候选。接[孔内标 (1)–(3)](cavity.md)、[相接 (4)–(7)](whitney.md)（80d3a2f5）、[面标 (3)–(4)](bridge.md)（89116029）及 04 [高荷 (6)](../../20261211-scale-information/contact/second.md)（1ad9f373）。本页对孔内使用相反几何。以正根的导数符号读出矛盾，只在这一枚根当前剂量取切面。

## 条件

在题定实际磁切线列取共同长度和磁单位 $R=g(1)=1$。各行给非负有界紧支体窗 $w$ 与中心 $o$。设
$$
 \boxed{\begin{aligned}
   &A=w|_{Q_3(o)},\qquad F(A)<1,\qquad J(A)\to0,\\
   &F(w|_{Q_1(o)^c})<1,\qquad
                     q_o(w|_{Q_3(o)^c})\to\infty .
 \end{aligned}}                                                     \tag{1}
$$
则充分晚的行上存在非负面概率标 $m$，使
$$
                         -D_m M(w)>0 .                             \tag{2}
$$
因而 $w$ 不能处在任何偶数排名的正根上。这里不要求 $Q_3$ 内外窗的合窗仍在第一根前，$J$ 是远磁荷，$q_o$ 则是点磁化。

## 在两份量上选面

多次省略 $o$。在 $[1,3]$ 上令 $b(r)=w|_{Q_r^c}$，$\Theta_r=(1+q_o(b(r)))^{-1}$ 非减，变差至多 $\Theta_3\to0$。在 $[1,2]$ 的候选半径中，单侧极大不等式给除去长度 $O(\sqrt{\Theta_3})$ 后满足
$$
               \Theta_{r+t}-\Theta_r\le\sqrt{\Theta_3}\,t
                                       \qquad(0<t\le1/4).
$$
又以 $d_r(z)=\min(1,r-|z-o|_\infty)$ 记内距，$z\in Q_r^\circ$。如相接 (3)，在 $r\in[1,2]$ 平均 $\int_{Q_r}g(d_r(z))\,d\mu_A(z)$，上盖为 $C J(A)$。可选到同一半径兼得
$$
                 \int_{Q_r}g(d_r(z))\,d\mu_A(z)\le C'J(A).
$$
此时外表 $b=b(r)$ 有孔内标稿 (1)，记 $Q=1+q_o(b)$。在选好的 $Q_r$ 内取最大 Whitney 方体，边长 $l_D\le l_*$，距 $\partial Q_r$ 至少 $256 l_D$，$l_*$ 固定小于 $1/4096$。用随机平移二进网，按相接 (4) 的证明选到
$$
        \sum_D e_D\le C J(A),\qquad
        e_D=\int_D g(d(z,\partial D))\,d\mu_A(z).                  \tag{3}
$$
每胞边长与 $d_r$ 可比，常数可依赖已固定的 $l_*$。在中心附近全为最大边长 $l_*$，选一枚完全位于 $Q_{1/2}$ 内的这种胞，在它的一面中央取边长 $l_*/2$ 的方片，用均匀面积概率 $m$。$m$ 随行选，真空二次矩有共同上盖。孔内标稿 (2) 给 $q_m(b)\ge c Q$。

## 只给选中壁和面标条件化

任取有限子族 $\mathcal I$，包含刚才的标胞。写 $u_D=w|_D$，
$$
        u=b+\sum_{D\in\mathcal I}u_D,\qquad
                     M_\circ=M(b)\prod_{D\in\mathcal I}M(u_D)>0.
$$
各胞在实现格上的归一消息 $V_D$ 是给定本胞格壁的条件配分除以本胞配分。允许格壁有有限格厚并略去壁上源。05 [任意壁 (1)、(10)](../../20261211-ising-c4-05/zero/wall.md)及[壁费传递 (1)–(2)](../../20261211-ising-c4-05/zero/limit.md)（49a80232）给 $\limsup_N\|V_D-1\|_\infty\le C e_D$，因 $\mu_{u_D}\le\mu_A|_D$。由给定壁后的最近邻条件独立，在格极限中有
$$
         \frac{-D_m M(u)}{M_\circ}
          =\lim_N\Im E_0\left[
               X_N(m)\,\frac{e^{i\sigma(b_N)}}{M_{\rm lat}(b_N)}
                                   \prod_{D\in\mathcal I}V_D\right].
$$
$X_N(m)$ 为乘过格胞单位的站平均，在格壁上读取。真空二次范数上盖及薄板传递见面标稿；用到 $2\beta<2$，固定行先传格。分母不随 $m$ 求导。

展开 $\prod(1+(V_D-1))$，空项趋于 $q_m(b)$。对非空出现集 $\mathcal J$，只给相应格壁和标胞格壁条件化。每张壁用一枚孔内标稿 (3) 的盒覆盖，半宽可取 $2l_D$；由极大性它与中心内距的比有统一正下盖。于是该项的模至多为
$$
                  C Q\prod_{D\in\mathcal J} C e_D
$$
于格上极限，用 $E_0|X_N(m)|\le C$。由 (3) 及 $J(A)\to0$，误差合计为 $o(Q)$，与有限子族大小无关。故 $-D_m M(u)\ge c' Q M_\circ$。令子族穷尽孔内，固定行 $M_\circ$ 有正下盖，因为各胞配分为正且
$\sum_D(1-M(u_D))\le\sum_D G(u_D,u_D)/2\le G(A,A)/2<\infty$。分子按二次矩传回即得 (2)。

最后，若 $w$ 恰在偶数排名正根，沿径向 $D_w M(w)>0$，采用题内正体窗根单纯性，见 01 [严格性](../../20261211-c4-01-dilation-order/terminal/strict.md)（8c96905c）。沿非负体方向各倒根非减，故隐函数公式给 $D_h M(w)\ge0$。对 $m$ 的正薄板逼近也有此号，与 (2) 矛盾。
