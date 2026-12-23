# 一枚质量与两枚原磁源

## 自由盒与热补偿

取整数 $R\ge1$，自由盒 $D=Q_L$，$L>2R$，从观测区至第一层盒外站的距离为 $h=L+1-2R$。$A_D$ 是盒内最近邻邻接矩阵。无向键在对数权重中只算一次。取

$$
 H_{m,D}=(m^2+6)\mathbf1-A_D,\qquad
 K_D=m^2 H_{m,D}^{-1},\qquad
 J_{uv}=\kappa (A_D)_{uv}+aK_D(u,v)\quad(u\ne v).                 \tag{1}
$$

$\mathbf1$ 是单位矩阵。$m>0$ 为质量，$m$ 小时尾长以原格计为 $m^{-1}$，$a>0$ 控制强度。自旋 $\sigma_x=\pm1$。完整的局部联合权正比于

$$
 \exp\left\{\kappa\sum_{\{u,v\}\ {\rm 最近邻}}\sigma_u\sigma_v
 -\tfrac12 z^{\mathsf T}H_{m,D}z
 +m\sqrt a\sum_{u\in D}z_u\sigma_u\right\}\prod_{u\in D} dz_u .
                                                                    \tag{2}
$$

高斯积分给 (1)，对角项是常数。$K_D$ 有非负游走展开，出盒即杀，逐元小于等于全格核 $K_\infty$，行和至多一。任意两枚相异盒内自旋都有直接正尾键。体相在两源之间也受到调节。此处让 $m$ 随 $R$ 取值，游走每步的总权 $6/(6+m^2)$ 可趋于一，以固定正指数加权每步的旧范数没有一致界。[有限辅助盒与反射正性 RP7–RP13、§3](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md)

主试验先选 $\lambda>0,m>0$，在无限格的射线 $(\kappa,a)=(b,b\lambda)$ 上定义 $b_*(\lambda,m)$ 为零场自由态全空间磁化率发散的下确界。主端点取 $\kappa=b_*$，亦可取高温侧 $\kappa=b_*-\delta>0$，其中 $\delta\ge0$ 是温标偏差。相对原临界最近邻键的实际减量为 $d=\beta_c-b_*+\delta$。设 $\chi_{\rm nn}(s)$ 为最近邻在逆温 $s<\beta_c$ 的无限磁化率。有独立于待估壳的区间

$$
 s\lambda\,\chi_{\rm nn}(s)<1
 \quad\Longrightarrow\quad
 s\le b_*(\lambda,m)\le \frac{\beta_c}{1+\lambda K_\infty(0,e_1)}
 \le\beta_c .                                                       \tag{3}
$$

下端由有限盒的 Lebowitz 微分上界沿正尾积分得到，磁化率上界为 $\chi_{\rm nn}(s)/(1-s\lambda\chi_{\rm nn}(s))$，再耗尽自由盒。上端在全格只留最近邻项即可。也有 $b_*\ge1/(6+\lambda)$，因为总键强小于一时高温路径的行和可求和。固定 $\lambda,m$ 时核指数可和，临界以下的有限磁化率由相变锐性保证。式 (3) 给出的 $d$ 区间为 $[\beta_c-\beta_c/(1+\lambda K_\infty(0,e_1))+\delta,\ \beta_c-s+\delta]$，可用于随 $R$ 改变的尾长。[前次磁化率夹逼 (10)–(15)](../20261208-fast-decaying-interaction/compensation.md) · [Duminil-Copin 与 Tassion 的锐性定理](https://arxiv.org/abs/1502.03050)

记 $P,H,F$ 依次为同一 $D$ 上 $(\beta_c,0),(\kappa,0),(\kappa,a)$ 的原自旋二点矩阵。带下标的 $I_F,S_F$ 等总在同一批原格位置求和。$H_{m,D}$ 专指高斯精度矩阵。以下 GKS 指铁磁自旋积的非负协方差不等式，MMS 指比较不同位移二点的空间反射不等式，FKG 指单调函数的正相关性。$X\asymp Y$ 表示两者之比在所述参数范围内有正常数上下界，$X\gtrsim Y$ 只要求下界。

## 调后模型自身的壳下界

固定 $x\in Q_{2R}\setminus Q_R$，取 $r=\lfloor R/8\rfloor$，$r\le L-2R$，在两端各放一个半径 $r$ 的不交立方 $U=Q_r,\ x+U$。在每个小盒只留自由最近邻 $\kappa$，记

$$
 X=\sum_{u\in U}\sigma_u,\quad V_U=\langle X^2\rangle,\quad
 \chi_U=\langle\sigma_0 X\rangle,\quad
 k_x=\min_{u\in U,\ v\in x+U} K_D(u,v),\quad
 t_x=\min\{a k_x,(2V_U)^{-1}\}.
$$

两盒之间每对站留强度 $t_x$，其余键用 GKS 删去。两个独立小盒以 $e^{t_x XY}$ 加权，$Y$ 为第二盒总磁化。分子 $\langle\sigma_0\sigma_x e^{t_x XY}\rangle$ 的一次项为 $t_x\chi_U^2$，其余非零项是非负系数乘同形盒矩的平方。零场铁磁 Ising 的高斯矩上界 $\langle X^{2j}\rangle\le(2j-1)!!V_U^j$ 给分母至多 $(1-t_x^2 V_U^2)^{-1/2}$。记 $A=Q_{2R}\setminus Q_R$，得到

$$
 F(0,x)\ge \tfrac{\sqrt3}{2}\,t_x\chi_U^2,\qquad
 \frac{S_F}{I_F}\ge
 \frac{3\chi_U^4}{4\,U_I}\sum_{x\in A}t_x^2,\qquad U_I\ge I_F.    \tag{4}
$$

总可取 $U_I=|Q_R|$。只需直接键时也有 $F(0,x)\ge\tanh(aK_D(0,x))$。式 (4) 只用核、局键和小盒配分和，对强度与临界偏差均无小量假定。$h$ 较小时可缩小 $r$ 或逐点计算 $k_x$。同一规则在 $r=0$ 时也有意义。下面分别核算更紧的 $U_I$、外壳的上界及回传开销。
