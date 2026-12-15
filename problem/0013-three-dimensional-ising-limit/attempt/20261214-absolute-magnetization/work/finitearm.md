# 在正长度上扣除整笔条带率的误差

接[固定幂的直长表](angle.md)、[接触传递 (3)][transfer]、[单个切口 (1)–(11)][isolated]和[净损失 (1)–(4)][net]的真实零面网、带帽费用、有限词等候选前件。本页对这些稿中用到首斜率的地方另作估计。结论用于任意磁切线，只要求它有一条下述有界表读数的实现列。这里的证明不先把切线当作伸缩固定场。

以 $k=k_\alpha$ 为双边平滑概率核，$0<\alpha<1/4$。$D_*$ 固定如[固定表上界](ceiling.md)。令 $Y_{t_j}\to X$ 是原格归一磁律的一列，$t_j\to\infty$，并假设
$$
                        (k*J_{D_*})(t_j)\le M.                    \tag{1}
$$
在 $X$ 中置
$$
   F_R(a)=d_X(R;a,\infty),\qquad
   L_X(v)=\int_{\mathbb R} k(s)
              \frac{F_{\exp s}(v\exp s)}{v}\,ds,\qquad
   I_X=\int_{\mathbb R}k(s)\exp(s)\, i_X(2\exp s)\,ds .
$$
$F_R$ 在此页的无下标文字中指极限网读数，原格另加 lat。存在固定 $\nu>0$ 使
$$
         \boxed{\qquad L_X(v)\ge I_X-C_M v^\nu,\quad 0<v<1 .\qquad} \tag{2}
$$
只用 $M$、原表及统一的几何前件定常数。特别，低斜率的下盖误差在 $d\log v$ 下可积。

## 只用有限伸长构成局部上盖

由 (1)，对 $0<v<1$ 有
$$
      \int k(s) F_{\exp s}(v\exp s)\,ds\le C_M v^{1-\gamma}.       \tag{3}
$$
在原格上，$J_{D_*}$ 至少是 $j_u$ 在 $0<u<D_*^3$ 上按归一幂密度 $\gamma u^{\gamma-1}/D_*^{3\gamma}$ 的平均。$j_u$ 非增，对 $v<D_*^3$，由密度最小值控制 $\int_0^v j_u\,du$。更大伸长用凹性即可。转到 (3) 先用[内紧探头][transfer]对每一有限第二臂取下盖，再用单调穷尽和 Fatou。因此几乎每个 $R$ 上所有有限伸长的 $F_R$ 都有限，$F_R(0+)=0$。先取可数表及单调性，零处再用 (3) 和单调极限。由[直臂链式][curvature]，仍有
$$
 d_X(R;a,b)=F_R(a)+F_R(b)-F_R(a+b).
$$
其证明只用非负链式和各有限值。$F_R$ 非降凹，$F_R(a)/a$ 非增。这里容许 $F'_{R,+}(0)=\infty$。

记录在[统一费用 (6)][budget]中可取的新的局部上盖。对固定参数 $0<c<C<\infty$，可放宽区间和常数有限次，取
$$
 \begin{split}
     G_X(\rho)&=1+\sum_{j\ge0}
          \int_c^C F_{4^j v\rho}(C 2^j\rho)\,dv ,\\
     \int k(s)G_X(\lambda\exp s)\,ds
        &\le C_M\max(\lambda^\alpha,\lambda^{-\alpha}).            \tag{4}
 \end{split}
$$
第二行由第一行及 (3)，平移 $s$ 付 $(4^j)^\alpha$，级数公比至多 $2^{2\alpha-1+\gamma}<1$。下面说明为何足够替代原先按 $g_{\rm disk}$ 求和的版本。

