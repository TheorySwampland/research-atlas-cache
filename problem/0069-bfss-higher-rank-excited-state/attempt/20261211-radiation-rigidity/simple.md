# 简单零点不产生解析微支撑

[入口](ATTEMPT.md) · Lacia · atlas-69

取[实截面的约化 (4)–(6)](section.md)。证明其两个未知量在原实零相点都有指数增益。重要的是这里的矩阵只需在取一个有界左乘后给出实位置 $x_1$，它可以在中央位置有非平凡核。

## 从中央截面向两端

设 $\|\cdot\|_\Phi$ 为固定切向盒 $\Omega$ 上用 $e^{-2\Phi/h}$ 乘 Lebesgue 测度所得范数。以下用 $\mathcal R$ 表示指数小量，指数可以依赖固定的 $r,T$。一般不带 $\Phi$ 的范数还对 $-T<s<T$ 积分。算子界中的常数可在 $r,T$ 继续缩小时保持。

在该权下，(4) 的各个零阶解析算子满足局部有界性，且
$$
 \operatorname{Re}\langle L f,f\rangle_\Phi\ge c\|f\|_\Phi^2-\mathcal R .
\tag{1}
$$
$L$ 的一个解析左逆 $N$ 有同样估计。确实在小片首值贴近正实常数，从[一次轮廓估计](passage.md)的零次版本得差算子界 $O(r+T+\sqrt h)$。在固定小原始片上取好轮廓；当 $r$ 小时梯度改动 $O(r)$，在 $s\ne0$ 还多 $O(T)$，截断边界仍指数小。若只在当前小盒控制加权范数，积分内层至盒边用相同 Gaussian 主控。盒外紧邻的边带已有严格增益，再远处在 $s=0$ 自然权被 (6) 支配，故 Gaussian 距离足够。固定盒及其边带后把 $T$ 再取小，使 $O(T)$ 的可能指数率损失小于此距离平方的固定小倍数。这同样适用于参数微分过的算子及有限次合成。

在 $s\ge0$，对 (4) 与 $F,G$ 作实部配对相加。由 (1)，
$$
 \frac d{ds}(\|F\|_\Phi^2+\|G\|_\Phi^2)
  \le C h(\|F\|_\Phi^2+\|G\|_\Phi^2)+\mathcal R .
$$
在 $s\le0$ 把 $s$ 变为 $-s$，$sL$ 随导数一起变号，得同一估计。这先给整个短区间的亚指数界。指数小误差和未知范数相乘时也可用 Young 不等式，不需预先假定时段内部有界。

更重要的是在任一 $z_0\in\Omega\setminus\{0\}$ 有开增益，且在两端均成立。取支撑在 $s=0$ 已知增益的切向小片中的光滑非负函数 $\chi$，在 $z_0$ 附近为一。在整个演化中以 $\Phi-\epsilon\chi$ 替代 $\Phi$，$\epsilon>0$ 小到保持初始亚指数、侧边增益及前述所有好轮廓估计。可按每个 $z_0$ 单独取 $\epsilon$，其 $C^2$ 改变量也可任意小。$L$ 的正实部仍在，故相同估计使整个演化在新权下亚指数有界，即原权下在 $z_0$ 有增益。再用[中央实端点](section.md)的开增益及紧性，得整个两端面都有指数增益。后面只用原始 $\Phi$。$J$ 导数的边值由 (4) 和切向算子估计也指数小。

## 法向估计

令 $J=h\partial_s$，$K=J+sL$。先将 $KF=h^3 BG-h^2 AF$ 与 $sF$ 配对，分部积分得
$$
 \|s F\|\lesssim \sqrt h\|F\|+h^3\|G\|+\mathcal R .
\tag{2}
$$
此处用到 $\operatorname{Re}\langle JF,sF\rangle=-h\|F\|^2/2+\mathcal R$，以及 (1) 控制 $sF$。写 $C=C_*+h C_2$。由 (4)
$$
 KJG=h^3[K,C]F+h^3 C(h^3 BG-h^2 AF)-h^2 K D G+\mathcal R .
$$
$C_*$ 独立于 $s$，而 $L$ 的首值标量，所以
$[K,C]=h s\,\operatorname{Op}(1)+h^2\operatorname{Op}(1)$，其中 $\operatorname{Op}(1)$ 表示一致有界的解析符号算子。因此
$$
 \|KJG\|\le C'\left(
 h^4\|sF\|+h^5\|F\|+h^2(\|JG\|+\|G\|)\right)+\mathcal R .
