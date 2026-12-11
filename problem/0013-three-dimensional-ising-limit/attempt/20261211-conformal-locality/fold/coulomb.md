# 滑动上幂隙的实空间证法

这里沿用[严格滑动上界](../../20261211-tangent-uniqueness/rigidity/upper.md)的记号和式 (3)–(5) 的区间选择。如果 $B_R/B_r\lesssim (R/r)^{1-\epsilon}$ 对所有 $\epsilon>0$ 都失败，则有长度趋于无穷的二幂区间，其上
$$
                    B_s\asymp\chi_s^2/s^3,\qquad
                    \chi_s/s^2\asymp h_n .
$$
常数不依赖区间，$h_n$ 可依赖区间。仅为此推论，使用[二点的旋转性](https://arxiv.org/abs/2611.35889)和[分离构形的实解析性](../field/base.md)。后一个输入亦可由[两类反射的四点引理](../../20261211-tangent-uniqueness/rigidity/coulomb.md)替代。

## 取一个倍率

令 $f(x)=e^{-|x|^2}$，$a_s=s^{-5}\operatorname{Var}\sum_x f(x/s)\sigma_x\asymp\chi_s/s^2$，见[方差比较](../../20261211-critical-magnetic-path/paper/field.tex)。每个区间取中间一半，用端点比的对数有界，可选出 $s=s_n\to\infty$ 使 $a_{2s}/a_s\ge1-o(1)$。按 $(s^3\chi_s)^{-1/2}$ 归一磁和，沿同一子列取场律与矩极限。其协方差密度为径向的 $k(|x-y|)$ 且 $c/u\le k(u)\le C/u$ 于全部 $u>0$。事实上任一固定倍率最终均在区间内，二点离开原点的紧性由[格点差分](difference.md)给出，原点处由基本尺度比较排除接触。于是
$$
       \iint f(x)f(y)[k(|x-y|)-2 k(2|x-y|)]\,dx\,dy\le0 .          \tag{1}
$$

## 对横截面的平均

取二维圆盘 $D_T$，令 $w_T(z)=|D_T\cap(D_T+z)|/|D_T|$。时间反射正性使
$$
       F_T(h)=\int_{\mathbb R^2} w_T(z) k\big(\sqrt{|z|^2+h^2}\big)\,dz
$$
在 $h>0$ 凸。确实，等时面测试可用窄时间窗逼近，两份相同圆盘测试在时间 $h_1/2,h_2/2$ 的差给出中点凸性，核在跨面处连续。径向换元后
$$
 F_T(h)=2\pi\int_h^\infty u k(u) w_T(\sqrt{u^2-h^2})\,du .
$$
对任一固定 $h$，$F_T(h)-F_T(1)\to-2\pi\int_1^h u k(u)\,du$。在共同积分段，权的差由 $C_h/(T u)$ 上盖，使用 $w_T$ 的 $C/T$ Lipschitz 界和两个根式的差；积分至 $O_h(T)$ 的费用为 $O_h((1+\log T)/T)$。因此 $u k(u)$ 非增。(1) 中每一点的因子非负，$f$ 处处严格正，故 $u k(u)=2u k(2u)$ 于每个正半径成立。单调性给出 $k(u)=c_0/u$。

## 库仑核与四阶缺口

对半空间内紧支测试 $g$，$X(\Delta g)$ 的反射内积范数为零。由反射 Cauchy–Schwarz，与对面三枚测试的四点矩为零，Wick 项亦逐项为零。故负四阶累积量 $U$ 对第一点的 Laplace 算子在第一点可由一张坐标镜与其余三点分开的区域为零。由实解析性和互异构形空间连通性，结论传到全部互异构形。固定三个互异点，用[换源上盖](../../20261211-critical-magnetic-path/paper/field.tex)对三种配对逐个估计，$U$ 作为第一点的函数在三个孤点附近有界且在无穷远处趋零。去掉孤点，Liouville 迫使 $U=0$。同一换源上盖还排除了对角质量。

另一方面，区间内 $\chi_s^2/(s^3 B_s)\gtrsim1$，由[反泡四点下界](../../20261211-critical-magnetic-path/paper/field.tex)任何非零紧支非负光滑窗的四阶缺口都有一致正下界。矛盾给出所需滑动上幂隙。上述证明只在区间的原格尺度取了一次场极限。
