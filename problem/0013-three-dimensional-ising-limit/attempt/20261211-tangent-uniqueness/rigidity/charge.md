# 一条外腿的逆协方差源荷

在临界三维最近邻零场自由格使用[活动腿差分稿](difference.md)的记号 $I,F_I,A_I$。奇标数至多为固定 $m$，各标之间的距离比任意。令 $D=D_0=\mathcal F^{-1}(1/g)$ 为全格逆二点，其中 $g$ 不带集合参数时指谱密度，$g(J)=E\sigma_J$。定义
$$
                 \rho_I(x)=(D*F_I)(x),\qquad
                 \lambda_I=\lim_{|y|\to\infty}
                        F_I(y)/G(y-o),\quad o\in I .
$$
后一个极限及 $\lambda_I\asymp_m A_I$ 见[奇块投影][odd]。$D\in\ell^1$，见[随机游走稿](walk.md)。以下范数和距离使用最大范数。设 $R_I=1+\operatorname{diam} I$。

**定理。** 存在 $\nu>0$，使
$$
 \begin{aligned}
             &F_I=G*\rho_I,\qquad \sum_x\rho_I(x)=\lambda_I ,\\
             &\sum_x|\rho_I(x)|\le C_m A_I,\qquad
          |\rho_I(x)|\le C_m A_I\,r^{-3}(R_I/r)^\nu
                          \quad(r=|x-o|\ge16 R_I).                 \tag{1}
 \end{aligned}
$$
更局部地，若某个标 $o$ 到其它标均至少相距 $b$，则
$$
     \sum_{|x-o|\le u}
            |\rho_I(x)-g(I\setminus\{o\})\mathbf1_{\{x=o\}}|
                      \le C_m A_I (u/b)^\nu
                   \quad(1\le u\le b/32).                          \tag{2}
$$
当 $I=\{o\}$ 时源荷就是该点的单位质量。这里使用带符号的总变差，未假定逐项同号。对三标组，(2) 还说明，换成连通四点后，靠近任一标的源荷总变差有严格幂小量。正负号问题与总变差界是两个不同问题。

## 远离标记距离的尺度

固定最近标 $o\in I$，按二幂 $d\le d(x)=1+|x-o|<2d$ 分壳。置
$$
 \begin{aligned}
 C&=\{i\in I:|i-o|\le d\},\quad J=I\setminus C,\\
 a&=1\vee\max_{i\in C}|i-o|,\qquad b=\min_{j\in J}|j-o|,\\
 \zeta(u)&=\min\{1,(a/u)^\beta+(u/b)^\beta\}.
 \end{aligned}
$$
约定 $b=\infty$ 于 $J=\varnothing$。取固定 $\beta\in(0,1)$ 比[奇块投影][odd]在全尺度泡界下的幂小。若 $|C|$ 为奇数，记 $c_*=\lambda_C g(J)$，否则记 $c_*=0$。由 Wick 和投影比较，$0\le c_*\le C_m A_I$。写
$$
                         V(y)=F_I(y)-c_*G(y-o).
$$
有
$$
 \begin{aligned}
 |V(y)|&\le C_m A_I q(d)\zeta(d)
                       &&(|y-x|\le c d),\\
 \sum_{|y-o|\le u}|V(y)|&\le C_m A_I\chi_u\zeta(u)
                       &&(u\ge1).                                 \tag{3}
 \end{aligned}
$$

确实，当 $32a\le v=|y-o|\le b/64$ 时，
$$
                         |V(y)|\le C_m A_I q(v)\zeta(v).
$$
若 $C$ 奇，先按[差分稿 (5)](difference.md)中的跨组配对证明把外组提出，费用至多 $C_m A_I q(v) q(b)/q(v)$。这里内标 $i,j$ 改配的代价至少为 $c q(v)$，活动点到各内标的距离均为 $\asymp v$。然后用[奇块投影 (3)][odd]将 $F_C(y)$ 换为 $\lambda_C G(y-o)$，费用相对 $A_C q(v)$ 至多 $C(a/v)^\beta$。若 $C$ 偶，则所有配对均跨组，仅第一步已足够。外组为空时省略跨组费用。

其余尺度的球和可用 $|V|\le C_m A_I\sum_{i\in I}G(\cdot-i)$，在任意半径 $u$ 的球中每份核的行和至多 $C\chi_u$。对球和按二幂分解，用 $\zeta(v)\lesssim(u/v)^\beta\zeta(u)$ 于 $v\le u$ 以及 $\chi$ 的滑动下指数 $p_->3/2$ 求和，得 (3) 第二式。对首式，当 $x$ 所在尺度不在上述中间范围的固定倍数内部时，$\zeta(d)\gtrsim1$，用 $o$ 为最近标及 Wick 即可。

若 $C=\{o\}$，还可将 (3) 中 $\zeta(u)$ 统一换成 $\min\{1,(u/b)^\beta\}$。此时 $F_C$ 恰等于 $G(\cdot-o)$，在 $y=o$ 两项相消，任意小尺度只需跨组配对那一步。后文亦使用这一改进。

## 逆核的三段求和