1. 在[单个切口][isolated]中，周期 $l$、半径 $R$ 的 (4) 右边可直接用 $nF_R(l)$，因为[有限链扣除 (4)–(5)][packing]的精确值为 $nF_R(l)-F_R(nl)$。双色同理，原稿 (7) 的上盖用 $2F_{R_j}(l_j)$ 即够。故原来 (2) 中每个 $l_j c_{R_j}$ 可改为 $F_{R_j}(l_j)$，条带差仍用 $C l_j/R_j$。取 $l_j=2^j l,R_j=4^j R$ 总和由 (4) 的第一行和常数控制，对首半径在固定倍率段中平均选择。可数例外仍在同一次选择中去掉。
2. 在[开口压缩第 1 节][vanish]，首半径从 $R$ 改为 $4^n R$ 时，保留同一开口长度 $l$。$F_{4^{n+j}R}(2^j l)\le F_{4^{n+j}R}(2^{n+j}l)$，所以只取第一行的尾和。条带差按 $4^{-n}$ 消失。在[费用第 2 节][budget]把 $l$ 同时改为 $2^n l$ 时也只是同一尾和。这样各处有限性、消失性及平台上盖都仍有。对指定的固定尺度区间可按积分选择首半径。后续可数个倍率表在几乎每个 $R$ 上同时成立。
3. [局部费用][local]所用的固定平台高度和宽度均按其自身的归一化几何选定。只在最后支付该平台的费用时用到前两步。故[统一费用 (6)][budget]的 $\mathcal G_X$ 可换为 (4) 的 $G_X$。固定几何的二幂加权级数也有限，因为 $\alpha<1$。在[增长稿 (2)–(4)][growth]与真正平臂的比较中，固定短臂用 $F_R(t_0)$ 给出有限上盖就够。因而对每张固定的有限步表仍可先证[同端点等式][central]。代数中所需几何非例外条件保持原稿的选择，只用尺度积分，不假设任意滑动时间平均的遍历性。

## 保留一个正的脉冲步长

取 $a=2R$，$h=\lambda a$，$\lambda$ 为充分小的二幂数。取 $\epsilon=4^{-n}$ 使
$$
              \lambda^{1/8}\le\epsilon<4\lambda^{1/8},\quad
     \tau=\epsilon/4,\qquad (1-2\tau)(1-\eta)=1-\epsilon.
$$
于是 $\eta,\tau$ 均与 $\epsilon$ 可比。用[带帽脉冲第 3 节][guarded]的正反两步 $x,y$，$w=xyyx$，长段为 $x^m y^{2m}x^m$。此节不把 $h$ 在 $\epsilon$ 固定时送零。只对固定表先送 $m\to\infty$。

以下取充分大的绝对常数 $A$ 为二幂数。给出[净损失稿第 1 节][net]的定量版本，
$$
     \mathcal C(w)+|\mathcal I_Z(w)|
       \le 3d_X(R;Ah,Ah)+
               C(\lambda^2/\epsilon)G_X(c_1\epsilon h) .          \tag{5}
$$
$G_X$ 如需不同的有限份归一几何可取和。这里 $A$ **与 $\epsilon$ 无关**。核对这一点，任一合并处撤去标架，左右臂各长至多 $4h$。所留标架的 $|b|\le C h/a,\ |c|\le C h^2/a$，这是沿 $|b'|\le 2/a$ 和 $c'=2b$ 直接积分。将 $b$ 以斜率至多 $1/a$ 的线段退至零，再加同样斜率上限的三角形抵消 $c$，总长至多 $C h$。因此两边的横向支撑在 $[-Ah,Ah]$ 内，$Ah$ 可留固定倍的平直尾。外扩剖面支在离中盘标记至少 $\tau h/2$ 处，横长至多 $C h$，高度至多 $C h^2/a$，可用线性斜坡在长度 $c\tau h$ 内起落。横向坐标可能很短但仍单调，所需高度由标架坐标的绝对上盖给出。有限真臂的包含及两次外扩用[增长稿 (3)、(5)、(6)][growth]和[净损失稿第 1 节][net]的同一有限尾处理，故平臂项只付所列的三次。

