# 将膨胀表的剂量减至任意小比例

在[单向有限常数](comparison.md)及其全部候选前件上，将充分条件再削弱。实场比较只需单侧，膨胀后的每站强度还可缩至原值的任意小比例。代价按**非对角二点能量**计，允许常数损失。未证明所需的小量。

## 有限原格定量判据

取原格上支撑有限的正软场 $h$，不在原点施加。记 $k_*h$ 为将站 $i$ 的剂量原样搬到 $ki$，$b_0(h)$ 仍为从原点到无穷远的截断二点除以零场二点的极限。写
$$
 E(h)=\sum_{i\ne j}h_i h_jG(i,j),\qquad
 W(h)=\sum_i h_i^2 G(0,i).
$$
和式中的非对角项计两个方向。固定任意小 $\epsilon>0$，任意大 $L$，任意非负函数 $\omega$ 满足 $\omega(v)\to0$ 当 $v\downarrow0$。要求支撑满足[行和与站距 (1)](comparison.md)，且
$$
           \max_i h_i\le\epsilon,\qquad
              \sum_{i:h_i>0} h_i^2\omega(h_i)\le\epsilon .          \tag{1}
$$
对 $0<t\le1$ 和 $k=2,3$ 设
$$
     R_k(t)=\lim_{M\to\infty}\sup_{h:E(h)\ge M}
       \frac{[\log b_0(h)-\log b_0(t k_*h)]_+}{t^2 E(h)},          \tag{2}
$$
只在规定的点表中取上确界，空集取零。在所引候选输入下，
$$
       \boxed{\quad 0\le R_k(t)\le1.\qquad
           \text{若 C 失败，则至少一个 }k\in\{2,3\}
           \text{ 满足 }\inf_{0<t\le1}R_k(t)>0 .\quad}            \tag{3}
$$
因此只需在每个倍率上一列任意小的正比例处把一般上盖一改为趋零，就足以选择整个格宽极限。极限次序是先固定 $t$ 再令 $M\to\infty$。在 (1) 取 $\omega(v)=v^{p-2}$ 时覆盖每一 $p>2$，也允许慢于任意幂的衰减。

## 上盖及二次门槛

有
$$
      0\le-\log b_0(h)\le E(h)+W(h).                              \tag{4}
$$
用[双流删图 (2)][del]先在有限自由图、远站 $z$ 上取根分量 $K$。以 $P$ 记零场归一化的对数矩母函数。对非负 $h$，
$$
   P(h)\le\sum_i\log\cosh h_i+\frac12 E(h),\qquad
   P_{G\setminus K}(h)\ge\sum_{i\notin K}\log\cosh h_i .
$$
上盖逐坐标加入场，单站贡献为 $\log\cosh h_i$，与已加场的混合贡献由 GHS 以零场二点控制。下盖只用 FKG。截断二点比为 $E_K\exp(-2(P-P_{G\setminus K}))$，故 Jensen 和 $2\log\cosh h_i\le h_i^2$ 给
$$
      -\log\frac{\Gamma_h(0,z)}{G(0,z)}
         \le E(h)+\sum_i h_i^2\Pr_K(i\in K).
$$
为核对根分量的权，单独施场 $s$ 于 $i$ 时，删图式恰给 $1-\Pr_K(i\in K)\tanh^2 s$。直接展开该单站条件又给 $1-G(0,i)G(i,z)\tanh^2s/G(0,z)$，故两个系数相同。先耗尽再送 $z$ 到无穷，得 (4)。由[逐层膨胀 (2)][layer]知 $E(k_*h)\le E(h), W(k_*h)\le W(h)$。行和条件及 (1) 给 $W(h)\le\epsilon^3$，所以 (4) 立即给 (2) 的上盖一。

特别地若在 (1) 改用 $\sum h_i^2\le C$，则行和给 $E(h)\le\epsilon C$，两边 $b_0$ 已有共同正下盖。[有限常数](comparison.md)的反证放大无法把二次预算保持有界。以下构造说明弱化至任意 $\omega\to0$ 后仍能见到分离。

## 两层相同几何，强度不同

若 C 失败，按[单向硬钉序 (1)](order.md)有某一 $k$、方差一切线 $X$、图样 $D$ 和与之隔开的光滑非负概率窗 $f$，使
$$
              B_X(D;f)> B_{T_k X}(D;f)+4\eta