记 $s=s(x)$ 为[差分稿 (6)](difference.md)的第二小投影间距。取 $0<\epsilon<2-p_+$，其中 $p_+<2$ 为 $\chi$ 的严格滑动上指数。因 $D*G=\delta_0$，
$$
       \rho_I(x)-c_*\mathbf1_{\{x=o\}}
                 =\sum_z D(z)\big(V(x-z)-V(x)\big).               \tag{4}
$$
这里用 $\sum D=0$，且卷积恒等式由 $D\in\ell^1$ 和 $g$ 可积给出。[逆核估计](walk.md)给每个 $l\ge1$ 有
$$
        \sum_{|z|>l}|D(z)|\lesssim1/\chi_l,\qquad
        \sum_{|z|\le l}|z|^2|D(z)|\lesssim l^2/\chi_l .             \tag{5}
$$
第二项的求和使用严格上指数，有限个短距直接计入常数。

取 $\theta=c_0\sqrt{\zeta(d)}$，$c_0$ 为充分小的固定正数。下列分段估计均省去公共因子 $C_m A_I$。

* 对 $|z|\le\theta s$，$D(z)$ 在各坐标的独立翻号下不变。按翻号平均差值，逐坐标望远镜，费用至多 $C|z|^2$ 乘相应小盒内三个坐标二阶差分的上界。由[差分稿 (6)](difference.md)作用于 $F_I$ 及单腿 $G$，再用 (5)，总量至多
$$
             C q(d)(d/s)^\epsilon\theta^{2-p_+}/\chi_s.
$$
* 对 $\theta s<|z|\le c d$，用 (3) 首式与 (5)，费用至多 $C q(d)\zeta(d)\theta^{-p_+}/\chi_s$。若 $\theta s<1$，前一段没有非零位移，在此用 $\|D\|_1\lesssim\theta^{-p_+}/\chi_s$。
* 对 $|z|>c d$，单个 $V(x)$ 的费用至多 $C q(d)\zeta(d)/\chi_d$。余项在 $|z|\asymp l$ 上用 (3) 球和乘 $\sup |D(z)|\lesssim l^{-3}/\chi_l$，得 $C l^{-3}\zeta(l)$。由 $\zeta(l)\lesssim(l/d)^\beta\zeta(d)$ 对 $l\ge d$ 成立，逐二幂求和给 $C d^{-3}\zeta(d)$。

取 $\alpha=(2-p_+)/2>0$，合并为
$$
 |\rho_I(x)-c_*\mathbf1_{\{x=o\}}|
       \le C_m A_I\, d^{-3}\zeta(d)^\alpha
                                (d/s)^{p_++\epsilon}.              \tag{6}
$$
在 $r=|x-o|\ge16R_I$ 的区域，直接在差分上盖中用与 $d$ 同阶的间距，见[差分稿末段](difference.md#只在两个方向同时靠近投影时付费)。此时 $C=I$，得到 (1) 逐点尾界，$\nu=\alpha\beta$。最近标与事先指定的任一中心相差至多 $\operatorname{diam} I$，固定倍常数可吸收。

## 总变差与总量

对给定最近标和 $d$，$s(x)\asymp s$ 的点至多 $C_m d s^2$ 个。故 (6) 在全壳可和，壳费用至多
$$
              C_m A_I\,\zeta(d)^\alpha
                      \sum_{s\le2d,\ s\ \mathrm{二幂}} (s/d)^{2-p_+-\epsilon}
                  \le C'_m A_I\,\zeta(d)^\alpha .
$$
固定 $o$ 后，集合 $C$ 随 $d$ 改变至多 $m$ 次。在每段 $a,b$ 不变的二幂中，$\zeta(d)^\alpha\le(a/d)^\nu+(d/b)^\nu$，总和一致有界。把格点 $x=o$ 处已减去的有限个质量加回，得到 (1) 的总变差。用 $C=\{o\}$ 的改进在 $d\le1+u$ 求和，即得 (2)。

最后 $G*\rho_I$ 绝对收敛并趋于零。由 (4) 和结合律，$W=F_I-G*\rho_I$ 满足 $D*W=0$，且 $W$ 有界趋零。对任一支在穿孔环面内的光滑测试，先乘 $g$ 后仍是光滑测试，见[穿孔环面导数界](walk.md#全环面的乘子估计)。用所得测试的绝对可和 Fourier 系数与 $D*W$ 配对，得 $\widehat W$ 在穿孔环面上为零。因此 $W$ 的 Fourier 变换支在原点，$W$ 是多项式。其在无穷远消失，故恒为零。

把 $F_I(y)=(G*\rho_I)(y)$ 除以 $G(y-o)$。$|x-o|\le |y-o|/2$ 的部分有一致可和上盖，且对每个固定 $x$ 的核比趋于一，见[单步梯度界](shift.md#层间损失只需在中间大小的窗中测量)。其余部分，记 $r=|y-o|$，$r/2<|x-o|\le2r$ 由尾界和 $C\chi_r$ 行和得 $O_m(A_I q(r)(R_I/r)^\nu)$，更远部分由尾界逐壳求和同样控制。于是极限为 $\sum\rho_I$，与 $\lambda_I$ 的定义相符。

[odd]: ../higher/odd-projection.md