局部费用的横向单位取 $\rho=c_1\epsilon h$，$v$ 单位取 $a$，$c_1$ 固定充分小。此时外扩曲线的归一振幅 $O(\lambda^2)$，斜率亦有共同上盖。支撑到端帽及中盘有固定横向余量。相反一边在 $\hat q=a^2/\rho^2$，有固定 $v$ 余量。对小 $\hat q$ 的尾点，原平面尾有 $0<q<a, v=q$，在该坐标中正部有界。带弯度的另一臂在所取的共同图上 $v\le a+C h^2/a$，$q$ 很小时用横距即足以放入局部平台。[净损失稿][net]中比较很小 $q$ 和整枚中盘的式子只扣 $C h^2/a$，此处这个常数也独立，因为只用共同时间函数相对原片的振幅。可取时间延拓时截到端点绝对时间上盖。因而[统一费用 (6)][budget]给
$$
          C G_X(\rho)\frac{h(h^2/a)}{a\rho}
                              \le C(\lambda^2/\epsilon)G_X(\rho).
$$
对 $\mathcal I_Z(w)$ 的紧支改动，长度、高度和端部余量相同，分正负用共同外罩，得到 (5)。

在长段的[带帽压短边 (3)][guarded]中，将实际脉冲先换到平均轮廓的外侧。此步的误差每单位长乘 $a$ 可用
$$
                      C(\lambda^2/\epsilon) G_X(c_2\epsilon a)     \tag{6}
$$
上盖。确实各步的末标架精确相同，在单步坐标下的两个剖面相差 $O(h^2/a)$。对离两头各超过固定倍 $a$ 的区间，以实际轨道的局部标架取 $\rho=c_2\epsilon a$、$v$ 单位 $a$。二次余项的系数至多 $C/(a\eta)$，乘 $\rho^2/a$ 后有共同上盖。用逐个改动处的原始较大背景作上盖，故不需要截断改动自身有一致二阶导。两侧有 $a$ 量级的 $v$ 余量。带平面尾时，按[带帽稿第 2 节][guarded]的 $d_+\ge \eta\,d(p)$ 及 $q\le a\eta/16$ 的估计，$\hat q$ 小时横距有固定正下盖，$\hat v'$ 正部上盖 $C(1+|\hat y'|^2)$，因 $\rho^2/(a^2\eta)$ 有界。这里令 $c_2$ 固定充分小。故改动的物理横长至多 $C(4mh)$，积分费用除总长再乘 $a$ 给 (6)。离两端固定倍 $a$ 以内仍按原证明，允许费用依赖 $\eta,\tau,h$，除以总长后消失。再做[压短边 (5)–(7)][short]的各档，间隔只少 $O(h^2/a)$，可取原共同余量的一半。最后补足的常数依赖固定表，亦只进 $o_m(1)$。于是
$$
   \limsup_m \frac{a\mathcal I_Z(x^m y^{2m}x^m)}{4mh}
      \le -a i_X(a)+C\sqrt\epsilon
                   \sum_{j\ge0}2^{-j}G_X(2^j a\sqrt\epsilon)
                   +C(\lambda^2/\epsilon) G_X(c_2\epsilon a).
                                                                    \tag{7}
$$

## 斜率差吸收短步的三次合并

采用[净损失稿 (4)][net]，只用长段 $\mathcal C\ge0$。写 $b_R(l)=F_R(l)/l$。代入 (5)、(7)，并以 (4) 在 $\log R$ 上作 $k$ 积分，有
$$
    I_X\le L_X(8\lambda)
      +C_A[ L_X(8\lambda)-L_X(4A\lambda)]+ C_M\lambda^{\nu_0}.      \tag{8}
$$
这里 $d_X(R;Ah,Ah)=2Ah[b_R(Ah)-b_R(2Ah)]$，$Ah\ge4h$，所以可把斜率上端改用 $b_R(4h)$。三个误差的上盖依次为
$$
     C_M\lambda^{1-\alpha}\epsilon^{-1-\alpha},\qquad
     C_M\epsilon^{(1-\alpha)/2},\qquad
     C_M\lambda^2\epsilon^{-1-\alpha}.
