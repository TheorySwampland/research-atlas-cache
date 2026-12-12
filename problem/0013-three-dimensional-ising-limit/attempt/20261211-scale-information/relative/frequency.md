# 非零频率的严格占据下盖

ising-04，Lacia。沿用 [仪器接触 (4)–(7)](rank.md)、[后验核](kernel.md)、[后验平方](square.md)、[结构因子 (1)–(2)](../structure.md) 的题定三维临界磁切线 $X$、$t>0$、$\kappa=tK$ 和候选前提。以下不要求 $S(0)$ 有限或 $P$ 二次可微。$e(q)$ 是相对位移纵谱的 Stieltjes 变换，$E=tP'_-(t)$，$S(q)=E+\widehat H(q)$。$q>0$。令
$$
            r_q=\min(1,1/q),\qquad a(q)=r_q^3\kappa(r_q)^2.
$$

## 陈述

在同一概率律 $Q$ 上取位移得分 $U$、增益 $B$ 和后验平方 $n$。对每个 $\xi=q d\ne0$，$|d|=1$，这五个分量的中心化协方差谱矩阵严格正定。特别，
$$
       \boxed{\qquad
           E-e(q)-\frac{E^2}{S(q)}\ \ge\ c_{X,t}\,a(q)>0 .
       \qquad}                                                      \tag{1}
$$
在高频该量与 $a(q)$ 同阶。更一般，记 $\mathcal V_\xi(v,b)$ 为 $U$ 的三维系数取 $v\in\mathbb C^3$、$B$ 的系数取 $b\in\mathbb C$ 时的谱二次型，则
$$
              \mathcal V_\xi(v,b)\ge c_{X,t}a(q)(q^2|v|^2+|b|^2).
                                                                    \tag{2}
$$
这次读数只用紧支位移，(1) 在零频的极限保留剪切。[去剪切](trace.md) 用到额外的仿射构造。