$$
对某个 $0<\eta<1/4$ 成立。写 $Y=T_k X$。沿 $X_R\to X$ 的整数列，$u_R$ 为格胞单位，$u_R\asymp G(0,Re_1)^{-1/2}$，$u_{kR}\asymp_k u_R$。

固定任一 $0<t\le1$ 和正整数 $m$。一组站的选法沿用[单组传递 (3)](comparison.md)，只将总数改为 $N_R\sim a u_R^2$，$0<a\le1$ 先固定，可依 $m$。每枚立方等分成相同数目的小立方，中心取最近站，故只需对每边格数取整。每站在原表施加
$$
                 H_R=\frac{\lambda |D| u_{kR}}{t N_R}.             \tag{5}
$$
$\lambda$ 只依图样、切线、测试和 $\eta$，与 $a,m,t$ 无关。膨胀表的每站强度恰为 $t H_R$。

在原表上用 GHS，平均梯度下界为整块硬钉的平均梯度，趋于 $B_X(D;f)$。在膨胀表上，与整块硬钉比较所缺的归一磁荷，其上极限至多
$$
                C_Y(D)-Q_Y(\lambda\mathbf1_D).
$$
事实上[稀疏互异站展开 (6)][screen]取 $\tanh h_i=\lambda |D|u_{kR}/N_R$ 略大于 (5) 的实际双曲正切，但实际值与它的比趋于一，仍给相同的每阶系数和可和上盖。这里只用 $N_R/u_{kR}\to\infty$、$N_R=o(R^3)$ 及准均匀积分，经验密度不变。用[梯度差 (4)](comparison.md)，先选足够小的割线长度，再选足够大的固定 $\lambda$，膨胀表上平均梯度的上极限至多 $B_Y(D;f)+\eta$。所用上盖与 $a,m,t$ 无关。

故可按同一组观察站权选取 $i_R$ 并作平移，得到单组原表 $h_R$，其所有站的半径在 $cR,CR$ 之间，而且
$$
           b_0(h_R)\ge b_0(t k_*h_R)+\eta .
$$
按[乘法放大 (5)–(7)](comparison.md)取 $m$ 组相隔任意大倍率的半径，得到 $h=\sum_{j=1}^m h_{R_j}$ 满足
$$
           \log b_0(h)-\log b_0(t k_*h)
                  \ge m\log(1/(1-\eta))-\log(5/3).                 \tag{6}
$$

## 核对支撑约束和总代价

同组的准均匀点对给
$$
  \sup_{x\in\operatorname{supp} h_R\cup\{0\}}
       \sum_{y\in\operatorname{supp} h_R\setminus\{x\}}G(x,y)
            \le C_D N_R/u_R^2\le C'_D a .
$$
这里对近于 $R$ 的距离按 $G(x,y)\le C u_R^{-2}(|x-y|/R)^{-2\beta}$ 积分，$2\beta<3$。同组最小站距 $\gtrsim_D R N_R^{-1/3}$ 趋无穷。跨组每份行和也至多 $C_D' a$，因距离与外组半径可比。取 $a=c_D\epsilon/m$，缩小 $c_D$ 即得所有行和要求。对固定 $m,t,a$，(5) 的 $H_R\to0$ 且 $N_R H_R^2$ 有界，故 (1) 各项可以任意小。各组的初始半径按需取大即可，不需切线收敛速度。

同组各站的二点有共同下盖 $c_D/u_R^2$，与上段的行和估计合用给
$$
       E(h_R)\asymp_{D,k}\frac{N_R^2 H_R^2}{u_R^2}
                             \asymp_{D,k}\frac{\lambda^2}{t^2}.
$$
比较常数不依赖 $a,m,t$。若 $R_i\ll R_j$，跨组贡献至多 $C_{D,k}\lambda^2 t^{-2} u_{R_i}/u_{R_j}$。取相邻 $u$ 比值小于一半即可按几何级数求和。故
$$
           c_{D,k}m\lambda^2\le t^2 E(h)\le C_{D,k}m\lambda^2 .
$$
送 $m\to\infty$，(6) 给 (3) 的严格正下界，独立于 $t$。注意这里必须保留非对角能量。若把对角也计入，$a$ 随 $m$ 减小会使每组的二次代价增长，无法得到上述一致结论。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[layer]: ../../20261211-c4-01-dilation-order/gauge/layer.md
[screen]: ../../20261211-ising-kac-fold/extremal/screen.md