\tag{3}
$$
在法向行左乘 $N$，使 $N L=I$ 至指数小。这样即使 $L$ 非自伴，对 $N KJG$ 和 $G$ 的配对也有
$$
\begin{aligned}
 \operatorname{Re}\langle N KJG,G\rangle
 &= -\operatorname{Re}\langle N JG,JG\rangle
    -h\operatorname{Re}\langle (\partial_s N)JG,G\rangle
    -\tfrac h2\|G\|^2+\mathcal R \\
 &\le -c'(\|JG\|^2+h\|G\|^2)+\mathcal R .
\end{aligned}
\tag{4}
$$
$a(s)=s$ 的导数给出最后一个严格项。使用 (1) 于 $JG$ 合法，因为 $G$ 全纯且有侧边增益，$s$ 微分不改变这一点。若第二行另有指数小误差 $e_G$，(3) 中的 $J e_G$ 只在 (4) 作弱配对。将 $\langle N J e_G,G\rangle$ 分部，余下端值、$-\langle N e_G,JG\rangle$ 和 $-h\langle(\partial_s N)e_G,G\rangle$ 都指数小。无须再控制截面误差的导数。由 (2)–(4) 及小 $h$ 吸收，
$$
 \|JG\|+\sqrt h\,\|G\|\lesssim h^4\|F\|+\mathcal R ,
 \qquad
 \|C_* F\|\lesssim h\|F\|+\mathcal R .
\tag{5}
$$
核对关键幂次：$h^4\|sF\|$ 至多给 $C h^{9/2}\|F\|$ 及 $C h^7\|G\|$。与 $\|G\|$ 配对由 $h\|G\|^2$ 支付，故给 $(h^4\|F\|)^2$。若未在约化中把正向系数的首值改为独立于 $s$，这里会少半阶。

## 切向实位置的单射

由[坐标因子 (5)](section.md)有
$$
 \|Z_1 F\|\le C h\|F\|+\mathcal R,\qquad
 Z_1=z_1+(h/\mu)\partial_{z_1}.
\tag{6}
$$
该常数与继续缩小的 $r,T$ 无关。置
$\widehat F=e^{\mu z_1^2/(2h)}F$，$z_1=x_1'+iy_1'$。则
$$
 e^{\mu z_1^2/(2h)}Z_1 F=(h/\mu)\partial_{z_1}\widehat F
       =-i(h/\mu)\partial_{y_1'}\widehat F .
$$
若轮廓截断后的代表只模指数小量全纯，则用 $\partial_z\widehat F=-i\partial_y\widehat F+\partial_{\bar z}\widehat F$，固定外圈的 Stokes 误差在缩小盒内按同一权仍指数小。在变量替换后的平方范数中，原 $z_1$ 权
$\mu(y_1')^2/2+A_0(x_1')^2$
连同逆乘子恰好只剩 $(\mu/2+A_0)(x_1')^2$，与 $y_1'$ 无关。沿 $-r<y_1'<r$ 用一维 Poincaré 不等式及边带增益，给出
$$
 h\|F\|\le C_0 \mu r\,\|Z_1 F\|+\mathcal R .
\tag{7}
$$
保留的盒宽因子至关重要。先选固定 $r$ 使 $C_0\mu r C<1/2$，再选 $T$，最后取 $h$ 小。(6)–(7) 给 $F$ 指数小，(5) 给 $G$ 同样结论。

## 恢复实相点

在中央截面附近，切向变换 (3) 的自然权与 (6) 在 $(s,z)=(0,0)$ 处相等。两权连续，缩小到一固定邻域即可获得自然权下的联合 $L^2$ 指数增益。按参数一致的切向 FBI 等价性，改用普通切向 Gaussian 后仍如此。再在实法向作普通 Gaussian，近处用 $L^2_s$ 界，较远的截断尾由固定距离和亚指数界控制。因此全变量的零相点有解析微支撑空邻域。各个椭圆变换、有限幂核伸缩及实际增广恢复可逆，结论回到原场。

本证明并不把实位置上的简单零点等同于矩阵椭圆性。它依赖 (1) 的复符号恒等式、纵向演化的实部符号及侧边的开增益，更高次零点不能直接用 (7) 处理。


## 只在零切向动量整除的反例

若把[实截面条件 (1)](section.md)减弱到只在 $\xi=0$ 成立，结论可以失效。取一个切向实变量 $x$、$q=i\sigma+\xi^2$、$\delta=s$，从三角到单边的系数取 $C=x+i(1+2s)\xi$，反向为零。则在 $|s|<1/4$，
$$
 G=0,\qquad
 F=(1+2s)^{-1/2}\exp\big(-(s^2+x^2/(1+2s))/(2h)\big)
$$
满足 $(h\partial_s-h^2\partial_x^2+s)F=0$ 及 $(x+(1+2s)h\partial_x)F=0$。实两端均有增益，中心没有。该例来自局部只读复核，说明为什么[等腰检验](asymmetry.md)必须在变化的复协变量上取行。
