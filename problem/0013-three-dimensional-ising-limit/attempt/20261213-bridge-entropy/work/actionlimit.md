# 大磁化下有效作用的精确局域首项

## 1　非微扰的极限

沿用[全局增长律 (2)](actioncost.md)、[有号压力差 (6)–(8)](magneticcost.md)和[原格磁差分 (1)][diff]及其候选输入。$\Gamma_X$ 是整个实 $H_X'$ 上的有效作用，$p_X^*$ 是每站均匀极限压力的普通凸对偶。$S_rX$ 取距离单位 $r$，再使单位距离二点为一。$g_X,M_X,V_X$ 的含义同[分盒稿](cellcost.md)。本页为纸面候选。

对每个固定的光滑紧支实轮廓 $v$，
$$
  \boxed{\quad r^3\Gamma_X(g_X(r)v)
     =\int_{\mathbb R^3} p_{S_rX}^*(v(x))\,dx+o(1)
                          \qquad(r\downarrow0).\quad}               \tag{1}
$$
误差一致于全部实际 $X$。右边也恰等于 $r^3\int p_X^*(g_X(r)v)$，从而 (1) 是系数为一的局域首项。允许正负区域和开零区。对任何 $r>0$，左侧不少于右侧。此处没有将 $S_rX$ 默认为 $X$。若 $X$ 有磁维数 $\Delta$ 的伸缩律，式子在 $t\to\infty$ 化为
$$
       t^{-3/\Delta}\Gamma_X(t v)
                    \longrightarrow p_X^*(1)\int |v|^{3/\Delta}.
$$

相伴地，对固定光滑紧支 $f$，
$$
     r^3P_X(f/M_X(r))=\int p_{S_rX}(f(x))\,dx+o(1).                 \tag{2}
$$
两式对有限维光滑紧支轮廓的紧族一致，允许沿任意固定方向取**一次**导数，意义为两边一阶导数之差趋零。没有声称在含零背景时可逐项作任意高阶微分。

## 2　体压力的局域化

记 $Y=S_r X$。换元恰给 $P_X(f/M_X(r))=P_Y(f(r\,\cdot))$。用[磁压差 (8)](magneticcost.md)，右侧乘 $r^3$ 后与 $\int p_Y(f)$ 的差至多常数倍
$$
   \sum_{a,\pm} R_{a,Y}^{-3}\!
      \sup_{|w|\le C r R_{a,Y}} \int
       \left|\frac{F_{a,\pm}(f(x+w))-F_{a,\pm}(f(x))}{a}\right|^2 dx .
$$
$a$ 小的尾部由有界支撑和几何衰减一致可去。每个剩余档由平移连续性趋零。对矩形阶梯表也成立。$Y\mapsto p_Y$ 在紧实段局部一致连续，由该稿 (6) 的大盒一致逼近与固定窗矩传递即得。$p_Y'$ 也局部一致连续，由凸性、极限可微和零处的共同上盖得出。$p_Y^*$ 同样成立，因为严格凸和一致超线性使对偶变量紧且取等点唯一。

令
$$
             \mathcal A_{X,r}(v)=r^3\Gamma_X(g_X(r)v).
$$
由 $r^3g_X(r)=M_X(r)$，其对偶正是 (2) 左侧。$P_X\le\int p_X$ 给出 (1) 的严格意义下界（即无误差下界）。[全局增长律](actioncost.md)给出
$$
       \mathcal A_{X,r}(v)\ \lesssim\
            V_X(r)\mathcal E_X(v)+\int\Phi_Y(|v|),                  \tag{3}
$$
因为 $g_Y(l)=g_X(rl)/g_X(r)$。特别它们在任一固定支撑、$C^1$ 有界的集合上一致有界，也就对这类轮廓局部一致 Lipschitz。后者可沿两点连线再延长一单位 $C^1$ 长度并用凸性。

## 3　将共轭极限传到指定磁化

仅有源侧收敛时，取上确界与取极限一般不能交换。以下构造接近指定磁化的实际取等点，再用 (3) 支付误差。

沿任意 $r_j\downarrow0,X_j$，取子列使 $Y_j=S_{r_j}X_j\to Y$。对固定实光滑紧支 $f$，写
$$
   m_j=DP_{X_j}(f/M_{X_j}(r_j)),\qquad u_j=m_j/g_{X_j}(r_j).
$$
这是 (2) 左侧对 $f$ 的一阶导数。由 (2) 和凸性，
$$
 \begin{split}
  u_j&\longrightarrow u=p_Y'(f)\quad\text{按分布},\\
  \mathcal A_{X_j,r_j}(u_j)&\longrightarrow\int p_Y^*(u).
 \end{split}                                                       \tag{4}
