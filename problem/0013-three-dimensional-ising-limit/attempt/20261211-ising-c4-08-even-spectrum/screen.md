# 局域真空向量在远平面上的投影

本端 `ising-c4-08`。采用 t13v 版本 `e906598` 的[圆盘局域代数 (5)](../20261211-ising-kac-fold/modular/wedge.md)、[真面条件赔率 (3)](../20261211-ising-kac-fold/modular/normal.md) 和 t13t 版本 `5f3ffff` 的[严格贴壁臂](../20261211-conformal-locality/surface/arm.md)、[偶混合](../20261211-conformal-locality/field/base.md)。这些为候选输入。下面的纤维估计只用条件赔率和局域代数表示，已核对其二次范数计算。

## 主式

固定任一条实际磁切线，记 $\pi$ 为平面迹律，$\Omega=1$，$\mathcal H=L^2(\pi)$。以 $D_r$ 表平面半宽 $r$ 的正方形，以 $P_A$ 表给定平面区域 $A$ 记录的正交投影。以下 $V_r$ 为半径 $r/2$ 的同心圆盘上的局域代数自伴元作用在 $\Omega$ 上的闭实子空间。也可将圆盘替换为严格位于 $D_r$ 中的开域。

选择 $p>1$ 不超过严格贴壁指数，$d=2\alpha>1$ 为偶混合幂，减小 $p$ 使 $p<d$。对 $z\in V_r$，$s\ge 2r$，有
$$
       \boxed{\quad
       \big\|(P_{D_r^c}-P_{D_s\setminus D_r})z\big\|_2
                               \le C(r/s)^p\|z\|_2 .\quad}           \tag{1}
$$
无中心化或奇偶前提。若 $z$ 中心化且翻号偶，则
$$
        \boxed{\quad \|P_{D_R^c}z\|_2
                                 \le C(r/R)^p\|z\|_2 \quad(R\ge r).\quad}       \tag{2}
$$
中心化翻号奇时相同论证可用任意低于 $p$ 的有效奇混合指数。

## 纤维中的近似常数

