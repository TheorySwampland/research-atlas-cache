# 任意固定内部输入的高频自旋

本端 ising-c4-07，Lacia。取伸缩不变概率、增广网及 [02 带权反向旋转](../../20261211-ising-c4-02-entropy/audit/mixed.md)、[06 质量分辨 (1)](../../20261211-c4-06-exterior-response/scalar/mass.md)、[自旋稿 (2)](spin.md) 的候选输入。$J=MS$，朝向按 $J=bN+kB-aG_{\rm sh}$ 取，$G_{\rm sh}=bY$。本页把 [06 联合读数](../../20261211-c4-06-exterior-response/scalar/spin.md) 的普通范数第一侧推广到任意膨胀向量，证明不经应力的调和波换轴。

## 结论

记 $\mathcal K$ 为内部空间，$\iota:\mathcal K\to\mathcal P$ 为测度的等距膨胀，$X$ 为膨胀位置，$W(\omega,x)=p_\omega(\{x\})$ 是同一标量概率在读出点的权。置
$$
    P_v=\iota^*e^{ivX},\quad
    D_v=(1+M^2/v^2)^{1/2},\quad r_v=D_v^{-2},\quad
    L_v=2J/(v^2+M^2),\qquad v\ge1.
$$
取最小膨胀，或将较大膨胀中所有读数限制在相应闭张成空间。对任意 $F\in\mathcal P$，$f\in C_b([0,1]\times\mathbb R)$，
$$
 \boxed{\quad
        \| f(r_v,L_v)P_v F-P_v(f(W,X)F)\|\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
特别对 $F,H\in\mathcal P$，
$$
     \langle P_v H,f(r_v,L_v)P_vF\rangle
                 \longrightarrow\langle H,W f(W,X)F\rangle .
$$
在正质量比例带中，$W$ 是 $v^2/(v^2+M^2)$ 的极限读数，$X$ 是 $2MS/(v^2+M^2)$ 的极限读数。没有插入 $D_v$ 的普通范数会消掉 $W=0$ 部分。

## 扣除法向速度

取[反向旋转稿](rotation.md#记号及结论)的推进 Gaussian 测试 $u$。临时以 $y$ 为外剖面变量，$H_f=bG(f(Y+\,\cdot\,))$，$G(h)=\mu(h)$。固定一枚紧盒，对其中支撑的光滑复函数 $f$ 设
$$
    l_f(y)=y f(y)-2\int_{-\infty}^y f(s)ds,\qquad
    R_f=[N,H_f]-[a,H_{l_f}] .
$$
$l_f'=yf'-f$，$l_f$ 有界，$R_f$ 先按分布读。对任意正紧 $b$ 带 $I$，有
$$
 \boxed{\quad
 \|\mathbf1_I(b)(1+a/v^2)^{-1/2}R_f u\|
          \le C_{I,u}\big(\|f\|_\infty+\|l_f'\|_2+
                                 \sqrt v\,\|f'\|_2\big).
       \quad}                                                       \tag{2}
$$
常数也允许依赖紧盒。这里的 $v$ 是频率尺度，与物理坐标的纵向变量不同，下文以 $s$ 表纵向积分变量。

逐项说明上盖。固定 $v,f$ 后用 [02 的 (4)–(5)](../../20261211-ising-c4-02-entropy/audit/mixed.md#带权的旋转导数) 同一扩楔、法窗 $\delta$、纵向过渡宽 $\delta$ 和远截断 $1/\delta$。将该处权换成 $(1+a/v^2)^{-1/2}(1+b)^{-1}$。仅在 $\delta\downarrow0$ 后使用所得对 $v,f$ 一致的估计。

* 在[旋转 (5)](rotation.md#反向零旋转) 的局域式中，左侧趋于 $i[N,H_f]u$ 的分布读数。确实局域流作用于扩楔向量收敛到 $H_fu$，作用于其 $N$ 微分同样收敛到 $H_f Nu$，先对紧物理动量的群光滑端测试。微分原始测试只多有限份相同的推进 Gaussian，见该稿 (3)。第一项局域 $K_{l_f}$ 与 $K_{l_f,\delta}u$ 之差在普通范数的上极限受 $C(\|l_f'\|_2+\|l_f\|_\infty)$ 控制。按 [02 混合稿](../../20261211-ising-c4-02-entropy/audit/mixed.md#带权的旋转导数) 的第一项，远端真空波付 $C\|l_f'\|_2$，见[旋转 (4)](rotation.md#两种截断)中 $T_{yv}$ 的估计。更换扩楔截断测试付 $C\delta^{-1}\|l_f\|_\infty\cdot O_u(\delta)$。紧盒使 $\|l_f\|_\infty\le C\|f\|_\infty$。$K_{l_f,\delta}u$ 本身按分布趋于 $i[a,H_{l_f}]u$，故直接扣除，无须为它估计高频法向能量。
* 含 $\delta\zeta'(\delta s)y f(y)T_{uv}$ 的项只付 $C\|yf\|_2$。具体地，真空振幅 $ab$ 在 $\delta a,b/\delta$ 的迅降下吸收，积分 $db\,dM/b$ 一致有界，再取横窗的 Plancherel。其余快速误差对每个固定 $f,v$ 消失。
* 纵向 $s f'(y)T_{vv}$ 的两个半片真空振幅各受 $C|\widehat{f'}(k)|$ 控制。确实与 02 同一证明，对纵向的 $s$ 乘阶跃及远截断作两次分部积分，其二阶导数的一次范数一致有界，正好支付 $b^2$。原始真空质量两列的模平方密度有统一上盖。令 $M=\sqrt b\,z$，则带权平方范数至多
$$
       C\int_0^\infty\frac{db}{\sqrt b(1+b)^2}
          \int_0^\infty\frac{dz}{1+z^2/(2v^2)}
               \int_{\mathbb R}|\widehat{f'}(k)|^2 dk
                  \le C v\|f'\|_2^2 .
$$
    权移过两个有界代表仍有统一常数。按 02 该节的单次与混合平移交换子估计，$(1+a/v^2)(1+b)$ 的图界对 $v\ge1$ 一致，因为法向交换子只多 $v^{-2}$。插值至半阶后取对偶即可。

以上处理均用固定测试的两代表恢复，故恢复过程所含高阶横向导数只乘趋零误差。分布极限及 Hilbert 范数下半连续给带纵向权的上盖，再限于固定正紧带 $I$ 得 (2)。

## 去掉横动量

取 $f_v(y)=e^{ivy}h(y)$，$h$ 光滑紧支。由 $[k,N]=-ia$ 和 $[k,H_f]=-iH_{f'}$，在群光滑测试上
$$
                       [k,R_f]=-iR_{f'} .
$$
确实 $l_{f'}=l_f'-f$，这同时核查法向项的号。(2) 先用于 $u$，再用于 $ku$ 和 $f'_v$，给
$$
     \|\mathbf1_I(1+a/v^2)^{-1/2}R_{f_v}u\|\le C v^{3/2},\qquad
     \|\mathbf1_I(1+a/v^2)^{-1/2} kR_{f_v}u\|\le C v^{5/2}.
$$
这里横移微分后的 $ku$ 是同类测试。$2ba=k^2+M^2$，故在此带内
$$
              D_v^{-2}\le C_I(1+k^2/v^2)(1+a/v^2)^{-1}.
$$
因此
$$
                  \|\mathbf1_I D_v^{-1} R_{f_v}u\|\le C v^{3/2}.     \tag{3}
$$

## 物理空间中的角变量

按 $J=bN+kB-aG_{\rm sh}$ 写
$$
  2J H_{f_v}u=(M^2+k^2)(H_{l_{f_v}}-Y H_{f_v})u+
       2b R_{f_v}u+2b H_{f_v}Nu-2b H_{l_{f_v}} a u+2k B H_{f_v}u .
$$
末三项限在 $I$ 上合计为 $O(v)$，由 $b$ 上盖、推进权一及横移公式。令 $P_{v,h}=H_{y f_v}-Y H_{f_v}$，则
$$
 \boxed{\quad
       \|\mathbf1_I D_v(L_v H_{f_v}u-P_{v,h}u)\|
                            \le C_{I,h,u} v^{-1/2}.
       \quad}                                                       \tag{4}
$$
具体地 $l_{f_v}-y f_v=-2\int_{-\infty}^y f_v$ 的上确界 $O(1/v)$，一次和二次导数分别为 $O(1),O(v)$。对应 $H$ 作用于 $u$ 后，限在 $I$ 上的质量型范数 $O(1)$，由 [02 的内部质量型](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面) 对每个 $Y$ 上的有界乘子及有界一阶导数上盖得到。横动量平方范数即 $k^2$ 作用后的范数至多 $C v$，由横移两次给出。因此这份余项乘 $D_v^{-1}(M^2+k^2)/v^2$ 花费 $O(v^{-1})$。另外
$$
             (k^2-v^2)P_{v,h}u=O_I(v)
$$
于该带，因为在 $Y$ 表示去掉 $e^{ivY}$ 后，剩下的剖面只对 $h(Y+x)$ 微分。$x h(Y+x)$ 的上确界至多 $C(1+|Y|)$，$Y u$ 及所需的两次横移在此带均有界于二次范数。$k=-i\partial_Y$。最后 (3) 支付 $2bR_{f_v}$ 项，即得 (4)。全式可以先在 $M,J$ 有界带及外部群光滑测试验证，再由右端的图估计去带，未断言 $J H_{f_v}u$ 是不带权的普通向量。

## 强极限

先用 $L_v$ 的非实预解式，固定 $z=\pm i$。在 (4) 左乘 $(L_v-z)^{-1}D_v^{-1}$，得到
$$
 \|\mathbf1_I\big((L_v-z)^{-1}(P_{v,h}-zH_{f_v})u
                                    -H_{f_v}u\big)\|\longrightarrow0 .
$$
先限制到任一有界的 $Y$ 带，此式的两个算子在限带后对 $v$ 一致有界，因为 $|x h(Y+x)|\le C(1+|Y|)$。$b,Y$ 皆与 $L_v$ 强交换，故由原始 Gaussian 测试的普通稠密性可换用带内任意输入。去掉公共因子 $b e^{ivY}$，在 $Y=0$ 可读出
$$
       \|(L_v-z)^{-1}P_v((X-z)h(X)\iota w)
                       -P_v(h(X)\iota w)\|\longrightarrow0
                                \qquad(w\in\mathcal K).
$$
严格地说，先取外变量的固定单位张量，$Y$ 支在 $[-\delta,\delta]$，再用 $h(Y+x)$ 与 $xh(Y+x)$ 对 $Y$ 的统一 Lipschitz 界，损失至多 $C\delta\|w\|$，最后 $\delta\to0$。

$(X-z)h(X)\iota w$ 的线性包稠密，因 $h$ 可取任意光滑紧支函数，且最小膨胀由这些向量生成。所以 (1) 已对 $f(r,t)=(t-z)^{-1}$ 成立。对于 $f(r,t)=r$，直接展开平方，三项分别用 [06 质量分辨 (1)](../../20261211-c4-06-exterior-response/scalar/mass.md)，极限相消。由统一有界性和强交换可取和与积，用 Stone–Weierstrass 得到 $[0,1]$ 与实轴一点紧化的乘积上的连续函数。对一般有界连续函数，先取第二变量的紧窗。窗外左端范数由 (1) 已证的补窗公式受对应的膨胀尾控制，膨胀尾由 $F$ 的二次可积性消失。即证 (1)。普通内积的结论再用 06 公式的常数窗即可。

**限制。** (4) 是在原测试上的一致带权近似。(1) 的一般输入只取普通范数，并未给出 $W=0$ 上的能量分布。