$$
第二行用取等式。$u_j$ 在全空间一致有界，因为原格上可用 $\pm\|f\|_\infty$ 对应的均匀场夹住，磁化上界见[作用量稿第 2 节](actioncost.md)。以下给出更远处所需的一致尾界。

若 $|x|\asymp D\gg1$，支撑包含在固定原点球，则有
$$
      |m_j(x)|\lesssim_f g_{X_j}(D)^2,\qquad
      |\nabla m_j(x)|\lesssim_f D^{-1}g_{X_j}(D)^2 .                \tag{5}
$$
确实在实现格列，一端取裸磁点或其一阶差分，先在距 $x$ 为 $cD$ 的盒外投影，按[差分 (1)][diff]付 $g_{X_j}(D)$ 或 $D^{-1}g_{X_j}(D)$，且只读一张分离壁。另一端的倾斜密度非负，均值为一，局限于固定球，内外相对混合再给 $C_f g_{X_j}(D)$，由真空时磁点和差分均值为零。这里的常数只依赖支撑，无须原倾斜的二次范数一致。每个 $j$ 固定先传实现格列，用光滑磁窗的联合矩与指数界，差分按弱导数传递。由 (5) 将外部以光滑二幂环分片，每片的 $\mathcal E_{X_j}^{1/2}$ 至多
$C D^{3/2}g_{X_j}(D)^2/\sqrt{V_{X_j}(D)}=C g_{X_j}(D)$，用频率 $1/D$ 切开并用 $b_+<2$。这些上界可和。

取固定半径 $\epsilon\le1$ 的光滑非负概率卷积 $\rho_\epsilon$。因平移不变和凸性，
$$
       \mathcal A_{X_j,r_j}(\rho_\epsilon*u_j)
                    \le \mathcal A_{X_j,r_j}(u_j).
$$
平移在每个 $H'$ 上强连续，积分可先取有限凸组合。卷积后在紧区按任意固定阶收敛到 $\rho_\epsilon*u$，由 (5) 在远处有统一的能量和可积上盖。特别
$$
   \sup_j\mathcal E_{X_j}(\rho_\epsilon*u_j)<\infty,\qquad
   \lim_{j\to\infty}
      \int\Phi_{Y_j}(|v-\rho_\epsilon*u_j|)
          =\int\Phi_Y(|v-\rho_\epsilon*u|).
$$
第二式用固定距离的二点收敛、$g$ 严格单调及 (5)，尾部可用 $C D^{-2\alpha\cdot 3/\beta}$。同理可将两边的差放大任意固定倍。

固定 $0<\theta<1/2$，用凸性对
$$
       v=(1-\theta)\rho_\epsilon*u_j+
                       \theta\big(\rho_\epsilon*u_j+
                             (v-\rho_\epsilon*u_j)/\theta\big)
$$
分开估计。由 (3)、(4) 和 $V_{X_j}(r_j)\to0$，
$$
  \limsup_j\mathcal A_{X_j,r_j}(v)
     \le (1-\theta)\int p_Y^*(u)
        + C\theta\int\Phi_Y\!\left(
                 |\rho_\epsilon*u+(v-\rho_\epsilon*u)/\theta|
                              \right).                              \tag{6}
$$
先送 $\epsilon\to0$。再让 $f$ 在同一固定支撑内一致逼近连续函数 $(p_Y')^{-1}(v)$，于是 $u\to v$ 一致。最后令 $\theta\to0$ 即得上界。任意实现列都可如此选子列，故 (1) 一致成立。紧族情形可由 (3) 后的 Lipschitz 性传递，(2) 同理。沿一维直线用两侧差商夹住一阶导数，极限积分可微，得所述一阶版本。

## 4　对唯一性的含义

在任一真空内，若能沿整条紫外方向证明大磁化首项（对所有轮廓）有极限，则 $p_Y$ 必在该方向的全部极限标签上一致。理由是先由 (1) 对任意两标签比较，再以光滑逼近单位盒内任意常数并取普通凸对偶。由 (7) 的伸缩关系，若这族标签对全部倍率封闭且压力完全相同，则二点单位 $g_Y(r)$ 对 $Y$ 也相同。确实 $p_Y$ 在正轴严格递增，由固定 $t>0$ 时的等式可解出 $M_Y(r)$。再伸缩一次得到乘性，故公共二点是纯幂。该推论仍不足以证明全场固定。本轮得到的是式 (1) 对移动标签的精确性，尚未证明首项沿整条方向收敛。

[diff]: ../../20261213-single-source-dynamics/work/difference.md
