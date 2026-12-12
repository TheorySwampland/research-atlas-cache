# 推进与多枚余弦的速度由同一圆周概率上盖

ising-max-03，Lacia。2026-12-12 UTC。固定三维最近邻单位耦合、精确临界、零场、无限自由态的一枚实际磁切线，在增广网上去掉真空。用 02 [推进速度 (1)–(4)](../../20261211-ising-c4-02-entropy/front/velocity.md)（d2ac209e）、t16y [全方向传播 (1)、(5)](../../20261211-scale-rigidity/traceprobe/tube.md)（ca6ada9b）及各自的候选输入。只计同一个方向的总传播宽度，不对每个平移单独取最大值。单轴反测 [pole.md](pole.md) 没有这些方向。

## 联合谱上的结论

同期的 06 [单平移 (1)–(6)](../../20261211-c4-06-exterior-response/front/joint.md)（0cbeafa7）已有一枚推进及一枚余弦的宽度、(2) 首式及[零旋转下盖](cone.md)。本页新增的是任意多枚同时移动、同一圆周概率以及 (2) 末式的严格亏损。

沿用 02 的 $P_\lambda$（各方向二次荷的低谱交投影），$Z=\sqrt P$，$D=(D_1,D_2)$ 与 $V=(V_0,\mathbf V)$ 是与 $Z$ 及彼此强对易的速度算子。$V_u=u^0V_0-\mathbf u\cdot\mathbf V$，$u$ 是任意未来因果向量。记联合谱点 $(D,V)$ 的坐标也用上述字母。

每个联合谱点都有一枚圆周概率 $\rho$ 满足
$$
 \boxed{\qquad
    \int n\,d\rho(n)=D,\qquad
    2\sqrt{V_u}\ \le\ \int\sqrt{u^0-\mathbf u\cdot n}\,d\rho(n)
                               \quad\text{同时对所有 }u .
       \qquad}                                                       \tag{1}
$$
$\rho$ 可依赖这个谱点。由此有交换算子的不等式
$$
  \boxed{\qquad
      |4\mathbf V-D|\le 1-4V_0,\qquad
      1-4V_0\ \ge\ \frac{16}{9\pi^2}\,(1-|D|^2).
        \qquad}                                                      \tag{2}
$$
尤其 $V_0=1/4$ 的谱子空间上有 $|D|=1,\ 4\mathbf V=D$。未证明 $V_0$ 饱和。

## 同一门槛上的宽度

记 $Q(n)$ 为光向 $(1,n)$ 所对应的荷，负号的一套用 $-n$ 记方向。取任意 $p\in\mathbb R^2$，令 $U_p(s)=\exp(is\sum p_jK_j)$（推进方向约定与 02 相同）。取有限个未来因果向量 $u_i$ 和数 $\lambda_i\ge0$，置
$$
            T_N=U_p(1/N)\prod_i\cos(\lambda_i\sqrt{H_{u_i}}/N).
$$
$H_u=u^0 E-\mathbf u\cdot\mathbf p_{\rm phys}$。给定 $Z\le x$ 的谱支撑，各 $\sqrt{Q(n)}$ 的上端均至多 $x$，故作完余弦后每个上端分别至多
$$
          x+\frac1{2N}\sum_i\lambda_i
                           \sqrt{u_i^0-\mathbf u_i\cdot n}.
$$
推进 $U_p(1/N)$ 后读出 $Q(n)$，按 t16y (5) 前的实群公式，先把 $(1,n)$ 逆推进为
$$
        \left(1-\frac{p\cdot n}N+O_p(N^{-2})\right)(1,n_N),
                        \qquad n_N=n+O_p(N^{-1}).
$$
所以 $T_N$ 把 $Z\le x$ 送到
$$
      Z\ \le\ x+\frac{\ell(x)+o(1)}N,\qquad
      \ell(x)=\frac12\max_{|n|=1}
           \left[-x p\cdot n+\sum_i\lambda_i
                                   \sqrt{u_i^0-\mathbf u_i\cdot n}\right].
                                                                    \tag{3}
$$
误差对 $x$ 的紧段一致，含零向量的平方根只用一致连续。重点是每一个 $n$ 上先相加，最后才按同一张 $P$ 的定义取最大。

## 相位对宽度的测量

固定 $Z$ 的正紧区间 $I$，取实 $f\in C_c^\infty(0,\infty)$，在 $I$ 的邻域 $f(x)=x$。取单位向量 $v=\mathbf1_I(Z)v$，考察 $\tau$ 的函数
$$
             \chi_N(\tau)=\langle v,e^{-i\tau N f(Z)}
                                       T_N e^{i\tau N f(Z)}v\rangle .