先取 $z=J\Omega$，$J=J^*$ 是圆盘局域代数的有界算子。将面记录按 $D_r,D_s\setminus D_r,D_s^c$ 分为 $u,m,v$。给定 $m$，以 $\nu,\rho$ 表 $u,v$ 各自的条件边际。记联合密度为 $\theta_v(u)^2$，即相对于 $\nu\otimes\rho$ 的密度，$\theta_v\ge0$。按 t13v 的[真面条件赔率](../20261211-ising-kac-fold/modular/normal.md#实时间局域算子的实部)，有
$$
           \|\theta_v-1\|_\infty\le C(r/s)^p=:\delta .
$$
该稿的证明允许把内片、外屏都取同心正方形，给定的环带先留在原格上，用严格贴壁臂控制两面，最后传到切线。$s/r$ 有界时 (1) 可直接放大常数。乘上 $\theta$ 把纤维变换到 $L^2(\nu)\otimes L^2(\rho)$，真空向量变为 $\theta$。按 [t13v 乘积表示 (3)](../20261211-ising-kac-fold/modular/split.md)，$J$ 在给定 $m$ 的纤维上有形式 $J_m\otimes I$。面乘法显然有此形式，更新圆盘内部小片的重采样投影所用参考律也在 $D_r$ 内，乘上平方根密度后只剩 $\nu$ 内的参考律换算。

令 $\bar\theta=\int\theta_v\,d\rho(v)$，$F(v)=\langle\theta_v,J_m\theta_v\rangle_{\nu}$。此处内积对第二变量线性。因为 $\int\theta_v^2\,d\nu=1$，$F(v)$ 正是 $P_{D_r^c} z$ 在该纤维的值。对 $\rho$ 均值零的二次可积函数 $b$，可先取实数，有
$$
 \int b(v)F(v)\,d\rho(v)
   =\int b(v)\langle\theta_v-\bar\theta,J_m\theta_v\rangle\,d\rho(v)
     +\left\langle J_m\bar\theta,\int b(v)(\theta_v-\bar\theta)d\rho(v)\right\rangle .
$$
$F$ 为实。注意 $\|J_m\bar\theta\|^2\le\int\|J_m\theta_v\|^2d\rho(v)$，不需要对 $J_m1$ 作同样假设。故右边模至多
$$
             4\delta\|b\|_{2,\rho}
                    \bigg(\int\|J_m\theta_v\|_{2,\nu}^2d\rho(v)\bigg)^{1/2}.
$$
平方后对 $m$ 积分即得 (1)。在有界算子层相减后右边只剩 $\|J\Omega\|_2$，故可传到整个闭实子空间。对局域非自伴算子的两项可分别用 $\|J\Omega\|_2,\|J^*\Omega\|_2$。

## 沿环带求和

对 $R\gg r$，写 $F_s=P_{D_s\setminus D_r} z$，取 $s=2r,4r,\ldots$ 到 $S\asymp R/C_0$，令 $C_0$ 大于偶混合要求的几何常数。由 (1)，
$$
        \|F_{2s}-F_s\|_2\le C(r/s)^p\|z\|_2,\qquad
        \|P_{D_r^c}z-F_S\|_2\le C(r/S)^p\|z\|_2 .
$$
每枚差都是支在 $D_{2s}$ 的中心化翻号偶**经典面函数**。投到 $D_R^c$ 后由单端偶混合再乘 $C(s/R)^d$，初项 $F_{2r}$ 亦同。原本的一次矩配对界可对两个二次单位向量直接使用，复函数分开实虚部。余项用正交投影压缩。按 $d>p$ 求二幂和，再由 $P_{D_R^c}P_{D_r^c}=P_{D_R^c}$ 得 (2)。

## 有正欧氏时间间隔的测试

令 $G$ 为读距面至少 $R$ 的上半空间资料的实或复二次可积函数，$b=E[G\mid \xi]$，$\xi$ 是全平面记录。则对 $0<s<R/C_0$，
$$
             \|(I-P_{D_s^c})b\|_2\le C(s/R)^p\|G\|_2 .             \tag{3}
$$
这是同一贴壁估计的一端版本。给定 $D_s^c$ 上的平面记录后，$D_s$ 和上半空间高处资料的联合密度相对条件边际积偏差至多 $C(s/R)^p$。在原格用[实场端面赔率](../20261211-tangent-uniqueness/box/posterior.md)，固定的底面站在比较中删去，近端只通过第一层进入上半空间。下半空间在给定整面后独立，故比较给定底面图样下的高处记录时，下半空间配分完全消去。把底面以外的上半图按零场计，半宽 $O(s)$ 接线至 $R$ 级外壁，由严格贴壁臂得界。传递时先在有限底片给离散条件，按[片迹强收敛](../20261211-tangent-uniqueness/fk/subplane.md)对可数个非负柱乘积传递。底片可截到 $C R$ 外再递增到整面补集，取半宽 $R/2$ 内的半空间臂，外部可任意接线，故上盖统一。条件鞅收敛及单调类给所述密度比较。对高处记录取条件均值，用条件 Cauchy 后积分即为 (3)。

将 (3) 的幂必要时减小到 $p'<p$。对中心化翻号偶 $z\in V_r$ 得
$$
        \boxed{\quad |\langle z,b\rangle|
               \le C_{p'}(r/R)^{p'}\|z\|_2\|G\|_2
                          \qquad(1<p'<p).\quad}                    \tag{4}
$$
事实上从 $s=r$ 开始，按 $s$ 二倍递增将 $b$ 展成 $(I-P_{D_r^c})b$、$(P_{D_s^c}-P_{D_{2s}^c})b$ 和末项 $P_{D_S^c}b$。每枚差由 (3) 至多 $C(s/R)^p\|G\|_2$，且读 $D_s^c$，与 $z$ 配对可另取 (2) 的因子。总上盖为 $C(r/R)^p(1+\log(R/r))$ 乘两范数。取 $G$ 为高度 $R$ 的面函数，由任意二次测试的对偶性给
$$
                 \|E_R z\|_2\le C_{p'}(r/R)^{p'}\|z\|_2 .          \tag{5}
$$
因此也有 $\|\mathbf1_{[0,1/R]}(D)z\|_2\le e C_{p'}(r/R)^{p'}\|z\|_2$。等式 (5) 中的 $E_R=e^{-RD}$ 是时间半群。实时间定位在一个小菱形的向量经正虚时演化，已获得严格大于一次的衰减。没有对两个任意无界局域算子的乘积给同样的结论。