$$
例如可取 $\nu_0=(1-\alpha)/16$。取 $v=8\lambda,\ T=A/2$，若 $U(v)=(I_X-L_X(v))_+$，则
$$
           U(v)\le \frac{C_A}{1+C_A} U(Tv)+C'_M v^{\nu_0}.
$$
$U\le I_X\le C$。取 $0<\nu<\nu_0$ 使 $\frac{C_A}{1+C_A} T^\nu<1$，迭代到固定长度即得 (2) 的二幂版本。用长度单调可放到所有 $v$。此处不需要 $\lim_{v\downarrow0} L_X(v)$ 有限，故未在 (5) 扔去自身尚未证明可忽略的短臂项。

## 回到原格上的移动口径

取 $D$ 固定，以 $r=\exp t$，有
$$
       J_D(t)\ge j_{D^3}(t)
             \ge F_{r,{\rm lat}}(D r)/D - (D^2/\gamma) J_D(t).
$$
第一式用长度非增。第二式用割线和[口径稿 (5)](aperture.md)对 $F_r(D^3r)$ 的上盖。于是对 (1) 中的同一实现列，由 Fatou、(2) 和[条带率传递][strip]，
$$
            \liminf_j k*(J_D-x)(t_j)\ge -C_M D^\nu                 \tag{9}
$$
（可减小 $\nu$）。若 $k*J_D$ 在取下极限的子列上大于 $1+\|x\|_\infty$，本来就有正下盖；否则 $k*J_{D_*}\le k*J_D$，可取共同 $M$。因而 (9) 对所有晚时刻取下极限都成立。结合[固定幂 (2)](angle.md)，存在 $c_3,C_3>0$，对每个二幂口径 $D$ 有一时刻 $T(D)$，当 $t\ge T(D)$ 时，
$$
   \partial_t K_D(t)\ge c_3[k*(S_D+P_D)](t)-C_3D^\nu .
$$
若 $D$ 在两个相邻所取值之间，对 $J_D$ 用较大口径的下盖即可。进一步在所有满足 $|d(\log D)/dt|\le 1/30$ 的路径上，只要 $t$ 超过当前及上一档所需时刻，
$$
       \boxed{\qquad
             \frac{d}{dt}K_{D(t)}(t)
                   \ge c_4[k*(S_{D(t)}+P_{D(t)})](t)-C_4D(t)^\nu .
               \qquad}                                             \tag{10}
$$
处理 $C D^{1/2} k*J_D$ 时先和主项的 $k*J_D$ 合并，再用 (9)，因 $k*x$ 一致有界。各档时刻可从大口径向小口径累积取最大值，无须给出它们的数值。这一对数可积的负误差允许在足够晚的时间以固定对数速度从一个较大口径走向小口径。

[transfer]: ../../20261214-fixed-point-subtraction/work/transfer.md
[isolated]: ../../20261214-fixed-point-subtraction/work/isolated.md
[packing]: ../../20261214-fixed-point-subtraction/work/packing.md
[vanish]: ../../20261214-fixed-point-subtraction/work/vanish.md
[budget]: ../../20261214-fixed-point-subtraction/work/budget.md
[local]: ../../20261214-fixed-point-subtraction/work/localcost.md
[net]: ../../20261214-fixed-point-subtraction/work/net.md
[curvature]: ../../20261214-fixed-point-subtraction/work/curvature.md
[growth]: ../../20261214-fixed-point-subtraction/work/growth.md
[guarded]: ../../20261214-fixed-point-subtraction/work/guarded.md
[short]: ../../20261214-fixed-point-subtraction/work/shortside.md
[central]: ../../20261214-fixed-point-subtraction/work/central.md
[strip]: ../../20261214-fixed-point-subtraction/work/striprate.md