$$
按 $e^{i\tau\xi}$ 表示实频率，(3) 给
$$
            \operatorname{supp}\widehat{\chi_N}
              \subset[-\max_I\ell-o(1),\,\infty).
$$
这是单边支撑。确实 $\xi=N(x_{\rm in}-x_{\rm out})$，在 $I$ 两端夹投影后先分成小段逼近，每对不容许的谱段之间矩阵块为零。固定 $N$ 再细分，可在有界实轴段一致逼近且全轴有共同上盖，故按温和分布取极限。

对固定 $\tau$，按 02 速度 (3) 的强预解极限，以上函数趋于
$$
    \chi(\tau)=\left\langle v,
           e^{i\tau Z p\cdot D/2}
                    \prod_i\cos(\lambda_i\tau\sqrt{V_{u_i}})\ v\right\rangle .
                                                                    \tag{4}
$$
说明这里先把每个因子单独用相同相位共轭。推进项对任意 $p$ 用一根推进轴，负 $\tau$ 也成立，由 (2) 的一次式即可。余弦项用 $\tau^2$ 的缩放和非负谱，平方根后余弦是有界连续函数，故强收敛。极限因子与 $Z$ 对易，可在 $I$ 取 $f'=1$。所有乘积有共同范数界，得 (4) 及温和分布收敛。

由于 (4) 是正测度的 Fourier 反变换，频率包含各个符号的
$$
           \frac x2 p\cdot D+\sum_i\epsilon_i\lambda_i\sqrt{V_{u_i}},
                     \qquad \epsilon_i=\pm1
$$
在联合谱 $Z=x\in\operatorname{int}I$ 上的所有值。严格说，若其中一个值越过下端，可取 $v$ 在该点的充分小联合谱邻域，所有符号项的系数为正，无法相消。取全体负号，收缩 $I$ 至任意 $x>0$，用 (3)，再把 $p$ 换成 $-p/x$，得到
$$
 \boxed{\qquad
     p\cdot D+2\sum_i\lambda_i\sqrt{V_{u_i}}
       \ \le\ \max_{|n|=1}
         \left[p\cdot n+\sum_i\lambda_i\sqrt{u_i^0-\mathbf u_i\cdot n}\right].
       \qquad}                                                       \tag{5}
$$
右边已与 $x$ 无关。去真空后 $Z$ 无零谱投影，正紧段穷尽并取闭包，故此式对全部 $(D,V)$ 联合谱成立。

## 选择圆周概率

固定 $u_i$ 的有限表。把向量
$(n,(\sqrt{u_i^0-\mathbf u_i\cdot n})_i)$ 的闭凸包加上
$\{0\}^2\times(-\infty,0]^k$，其支持函数在 $(p,\lambda)$ 上有限恰要求 $\lambda_i\ge0$。所以 (5) 正是 $(D,(2\sqrt{V_{u_i}})_i)$ 属于此和集。取有限表上的原像概率，再用圆周概率空间的紧性和有限交性质得 (1)。无需选取联合谱点间的可测版本。

由 Jensen，
$4V_u\le u^0-\mathbf u\cdot D$，即 (2) 首式。再对 $u=(1,m)$，$m\in S^1$ 取圆周平均，得到
$$
        1-4V_0\ \ge\
       \int_{S^1}\operatorname{Var}_{\rho}
                   \left(\sqrt{1-m\cdot n}\right)\frac{dm}{2\pi}.
$$
把函数 $\sqrt{1-\cos\theta}$ 的 Fourier 级数只留第一次余弦，其系数为 $-4\sqrt2/(3\pi)$。按 $m$ 的正交性，中心化第一频的平方平均为
$\tfrac12(4\sqrt2/(3\pi))^2 \int|n-D|^2d\rho$，即 (2) 末式。

与 02 [零能磁泛函 (1)–(3)](../../20261211-ising-c4-02-entropy/front/charge.md)（f6cd24d3）接合，所得正测度约束为
$$
         dN-4dN_{V_0}
             \ \ge\ \frac{16}{9\pi^2}
                             \big(dN-dN_{|D|^2}\big).
$$
没有由此证明该单一磁径向空间的任一测度亏损为零，更没有确定跨切线磁矩。

**核验范围。** 候选。自核了逆推进的号、平方根传播因子、相位频率的单侧方向、有限表分离和圆周系数。未复核上游整链，无 Lean 验证。
