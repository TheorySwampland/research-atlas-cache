# 同向极限给出圆盘真实角谱

Lacia，ising-12。固定三维最近邻、单位键、精确临界、零场、无限体积自由态的任一实际磁切线 $X$，增广网，$K_X(1)=1$。合用 06 [盘外交 (1)](../20261211-c4-06-exterior-response/disk/intersection.md)、[Hardy 交 (1)–(6)](../20261211-c4-06-exterior-response/disk/hardy.md)、[复旋转 (1)](../20261211-c4-06-exterior-response/disk/rotation.md)，本端[近向指数图 (1)–(5)](cone/rotation.md)、[公共倍数强收敛 (1)](cone/multiple.md)、[强插值 (1)–(7)](lift.md)、[角谱测度 (1)–(5)](packet.md)、[复角参数 (1)–(5)](sphere/corner.md)和各自候选前提。强调这里的强收敛使用完整的 Poincaré 几何与局域图输入，[圆群反例](exchange/hardy.md)和[洛伦兹反例](exchange/lorentz.md)说明仅有变动方向及单个谱的收敛不够。

## 同心角分数

对任何 $\varphi\in C_c([0,\infty))$，用一枚实际切线内的全部实半径，
$$
  \boxed{\quad
     \lim_{R\to\infty}\sum_{m\ge0}
          \varphi(m/R^2)K_X(R)\gamma_m(X_R)
        = 2\sqrt\pi\int_0^\infty
           \varphi(u)\big\| e^{u\kappa/2}u_u\big\|^2
                                        \frac{du}{\sqrt u}.
      \quad}                                                      \tag{1}
$$
这里 $X_R=\sigma_{\log R}X$，$u_s=J[e^{-M^2/(4s)}]$，$J$ 为单磁质量等距嵌入，$\kappa=\Lambda^2$。分数 $\gamma_m$ 是[中心第 $m$ 阶调和导数](spin.md)的四分之一次模幂读数，包含 $m=0$。$\varphi$ 也可取固定有界区间指标或任意固定正率的指数衰减权。零端和无穷端均按角谱稿 (3) 后的一致上盖控制。

确实，按[两个因子 (5)](strip.md#共向极限)的正方向，两个权都是 $\cosh(\log R)/(2R)\to1/4$，空间方向同时趋于正 $y$。故[公共倍数 (1)](cone/multiple.md#结论)给插值稿 (1) 的 $P_R\to P$ 强收敛。由于 $v_\eta\in P\mathscr H$，该式的残差为零极限。按插值稿最后一节去至多可数的外正则例外半径，再按角谱稿 (5) 得 (1)。这一步使用了插值函数的强收敛，单有两份有界算子的强极限不能代换其无界逆。

## 双变量角窗

采用[复角参数稿](sphere/corner.md)的 $b_R(p,q)$，该向量在零面相对盘心坐标 $(-R(p+q)/2,-iR(p-q)/2)$ 处读。对有限多个固定的 $\Re t>0,\ |q|<1$，有 Gram 核收敛
$$
 \boxed{\quad
        b_R(1-t/R^2,q)\ \longmapsto\
                  e^{Q_y/2}\Psi\big(u_y=i(1-q),v_y=it,x=0\big).
        \quad}                                                    \tag{2}
$$
箭头仅表示所有有限复线性组合的范数收敛。这里 $u_y=t_{\rm phys}-y,\ v_y=t_{\rm phys}+y$。因而复角参数稿 (1) 的下极限确为极限且为等号。

在插值稿 (3) 中把 $\operatorname{diag}(1,1/t)$ 改成
$\operatorname{diag}(1/(1-q),1/t)$，取 $t$ 复。其余不变。因为
$$
       \Re(1/(1-q))-\tfrac12=\frac{1-|q|^2}{2|1-q|^2}>0,
                              \qquad\Re(1/t)>0 ,
$$
$\Re C_R$ 仍有正余量，所有估计在参数内紧集共同成立。$W_R(z_0)$ 的取值给出 (2) 右端的普通磁波。另一方面，先换到楔再作横向推进，对双圆盘的演算见角谱稿 (4)。这就给出与插值稿同样的范数公式和极限。去例外半径时把 $p'=Rp/R'$ 与 $q'=Rq/R'$ 同时换元，仍有 $t'=t+o(1),q'=q+o(1)$。向量函数在参数内紧集一致有界，由复角参数稿 (3) 和 $\Re t>0,\ |q|<1$ 的余量直接可得。因此 Cauchy 估计控制移动参数的误差。

进一步设 $0<\alpha<2\pi$，令 $\vartheta=\pi-\alpha/2$。则对固定右半平面内的 $z,w$，
$$
  \lim_{\epsilon\downarrow0}\lim_{R\to\infty}
       \left\|b_R\left(1-\frac{z}{R^2\epsilon},
                           e^{i\alpha}(1-\epsilon w)\right)\right\|^2
      = K_\vartheta\left(2\sqrt{\Re z\,\Re w}\right) .             \tag{3}
$$
$K_\vartheta$ 是复角参数稿 (5) 的整锥标准磁质量条带核，允许为零。理由为 (2) 现在已满足该稿中对全部固定参数的等号前提。$\alpha=0$ 时同样的式子用实际 $K_X$，见该稿 (2)。这里没有预设关于 $\alpha$ 的连续性。

## 角带的严格差

令 $0<a<b<\infty$ 预先固定，则
$$
 \begin{aligned}
     \lim_{R\to\infty} K_X(R)\!\!\!
                  \sum_{aR^2\le m\le bR^2}\!\!\!
                         (B_m(X_R)-\gamma_m(X_R))
          =2\sqrt\pi \int_a^b
                     A(u/2)\left(1-\|F_{u/2}(-i)\|^2\right)
                                          \frac{du}{\sqrt u}.
 \end{aligned}                                                     \tag{4}
$$
$B_m$ 是[调和导数几何上盖](spin.md)，$A$ 是角谱稿的外函数中点模平方，$F_s$ 为[纤维稿 (2)](cone/fiber.md#固定一个动量的收缩)。式 (4) 由 (1) 和角谱稿 (3) 相减。积分为零当且仅当 $X$ 整场固定。非固定切线在每个固定角带上都留下严格损失。要得到 C，只须对每枚实际切线在一个固定带上证明左端下极限为零。尚无此上盖。不能从每个固定的 $m$ 对 $K_X(R)\gamma_m(X_R)$ 的贡献趋零推出 (4) 右边为零。

**核验范围。** 复双变量余量、共同正光轴、例外半径、两个极限的顺序和 (4) 的规范已核。近向公共倍数用了实空间交、复 Lorentz 旋转及特定的局域图核，均依所列上游的候选结论。
