# 支撑尺度上磁荷不小的正面源

沿用[逐剂量稿](dose.md)的实际磁切线 $X$、正单位、非负光滑紧支面密度 $f$ 及真实响应 $q,H,B$。使用[远端严格下盖 (6)](remote.md#面源极限)、[折叠反号中转 (1)、(4)](odd-relay.md)、[磁化的近远压缩](derivative.md#近端响应的远侧读数)和 t13t [共面导数 (3)–(5)](../../../20261211-conformal-locality/choice/magnetic/planar.md)等候选输入。记 $K$ 为零场径向二点，$g=\sqrt K$。

## 结论

固定 $\varepsilon>0$，若 $f$ 支在面上半径 $R$ 的圆盘内，且 $g(R)q(f)\ge\varepsilon$，则
$$
    \boxed{\qquad
         B(f)\ge c_\varepsilon q(f)\ge c_\varepsilon H(f).
         \qquad}                                                    \tag{1}
$$
没有局部平方势上盖或剂量上盖。特别容许对一份固定的非零窗在原支撑内把强度送至无穷。

## 有一条腿站在高处

令盘心为零，法向为 $n$，写
$$
    m_f(s)=E_f X(sn),\qquad
    L_f(x,s)=\lim_{h\downarrow0}
                   E_f[T_x(h)T_0(s)]/h,\qquad
    T_x(h)=\tfrac12(X(x+hn)-X(x-hn)).
$$
则对每个 $s>0$，
$$
 \boxed{\quad
        -m'_f(s)=\int f(x)L_f(x,s)\,d^2x,\qquad
        0\le L_f(x,s)\le L_u(x,s)\quad (0\le u\le f).
       \quad}                                                       \tag{2}
$$
这些核只需互离标上的测度版本。第二项由[反号根的单流删除 (1)](../../../20261211-conformal-locality/choice/magnetic/delete.md)，两高度不要求都趋零。第一项可在分离的零场矩中把高点的负法向微分换成对其余面上各点的法向微分之和，用平移不变性。面上任一点的法向微分因镜反射只和高点的反号部分配对。具体地，选定其中一枚 $x$ 后，用 $\frac1h T_x(h)$ 及 $T_0(s)$ 对其余面标积分，即得 $L_f$ 分子相应项。每项的上界用单流删除后完整图的零场普通偶矩，乘 $E[T_x(h)T_0(s)]/h$，在 $s$ 的紧正段上有统一上盖。确实先按反号根删除式把未归一的插入写成余图的零场矩，全部非负，且按 GKS 上盖于全图。这给去掉其余面标碰撞带和 $h\downarrow0$ 的支配。对固定次数可先在 $s$ 的紧段积分导数，再按 Wick 及面二点可积性对次数求和。高点与面正距，$m_f$ 自身的微分也可用[平移壳 (2)](../../../20261211-conformal-locality/local/translation.md#一阶公式)。除以不随 $s$ 改变的配分，得 (2)。

## 两份分配

取 $t=M R$，$M$ 固定充分大。令 $I=[t,2t]$、$J=[4t,8t]$，对 $A=I,J$ 置
$$
     \mu_A(dx)=\frac{f(x)}{K(t)}
                     \left(\int_A L_f(x,s)\,ds\right)d^2x .
$$
则
$$
        |\mu_A|\asymp q(f),\qquad
             \mu_A(E)\le C q(f\mathbf1_E) .                         \tag{3}
$$
确实对 $s\in[t,8t]$，[远端稿 (3)](remote.md#高处重叠的磁响应)的奇部投影给
$$
          m_f(s)=K(s) q(f)
                           +O((R/t)^\gamma K(t)q(f)).
$$
单枚高点用其小壳预测，余项即为 (3) 中的奇部误差乘 $C g(t)$，先在原格算再传递。同式也适用于任一限制 $f\mathbf1_E$，磁荷因子始终保留。由 $K(s)-K(2s)\asymp K(s)$，先取 $M$ 足够大，按 (2) 的积分式得总量结论。对局部上盖先用 $L_f\le L_{f\mathbf1_E}$，再用同一总量计算。

由[高处固定步长 (4)](odd-relay.md#高处的固定步长)，对 $s\in I,u\in J$，$E_f[T_0(s)T_0(u)]\ge c K(t)$。分别在两个高点作一次清洁中转，得
$$
       K_f^\perp(x,y)\ge c L_f(x,s)L_f(y,u)/K(t).
$$
这里两面端先取正高度，两个中转盒都与各端保持固定倍 $t$ 的分离，再除以两端高度积取极限。按 (3) 的定义对 $s,u$ 积分平均，得
$$
      f(x)f(y) K_f^\perp(x,y)\,d^2x\,d^2y
                   \ge c\frac{K(t)}{t^2}\,\mu_I(dx)\mu_J(dy)        \tag{4}
$$
于两标互离处。此处不要求 (3) 的两份测度相同。

## 从远端三标返回保质量伸缩

按[球容量上盖 (4)](../../../20261211-scale-rigidity/capacity/continuum.md#形状无关的比值)及 (3)，对任意面心 $x$ 和 $0<\tau<1$，
$$
         \mu_J(B(x,\tau R))\le C/g(\tau R)
                          \le C'\tau^a/g(R)
                          \le (C'\tau^a/\varepsilon)q(f).
$$
取 $\tau$ 足够小，使其至多为 $|\mu_J|/2$。于是 $\mu_I\otimes\mu_J$ 在 $|x-y|\ge\tau R$ 的总量至少为 $c q(f)^2$。这些点对满足[远端下盖 (6)](remote.md#面源极限)的支撑条件，倍数只依赖 $\varepsilon$。因此由 (4) 和[几何速度 (5)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)
$$
 \begin{aligned}
      2B(f)
         &=\iint |x-y|^2 f(x) f(y)J_f(x,y)\,d^2x\,d^2y\\
         &\ge c_\varepsilon q(f)(\tau R)^2
                  \frac{K(t)}{t^2}\, q(f)^2
          \ge c'_\varepsilon q(f).
 \end{aligned}
$$
即得 (1)。

## 硬屏

令 $C_f=\lim_{l\to\infty}q(l f)$，$f$ 为固定非零正面窗。则对 $\lambda\ge1$，
$$
        C_{f_{\log\lambda}}\ge \lambda^{c_\varepsilon} C_f
             \quad\text{当 }\quad
       \inf_{1\le v\le\lambda} g(vR)C_{f_{\log v}}\ge2\varepsilon .
                                                                    \tag{5}
$$
例如 $f$ 支在半径 $R$ 内，且在半径 $\delta R$ 的一枚盘里有正平台，则对所有 $\lambda\ge1$ 可用同一 $\varepsilon_\delta>0$，由球容量双侧比较。为证 (5)，将[10 端逐剂量上盖](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#直接后果)用于每个 $l f$，得到相应的对数局部等度连续性。固定 $\lambda$ 后 $q(l f_s)\uparrow C_{f_s}$ 于 $0\le s\le\log\lambda$ 一致。故对足够大 $l$，(1) 在该区间以 $\varepsilon$ 为门槛成立，积分后送极限即得。

也可取平面上一条非退化紧连通曲线的逐层窄邻域，以[连通钉集的 Hausdorff 传递](hausdorff.md)取极限。按[加厚稿](saturation.md)中 $d=1$ 的质量选择，任意这类曲线的硬磁荷至少为 $c/g(R)$，其中 $R$ 为其直径。取每级光滑窗的正区包含曲线，并限在该窄邻域内部，饱和值至少为曲线硬荷。具体地，先在内部一枚闭窄邻域施加大剂量，再按[正则测度饱和 (8)](measure.md)及单调性夹住。可以用有限个闭小方块构成的连通覆盖，常数在每级固定后再送剂量。上盖由整个窄邻域的硬荷给出。各尺度下直径与邻域宽度同步改变，故 (5) 给一切这类硬曲线统一的严格正下幂，特别适用于真正的硬线段。

本页排除支撑尺度上具有固定磁荷份额的深饱和窗使 $B/H$ 趋零。直径很大或分成许多相隔甚远的强子窗时，尚需处理多尺度接合。