所有谱二次型均可取同一波包极限。取实光滑紧支 $\psi$，$\int\psi^2=1$，用 $L^{-3/2}e^{i\xi\cdot y}\psi(y/L)$ 乘各自系数作测试，取中心化读数模方期望的极限。$U$ 自身、$B,n$ 的谱分别由 [谱稿](spectrum.md) 与 [后验平方 (2)](square.md) 确定，$U,B$ 的交叉项用 [增益配对 (2)](trace.md)。$U,n$ 的混合项可照 [谱稿的 Fourier 乘子](spectrum.md#fourier-乘子与镜面) 分片，$n$ 可快速局部化而 $U$ 与支撑外读数正交，故两片混合配对有任意负幂上盖，乘各片的 $C^1$ 速度和乘法范数。由此得光滑乘子及波包极限。

## 分离窄窗的试验

用 [接触稿 (4)](rank.md#一份局部散度) 的 $Z_f$，本页取 $\Phi=1$，无需中心化。对实窗 $f,g$ 由极化置
$$
      Z_{f,g}=\tfrac12\big[\delta^f(Y(g))+\delta^g(Y(f))\big].
$$
在原点附近，取 $f,g$ 分别为中心在 $r u/2,-r u/2$ 的光滑非负概率窗，$u$ 为单位向量。每窗按固定形状缩至半径 $\epsilon r$，$0<\epsilon<1/8$ 固定，$r\le1/4$。记 $\mathcal Z=Z_{f,g}$。将 $\mathcal Z$ 按间距 $\ell=4r$ 的格网平移，得到 $\mathcal Z_j$。有
$$
    \left\|\sum_{j\in\ell\mathbb Z^3} c_j\mathcal Z_j\right\|_2^2
                                \le C_\epsilon r^{-6}\sum_j|c_j|^2 \tag{3}
$$
对任意有限组系数成立。用 [散度上盖 (2)](strict.md#独立窗口上的散度)，每组的向量场是 $(Y(g)f+Y(f)g)/2$，自身二次范数平方及导数矩阵的 Hilbert–Schmidt 范数平方分别由 $C_\epsilon r^{-6}$ 上盖。这里 $\|f\|_2+\|g\|_2\le C_\epsilon r^{-3/2}$，固定单位盒内的报告投影二次矩由白噪坐标二次矩乘常数上盖。可先光滑截断坐标再去截断。

以下对无截断平面波写局部配对
$$
          v(y)= q^{-1}a e^{i\xi\cdot y},\qquad w(y)=b e^{i\xi\cdot y},
          \qquad \mathcal P=E_Q\mathcal Z\big(U(v)+B(w)\big).
$$
取紧支截断后送支撑至无穷即可。$U$ 使用 [谱稿 (6)](spectrum.md) 的规则，$B$ 利用 $\mathcal Z$ 与两窄窗外正交及乘法得分的快速局部化。由 (3) 有
$$
                         |\mathcal P|^2
                   \le C_\epsilon r^{-3}\mathcal V_\xi(a/q,b).      \tag{4}
$$
事实上以上述波包和
$$
         L^{-3/2}\ell^3\sum_{j\in\ell\mathbb Z^3}
                       e^{i\xi\cdot j}\psi(j/L)\mathcal Z_j
$$
作复内积。后一项的二次范数平方上极限为至多 $C_\epsilon r^{-3}$。平移后各格点附近的包络趋于 $\psi(j/L)$ 乘同一局部平面波配对，按快速尾先限在固定邻域，黎曼和即给极限 $\mathcal P$。对每个固定的 $r,q$ 先做这一步，不用其余量对频率一致。若另加 $n$ 的系数，(4) 同样适用，因 $n$ 可快速局部化。

## 首项和统一误差

由 [接触稿 (7)](rank.md#紧支化与两标记) 在 $\Phi=1$ 的极化，
$$
   \mathcal P= -G(A_v f,g)-G(f,A_vg)
          +G(wf,g)+G(f,wg)-2[v,P_{f,g}],
      \qquad P_{f,g}=J(f,g)+m(f)m(g) .                              \tag{5}
$$
这里 $G$ 为含剂量的双层同层二点。常平移在第一对项之和与末项都消去，故对 $v$ 可先扣常数 $v(0)$，扣后 $|v(y)-v(0)|\le |a|\,|y|$。假定 $|a|^2+|b|^2=1$。

末项为 $O_\epsilon(r^{\eta'})$，某个 $\eta'>0$ 对所有 $q$ 相同。具体地，$P_{f,g}-\kappa(f,g)$ 在二次范数为 $O(r^\eta)$，由 [核稿 (1)](kernel.md)。在半径 $M$ 的盒内用同一模型的两标记后验矩逼近 $P_{f,g}$，误差在二次范数至多 $C_{\epsilon,N} r^{-2\beta}M^{-N}$。这直接用 [核稿撤远](kernel.md#撤远与两点) 的内边际相对密度比较，所需后验二次矩由 $J\le\kappa$ 和 $m$ 矩支付。先在格胞用 Cauchy 上盖内两窗乘积的后验绝对均值，再用固定窗传递即可。按 [谱稿 (6)](spectrum.md) 从 $M$ 起逐次倍增配对，代价至多
$$
       C_\epsilon r^\eta M^4+C_{\epsilon,N} r^{-2\beta}M^{-N}.
$$
取 $M=r^{-\eta/8}$ 再取 $N$ 充分大。这里 $\beta<3/4$ 是磁幂上端。

第一对项扣常平移后，$A_v f,A_v g$ 的一次范数均为 $O_\epsilon(1)$。由 $G(z)=\kappa(z)+O(|z|^\eta)$，可将 (5) 其余四项中的 $G$ 全换成 $\kappa$，误差 $O_\epsilon(r^\eta)$。在两支分离处对 $\kappa$ 分部积分，得主项为 $f(y)g(z)$ 加权平均下的
$$
 \begin{aligned}
       &(v(y)-v(z))\cdot\nabla\kappa(y-z)\\
       &\quad+\big(\tfrac12(\operatorname{div}v(y)+\operatorname{div}v(z))
                            +w(y)+w(z)\big)\kappa(y-z).
 \end{aligned}
$$
记 $D(r)=r\kappa'(r)/\kappa(r)$。由轴上正 Laplace 表示和滑动幂，有 $0<c\le-D(r)\le C$，且 $|r^2\kappa''(r)|\le C\kappa(r)$。下盖可取固定大 $A$ 使 $\kappa(Ar)\le\kappa(r)/2$，再用凸性。于是对 $qr\le1$，
$$
 \frac{\mathcal P}{\kappa(r)}
      = i a\cdot d+2b+iD(r)(a\cdot u)(d\cdot u)
                 +O(\epsilon+qr)+O_\epsilon(r^{\eta'}/\kappa(r)). \tag{6}
$$
可缩小 $\eta'$。

在正交基 $d,e_1,e_2$ 中依次取 $u=e_1,d,(d+e_1)/\sqrt2,(d+e_2)/\sqrt2$。四个主项的最大绝对值有一致正下界，因为首项给共同常数，扣掉该常数后后三项恢复 $a$ 的全部三个坐标，进而恢复 $b$。先选 $\epsilon$ 小，再取固定小 $\delta$ 和 $r=\delta r_q$。因此 (4) 给 $\mathcal V_\xi(a/q,b)\ge c r^3\kappa(r)^2$，由滑动幂与齐次性得 (2)。仅取纵分量并在 $b$ 上最小化，由 [增益配对 (2)](trace.md) 所得最小值为 $(E-e(q)-E^2/S(q))/4$，证 (1)。

对高频上盖，(1) 左边至多 $S(q)-E$。由 [占据结构因子 (1)](../structure.md) 的正质量表示及 [双镜面余项 (2)](../remainder.md)，其质量测度在 $[0,M]$ 上的总量至多 $C M^{-1}\kappa(1/M)^2$ 对 $M\ge1$ 成立。先代入距离 $1/M$ 即得。对 $M\ge q$ 分二幂档求和，用 $4\beta<3$ 得 $S(q)-E\le C q^{-3}\kappa(1/q)^2$，$q\ge1$。所以高频两边同阶。

## 核平方在每个频率严格正

有
$$
                     \widehat h(q)\ge c_{X,t}a(q)>0.
                                                                    \tag{7}
$$
这里 $h(x-y)=E_Q J(x,y)^2$ 为 [后验平方 (1)](square.md) 的核。不能只凭 $h\ge R^2$ 的空间比较推出 (7)。先在固定有界观察盒 $\Lambda$ 内取大立方 $I$，再用有限格胞近似。取 $\rho=\delta r_q$，$\delta>0$ 固定小，将 $I$ 中的整块边长 $\rho$ 小立方涂成互隔正距的一组，密度至少为 $c\rho^{-3}$ 枚每单位体积。令 $M$ 为乘以 $\mathbf1_I e^{i\xi\cdot y}$ 的算子。$J_\Lambda$ 视为有限格胞空间上的正算子，$M$ 也可先用格胞中心值。

给定报告，再给出所选小立方以外的全部计算自旋。内区后验在各块独立。把这些内条件协方差再对外部计算自旋平均，延拓为块外零的算子 $J_*$。全方差公式给 $0\le J_*\le J_\Lambda$。因此
$$
 \operatorname{Tr}(J_\Lambda M J_\Lambda M^*)
    \ge\operatorname{Tr}(J_* M J_* M^*)
    \ge \tfrac12\sum_B \int_{B^2} J_*(x,y)^2\,dxdy .
$$
首步分别扩大两份正算子，次步用每个块内两位置的相位差小于 $\pi/3$。和式遍历上述立方。乘积核系数按物理体积，取网格极限前积分为格胞和。

对一块 $B$ 的中心半盒两点，给定报告后，另给外部任意计算自旋导致的均值振幅至多 $C\sqrt{\kappa(\rho)}$，用 [任意实场撤远](../../20261211-tangent-uniqueness/entropy/mismatch.md) 与原格全正臂。故全协方差公式给 $J_*(x,y)\ge J_\Lambda(x,y)-C\kappa(\rho)$。另一方面，格胞上 $E_{Q_\Lambda}J_\Lambda$ 是同层二点减异层二点。由 GKS 与 [异层上盖](../gradient/layer.md#全部格宽共用的层间二点界)，它至少为 $\kappa(x-y)-C_t$，这里 $\kappa$ 先用相应格胞核。于是可在中心半盒内留两枚距为 $\epsilon_0\rho$、各自半径为 $\epsilon_0\rho/8$ 的小球，使两点分别落入时的 $E_{Q_\Lambda} J_*(x,y)$ 在平均下至少为 $c\kappa(\rho)$。只需先选 $\epsilon_0$ 充分小，因滑动幂给远离碰撞的这两枚小球间 $\kappa$ 平均至少为 $c'\epsilon_0^{-2\alpha}\kappa(\rho)$，$\alpha>1/2$。固定 $\rho$ 后取细格极限，原格正臂的单位为对应 $\kappa(\rho)$ 的平方根，球间二点的平均按固定窗收敛。用 Jensen 得每块右端期望下极限至少 $c\rho^6\kappa(\rho)^2$。

左端期望按 [核稿](kernel.md#撤远与两点) 的固定域强收敛传格胞至切线。保持 $I$ 固定再送 $\Lambda$ 至无穷，按 [后验平方 (2) 的核识别](square.md#识别两位置平方) 得
$$
               \iint_{I^2}e^{i\xi\cdot(y-z)}h(y-z)\,dy\,dz .
$$
除以 $|I|$，最后送 $I$ 增长，因 $h$ 绝对可积得到 (7)。上盖 $\widehat h(q)\le S(q)-E$ 见 [后验平方 (4)](square.md)。

## 加入后验平方

设在 $\xi\ne0$ 某份谱零向量对应 $v(y)=q^{-1}a e^{i\xi\cdot y}$、$w(y)=b e^{i\xi\cdot y}$ 及 $n$ 的窗 $w'(y)=c e^{i\xi\cdot y}$。按 (4) 的同一证明，和 $\mathcal Z$ 的平面波配对为零。此时 (5) 右边另有
$$
         2 E\int w'(y)J(f,y)J(g,y)\,dy
                             +2 E P_{f,g}D(w')                     \tag{8}
$$
其中 $D=B-n$ 是 [后验平方](square.md) 的散度。这是 [接触稿 (7)](rank.md) 末式的极化。首项由 [后验核上盖 (1)、(3)](kernel.md) 和 Cauchy 得 $O_c(1)$，与窄窗宽度无关。末项的平面波配对由 $D$ 的支撑外正交和 $P_{f,g}$ 的快速局部化逐片求和。用 (5) 之后所述的同一截断，费用为 $O_{\epsilon,c}(r^{\eta'})$，因为 $P_{f,g}$ 可扣常数。故 (8) 除以 $\kappa(r)$ 后趋零。固定 $q$，先送 $r\downarrow0$，再送 $\epsilon\downarrow0$，按 (6) 同样四个方向及 $-D(r)$ 的正下盖，必有 $a=b=0$。

最后可让两枚窄窗相同，取中心为原点。$P_{f,f}$ 的接触误差和快速局部逼近仍成立，因后验方差以 $\kappa$ 的窄窗平均上盖。故 (8) 次项仍趋零。首项趋于 $2c\,\widehat h(q)$，可按 [碰撞稿 (8) 后的二次强极限](rank.md#碰撞) 对窗中心在单位球积分，预先乘以抵消平面波的中心相位，再除以体积。由 (7)，$c=0$。由此得五分量在非零频率全部严格正定。特别 [后验平方 (4)](square.md) 的末两式在所有非零频率严格。

**范围。** 高频阶数只在结构因子减去接触项以后比较。(1) 给出的仍是 $e(q)$ 的上盖。没有将每个频率的严格性当作 [不变平均](average.md) 所缺的相反符号。
