# 在原格上以一条轴的双 Laplace 读数量化四阶亏损

令 $G(x)=E\sigma_0\sigma_x$，$\chi_n=\sum_{\|x\|_\infty\le n}G(x)$，$B_n=\sum_{\|x\|_\infty\le n}G(x)^2$。格上二阶差分为 $\Delta_v g(x)=g(x+v)+g(x-v)-2g(x)$，$\Delta_{\rm lat}=\sum_i\Delta_{e_i}$。对 $n\ge4$ 记
$$
 D(n)=\Delta_{\rm lat}^2 G(ne_1),\qquad
 d_n=\frac{n^7 D(n)}{\chi_n},\qquad
 P_R=\frac1{R^2\chi_R}\sum_{4\le n\le R} n^8 D(n).
$$
这里是两次格 Laplace，不是只取沿轴的四阶差分。每个 $D(n)$ 使用同一原轴点及距它至多两格的二点。$R\ge4$，非整数的盒半径取整数部分。

以下有限格估计只用坐标及斜格面的反射正性、[滑动红外界](https://arxiv.org/pdf/1912.07973#page=28)、GKS 与 Wick 上盖。令 $b_R(f)=3-E M_{1/R}(f)^4/(E M_{1/R}(f)^2)^2$，$f$ 为固定非负非零 Schwartz 窗。有绝对常数 $\beta>0$ 使
$$
 \boxed{\quad
 0\le d_n\le C,\qquad
 b_R(f)\le C_f(P_R+R^{-2})^\beta .
 \quad}                                                          \tag{1}
$$
对整数 $R$ 还有
$$
 b_R(f)\le C_f\big[\log^{-2}(2+1/d_R)+R^{-2}\big]^\beta .          \tag{2}
$$
允许 $d_R=0$ 时把对数负幂记为零。特别地，**每一处** $b_R(f)\ge b>0$ 的充分大整数半径都满足 $D(R)\ge c_{f,b}\chi_R/R^7$。这两式均无未定速率的小量，也不依赖二点旋转定理。

接入 [Ising I 的加权四点不等式 (1)](https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L102-L109) 得到只问原格二点的
$$
 \boxed{\quad
 \frac{\chi_R^2}{R^3 B_R}\le C(P_R+R^{-2})^\beta .\quad}            \tag{3}
$$
确实，取一枚固定光滑窗 $f$，支撑在 $[-1/4,1/4]^3$，中心小立方上至少为一。以未归一的格和代入该式，方差至少为 $cR^3\chi_R$，用小盒配对与固定倍径比较。权平方和至多 $C R^3$，所需二点平方的两重和至多 $C R^3 B_R$，故左边由 $Cb_R(f)$ 上盖。结合 (2) 亦可只用一个 $d_R$ 上盖 (3) 左端。

## 原轴正谱及横向差分

对 $v=e_1$ 或 $e_1\pm e_j$，$j=2,3$，在正交子格 $\Gamma=v^\perp\cap\mathbb Z^3$ 上有
$$
 G(lv+y)=\int z^l e^{ip\cdot y}\,\nu_v(dz,dp),\qquad
 l\ge0,\ y\in\Gamma,\quad 0\le z\le1 .                            \tag{4}
$$
简述构造。以 $G((l+m)v+y-y')$ 作 $[l,y]$ 与 $[m,y']$ 的内积，正性由过原点格面反射给出。$l$ 加一的平移自伴且非负，因为半步镜面 $x\cdot v=-|v|^2/2$ 也反射正。斜格面由条件独立，坐标键面可把每一条跨面键的权展开成 $\cosh\beta_c(1+\sigma_i\sigma_{\theta i}\tanh\beta_c)$ 再求非负平方。移位的所有幂在每个有限线性组合上的范数有界于系数绝对和，反复用 Cauchy 得单步为收缩。横向格移为相互交换的酉算子，亦与移位交换。对 $[0,0]$ 取共同谱即得 (4)。

在坐标轴表示中令 $u=z+z^{-1}-2$，$w_j=2-2\cos p_j$。有
$$
 D(n)=\int z^n (u-w_2-w_3)^2\,d\nu_{e_1}.                          \tag{5}
$$
零点处按展开后的多项式解释。故 $D(n)$ 非负、非增、对数凸，且对任一 $x$ 有 $|\Delta_{\rm lat}^2G(x)|\le D(\|x\|_\infty)$（最大坐标至少四）。

为得到正确量级，不能把横向频率只用常数控制。取充分大的偶数 $n$，$v=e_1+e_j$。用 (4) 的斜面表示，$n e_1=(n/2)v+(n/2)(e_1-e_j)$，故对 $l=2,3$，
$$
 |\Delta_v^l G(ne_1)|\le C_l n^{-2l}G(\lfloor n/4\rfloor v)
                   \le C_l n^{-2l-3}\chi_n .
$$
用到了 $z^m u^l\le C_l m^{-2l}z^{\lfloor m/2\rfloor}$ 及[镜面稿 (4)](curvature-mirror.md#镜面比较)。同理 $\int z^n u^l d\nu_{e_1}\le C_l n^{-2l-3}\chi_n$。再把斜差分用坐标轴表示，其乘子为
$$
 T=z e^{ip_j}+z^{-1} e^{-ip_j}-2,\qquad
 |T+w_j|\le C(u+\sqrt{u w_j}).
$$
于是 $(-1)^l\Re T^l\ge w_j^l/2-C_l u^l$，可按 $u\le c_l w_j$ 及反向分开。积分后得到
$$
 \int z^n(u+w_2+w_3)^l d\nu_{e_1}\le C_l n^{-2l-3}\chi_n
                       \qquad(l=2,3).                             \tag{6}
$$
非负积分在奇数 $n$ 用前一偶数上盖。$l=2$ 即给 $d_n\le C$，因而 $P_R\le C$。

## 有限宽度的反射误差

沿用[幂次估计 (12)–(15)](curvature-charge.md#把逆对数提高到正幂)的几何证明。所需的是有限宽度版本的平滑四点。以 $q(R)$ 作单位，$q(R)^2\asymp\chi_R/R^3$ 见[稳定窗稿 (5)](curvature-stable.md#稳定半群与可用输入)。在实中心 $x$ 处设
$$
 X_x=\frac{R^{-3}}{q(R)}
      \sum_k\epsilon^{-3}\phi((k/R-x)/\epsilon)\sigma_k,
$$
其中 $\phi$ 为单位球内的光滑、非负、径向、积分一的固定核，$R\epsilon\gg1$。以 $U_{\epsilon,R}$ 记四个此类读数的负联合四阶累积量。$\|\partial_x^j X_x\|_2\le C_j\epsilon^{-3/2-j}$，直接用支撑、绝对权上盖与 $\chi_{\epsilon R}\le\chi_R$。高阶矩用 Wick。$|x-y|>4\epsilon$ 时的二点上盖 $C(|x-y|^{-3}+|x-y|^{-1})$ 来自[镜面稿 (4)](curvature-mirror.md#镜面比较)和滑动红外界。

对某一变量的投影与其余三个投影区间在坐标或斜法向上相隔 $10\epsilon$ 以上，取最接近间隙中点的平行站面。其格点与实中心的镜像都按同一平面变换，径向窗反射后仍是该族。记 $\mathcal L_R=R^2\sum_i\Delta_{e_i/R}$ 为**中心变量**上的差分算子。由 (5)，
$$
 \|\mathcal L_R X_x\|_{\rm refl}^2
       \le C R^4 D(\lfloor c\epsilon R\rfloor)/q(R)^2
       \le C\epsilon^{-9}P_R .                                     \tag{7}
$$
第一步把两份中心差分移到二点上，镜像两份窗内的位移最大坐标至少为 $c\epsilon R$。第二步只在 $P_R$ 中保留 $[c\epsilon R/2,c\epsilon R]$，用 $D$ 非增。取 $c$ 足够小。普通二范数中 $\|(\Delta-\mathcal L_R)X_x\|_2\le C R^{-2}\epsilon^{-11/2}$，用四阶 Taylor 余项。与[反射三次项](curvature-charge.md#谱余量给出的近似调和性)同样，扣掉 Wick 的三次多项式普通二范数至多 $C\epsilon^{-9/2}$。因此
$$
 |\Delta_{x_i}U_{\epsilon,R}|\le
 C(\epsilon^{-9}\sqrt{P_R}+R^{-2}\epsilon^{-10}).                  \tag{8}
$$

令 $\epsilon=(P_R+R^{-2})^{1/24}$，只需处理其充分小的情形。则 $R\epsilon\gg1$，(8) 的上盖为 $O(\epsilon^3)$。这正给出[同一管势递推 (15)](curvature-charge.md#边界权只在端点以可积速度变坏)中外球的 $O((1+D)^{16}\epsilon)$ 误差，那里 $D$ 表四点直径。镜面间隔从 $4\epsilon$ 改为 $10\epsilon$ 时，只须在 $ar\ge C_0\epsilon$ 中增大固定 $C_0$。其余几何证明、球比较、非负性及 Wick 两配对上盖逐字适用。最后以 $f^{\otimes4}$ 积分。近重合点对仍用省去该对的 Wick 上盖，因为 $\int E[X_x X_y]|f(y)|dy$ 一致有界。后式可先做 $y$ 积分，再按 $O(R)$ 大小的格盒求行和，每盒由 $C\chi_R$ 控制。磨光误差是对 $f$ 先卷积后在原格再次取样，代价 $O_f(\epsilon)$。故得 (1)。

## 回到一处原轴读数

对于 $8\le n<R$，令 $j=\lfloor n/2\rfloor$，$\lambda=(n-j)/(R-j)\ge n/(2R)$。由对数凸性，
$$
 D(n)\le D(j)^{1-\lambda}D(R)^\lambda
       \le C\frac{\chi_R}{n^7}(d_R/C)^{\lambda},
$$
取 $C$ 不小于所有 $d_R$。对 $n=R$ 同样成立。用 $n^8$ 加权求和，$\sum_{8\le n\le R} n e^{-u n/(2R)}\le C R^2/(1+u)^2$，其中 $u=\log(C/d_R)$。有限初段贡献 $O(R^{-2})$。若 $d_R=0$，由 (5) 后续及此前 $n\ge4$ 的积分均为零。由此得 (2)。

## 这个正量在两端幂余量中的位置

下面才加入[剪切稿的二点旋转输入](curvature-shear.md#同一尺度上的两个球矩)。用[余量稿](curvature-charge.md)的球窗 $p=p_0$ 和它的 $h_R,\Psi_R$。有
$$
          c\Psi_R^4-o_R(1)\le P_R\le C\Psi_R+o_R(1)
                                \le C' h_R+o_R(1).                  \tag{9}
$$
确实，在任一场切线列上，$R^4\Delta_{\rm lat}^2 G(\lfloor R x\rfloor)/Q_R(p)$ 在离开原点的紧集局部一致趋于 $\Delta^2 K(x)$。分布收敛只需对测试函数分部求和。对局部一致性，取最大坐标方向的 (4)，在该片每一步额外格差只需给乘子加 $z-1,z^{-1}-1$ 或 $e^{ip_j}-1$。用 $z^{n/2}$ 吸收负幂，余下积分按 (6) 的 $l=2,3$ 插值，多得 $C/n$。故逐胞线性插值后一致连续，格胞误差趋零。$P_R$ 中 $n\le\lambda R$ 的初段由 (1) 首式上盖 $C\lambda^2$。因此沿进一步子列只差有界正倍数，$P_R$ 的极限为
$$
 \int_0^1 t^8\Delta^2 K(te_1)\,dt
    \asymp \int\frac{m^4}{(1+m)^8}\,\rho(dm).
$$
这由[余量稿 (4)](curvature-charge.md#谱余量给出的近似调和性)上盖为 $C\Psi$。反向 Hölder 用到 $\int(1+m)^{-2}\rho(dm)\le C$，给 $\Psi$ 至多为末式四次方根乘常数。于是 (9) 成立。

尤其固定一正数 $a$，只要在 $[R,S]$ 内有 $N$ 个内部不交的二倍段 $[r,2r]$ 满足 $P_r\ge a$，则球窗方差比两端的 $R/S$ 和 $(R/S)^3$ 界分别向内获得 $e^{-c_a N}$ 和 $e^{c_a N}$ 倍，余项仍为 $1+o_R(1)$。这是因为 (9) 在这些段上给出 $h_r$ 的固定正下界，按[两端付误差的求和](curvature-charge.md#任意长区间只在两个端点付误差)即可。若只知单点 $d_r\ge a$，(5) 的单调性给 $P_r\ge c a$，仍足够。
