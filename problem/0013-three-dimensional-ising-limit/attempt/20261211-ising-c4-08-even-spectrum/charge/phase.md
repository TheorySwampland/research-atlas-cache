# 共轭虚度上一份剪切二次式

Lacia，ising-c2-08。模型与上游同[最佳比例 (1)–(2)](variance.md)及[实际剪切 (1)–(4)](mellin.md)。实参数的磁波支撑用 t16w [余弦与热波](../../20261211-conformal-locality/light/scalar.md)，零端使用 07 [非真空零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。这里复化的是两份磁预解参数。所有剪切读数仍可从正实参数的 $r^{-2}$ 矩及其导数取得，未对单个剪切质量的测度作割面延拓。

## 结论

沿用 $H=M^2,\ U_z=J R_z,\ R_z(u)=(u^2+z)^{-1}$。对 $z=a e^{i\theta}$，$a>0,\ 0\le\theta\le\pi/2$，置
$$
 \begin{gathered}
    B_z=\kappa U_z+8H J R_z^3,\qquad P_z=J R_z^2,\qquad
       N_a=\int R_a^3\,d\rho_X,\\
    V_X(a,\theta)=\inf_{c\in\mathbb C}
       \frac{\|(H+a\cos\theta)^{1/2}(B_z-4cP_z)\|^2}{16N_a}.
 \end{gathered}
$$
$V_X(a,0)$ 即[实轴稿](variance.md)的 $V_a$。若完整 C 失败，取该稿所用的同一回归测度 $\mathfrak m$。则有
$$
 \boxed{\begin{aligned}
  \int V_X(1,\theta)\,d\mathfrak m(X)
      &\ \ge c_\theta\int e_{1,X}\,d\mathfrak m(X)>0
                        &&(0\le\theta<\pi/2),\\
  \int V_X(1,\pi/2)\,d\mathfrak m(X)&\ >0 .
 \end{aligned}}                                                       \tag{1}
$$
$c_\theta>0$ 不依赖回归测度，左侧容许无穷。端点未取同样的统一份额。特别是在每枚切线上使下面 $z=i$ 的一份二次式对某个复数 $c$ 非正，就可排除正回归压力。若某一条已指定的切线在同一 $\theta$ 及某个非空开倍率区间上有 $V_X(a,\theta)=0$，则该条切线的整场律固定。

## 正实读数的恢复

$A_X(z,s)$ 表两参数核稿中由真实剪切谱给出的函数，在 $z,s>0$ 有
$$
       A_X(z,s)=2\int r^{-2}d\Gamma_{z,s;X}(r)
                        =\langle U_z,\kappa U_s\rangle .
$$
在两份割面 $\mathcal O=\mathbb C\setminus(-\infty,0]$ 上用
$$
                   A_X(z,s)=\langle U_{\bar z},\kappa U_s\rangle
$$
作两变量全纯延拓。这里和下文内积对第二槽线性。具体，$U_z$ 和 $\kappa U_z$ 在 $\mathcal O$ 全纯且在每个内紧集的质量一阶图中有共同上盖。对 $U_z$ 用磁谱累计界。对 $\kappa U_z$ 在 $R_z$ 的余弦式
$$
       R_z(u)=z^{-1/2}\int_0^\infty e^{-v\sqrt z}\cos(vu)\,dv
$$
以整数宽度的光滑窗分片，$\Re\sqrt z>0$。第 $j$ 片的普通磁范数有 $C e^{-c j}$ 上盖，因分部两次后有 $(1+u^2)^{-1}$ 的衰减，零端导数边界也容许。真实长度支撑限于 $[0,j+C]$，过零点的偶窗可先作光滑偶逼近，最后在磁范数中收敛。因此乘 $\kappa$ 后仍可和且全纯。

对质量图先把二次剖面换成 $x^2/(1+x^2/n)$。用 $HU_z=J1-zU_z$ 和磁源消去，真实质量型中的乘法等式给
$$
      \|M\kappa U_z\|^2+\Re z\,\|\kappa U_z\|^2
                   =4\langle U_z,\kappa U_z\rangle .
$$
严谨地对截断的差也先写同一公式，乘子导数由 $4|x|$ 控制，右端的差型趋零，普通范数由 $\kappa U_z$ 的已知上盖处理。于是有图收敛及共同局部图界。图全纯性由闭图得到，也可在质量紧带全纯后对图测试取局部一致极限。由此 (3) 的实轴极化也可在 $\mathcal O^2$ 使用，此处 (3) 指[两参数稿的极化式](mellin.md#两个向量平方)。

若只保留实轴资料，作变换 $z=((1+\zeta)/(1-\zeta))^2$，另一槽同样处理。所得函数在双单位盘全纯。在 $(0,0)$ 的 Taylor 系数只用原两参数在 $(1,1)$ 的实导数。$\zeta(\pm i)=\pm i\tan(\pi/8)$，因此下式所需有限阶导数均可由该级数绝对收敛地计算。

## 反向两点

在[两参数核 (1)](mellin.md)方括号内，取第一槽 $\bar z$、第二槽 $z$，将第一槽的系数 $\delta_{\bar z}$ 取成 $\bar c$，第二槽的 $\delta_z$ 取成 $c$，系数不参加微分。两参数稿的 (3) 及交叉计算给
$$
 \left[
   (4+\mathcal D_{\bar z|z}+\mathcal D_{z|\bar z})A_X(\bar z,z)
    +\int (u^2+\Re z)
            |8u^2 R_z^3-4c R_z^2|^2 d\rho_X(u)
 \right]
                   =\|(H+\Re z)^{1/2}(B_z-4cP_z)\|^2 .              \tag{2}
$$
这里写 $A_X(\bar z,z)$ 时仍先在两独立变量上作微分。特别 $z=i$ 直接以 $8u^2 R_i^3$ 等普通有理函数计。此时不能在已除 $\bar z+z$ 的核上代值。(2) 本身无该除数，非负，关于 $c$ 的最高项为 $16|c|^2\|MP_i\|^2$，严格为正，故取到唯一最小值。其余所列相位也有唯一最小值。

## 全纯外积

设 $L_b=(H+b)^{1/2}$，$b\ge0$。归一外积满足
$\|v\wedge w\|^2=\|v\|^2\|w\|^2-|\langle v,w\rangle|^2$。有
$$
 \big\|L_{a\cos\theta}B_z\wedge L_{a\cos\theta}P_z\big\|^2
             =16N_a\|L_{a\cos\theta}P_z\|^2 V_X(a,\theta).            \tag{3}
$$
若在某一倍率开段左边为零，因 $M$ 在奇空间单射，$B_z\wedge P_z=0$。这是 $\mathcal O$ 内全纯向量，故在所有正实 $z$ 消失，按实轴稿得该条切线固定。这也说明若 (1) 端点的左边为零，伸缩不变与可数稠密倍率的交给几乎每条轨道的同一消失，矛盾。所用协变式为
$$
          V_{X^{[b]}}(a,\theta)=V_X(b^2a,\theta),\qquad b>0,
$$
由两参数稿的换元直接得到。

下面取得开相位的统一份额。固定 $0<\theta<\pi/2$。在 $|\Im w|\le\theta$ 上取全纯向量
$$
              F(w)=e^{-w^2}\,L_1 B_{e^w}\wedge L_1 P_{e^w}.
$$
若 $w=x+i\psi,\ a=e^x$，有
$$
 \begin{gathered}
    \|L_{a\cos\psi}P_{e^w}\|^2\le C_\theta N_a,\qquad
    \|L_1 L_{a\cos\psi}^{-1}\|^2\le C_\theta\max(1,a^{-1}),\\
    V_X(a,|\psi|)\le C_\theta,\qquad
                N_a/N_1\le C_\theta e^{C_\theta |x|}.
 \end{gathered}
$$
第一项由 $|u^2+z|\asymp u^2+a$，第三项用相似换元到 $a=1$ 和图共同上盖，最后一项用磁滑动幂。两边界上的 $V$ 取同一值，因实结构和系数取复共轭。用 (3) 及外积上算子范数得在整个闭带内
$$
           \|F(w)\|^2\le C_\theta N_1^2 e^{-x^2} V_X(e^x,|\psi|).
$$
特别两竖边在无穷远时无贡献。以 $F(w)/w$ 用矩形 Cauchy 公式，再用 Cauchy 不等式，将 $F(0)$ 的范数平方读为 $16N_1^2 V_X(1,0)$，得
$$
      V_X(1,0)\le C_\theta
                       \int_{\mathbb R}e^{-x^2} V_X(e^x,\theta)\,dx . \tag{4}
$$
若要在该步保留完整 $e^{-x^2}$，先把上一步的 $e^{-2x^2+C|x|}$ 盖为 $C e^{-3x^2/2}$，剩余的 $e^{-x^2/2}$ 足供平方积分。以 Tonelli 及伸缩不变对 (4) 平均，代入实轴稿 (2) 即得 (1)。开相位的比较用到 $\cos\theta>0$，未将此常数带到反向两点上。
