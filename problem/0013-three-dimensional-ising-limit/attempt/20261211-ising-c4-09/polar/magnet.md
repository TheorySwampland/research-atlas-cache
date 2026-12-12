# 临界增长的磁化代价与局部接触

本页用[环带磁化 (4)](../annulus.md)、[三次合并损失 (1)][loss]、[滑动幂][pow]及[局部变分 (2)](contact.md)的候选输入。结论不要求零场二点先有纯幂形式。代价可作用在源的支撑上。它允许[保质量微替换 (2)](variation.md)继续给出相同的一阶接触约束。

## 按实际场选取函数

固定实际切线 $X$ 的正倍数。取 $1/2<\alpha\le\beta<3/4$ 为滑动幂的两端，$r_j=B^{-j}$，$g_j=\sqrt{K_X(r_j)}$，$K_j=g_j^2$，$j\in\mathbb Z$。固定足够大的整数 $B$ 使
$$
     2\le g_{j+1}/g_j\le\Lambda,\qquad
     c B^{\alpha l}\le g_{j+l}/g_j\le C B^{\beta l}
                              \quad(l\ge0).
$$
置 $F_j=r_j^{-3}/g_j$。取光滑非负函数 $\psi$，支撑在 $(1/2,2\Lambda)$，在 $[1,\Lambda]$ 上严格正。令
$$
        \Phi(v)=\int_0^v \sum_{j\in\mathbb Z}
                         \frac{F_j}{g_j}\psi(s/g_j)\,ds,\qquad v\ge0.
$$
于是 $\Phi(g_j)\asymp F_j$，在 $s>0$ 有 $s\Phi'(s)\asymp\Phi(s)$，$s^2|\Phi''(s)|\le C\Phi(s)$。由滑动幂，$0<u\le1$ 时
$$
        c u^{p_+}\le\frac{\Phi(us)}{\Phi(s)}\le C u^{p_-},
            \qquad p_-=3/\beta-1>3,\quad p_+=3/\alpha-1<5 .
$$
故原点可补为 $C^2$。若 $K(r)=r^{-2\Delta}$，可直接取 $\Phi(s)=s^{3/\Delta-1}$。

对非负有界紧支窗 $h$，取倾斜均值的密度 $m_h(x)=E_h X(x)$，写
$$
        \Psi(h)=\int_{\mathbb R^3}\Phi(m_h(y))\,dy,\quad
        U(h;x)=\int_{\mathbb R^3}\Phi'(m_h(y))\Gamma_h(x,y)\,dy .
$$
$\Gamma_h$ 为带场截断二点密度。也可在两式中同时限于包含全部源支撑一个固定邻域的有界开集，以下估计保持。

## 统一上盖

对 $3<\chi<p_-$ 有
$$
                 0\le\Psi(h)\le C_\chi |h| .                       \tag{1}
$$
更精确地，取固定二分型 $B$ 进立方网格，在每层宽 $r_j$。对胞 $C$ 写 $Q_C=Q_X(h\mathbf1_C)$、$a_C=g_j Q_C$。有
$$
 \begin{aligned}
      \Psi(h)&\le C_\chi\sum_{j,C}a_C^{\chi-1}Q_C,\\
      \sum_{j,C}a_C^2Q_C&\le C |h|,\qquad \sup_C a_C\le C_0.      \tag{2}
 \end{aligned}
$$
上盖 $a_C\le C_0$ 来自整盒硬钉磁荷。按 GHS 和[合并损失 (1)][loss]，每枚父胞 $C$ 及其子胞 $D$ 有
$$
       K_j Q_C^3\le K_j\sum_{D\subset C}Q_D^3
                              +C_B\Big(\sum_{D\subset C}Q_D-Q_C\Big).
$$
确实任选最大荷子胞，先与次大者合并，损失已控制所有带至少两枚不同标的三次项，常数只依分支数。把第一项求和后利用 $K_j/K_{j+1}\le1/4$ 吸收，括号项望远镜求和至多 $|h|$。最细端的 $K_j\sum_C Q_C^3$ 趋零，因为 $h$ 固定有界。这给第二行。

记 $a_j(y)=g_j Q_X(h\mathbf1_{B_{r_j}(y)})$，球可用最大范数。由[环带磁化 (4)](../annulus.md)及 GHS，$m_h(y)\le C\sum_j g_j a_j(y)$，且 $a_j(y)\le C_0'$。若 $g_l\le m_h(y)<g_{l+1}$，取固定大 $L$，$j<l-L$ 的和至多 $g_l/2$，故
$$
        1\le C \sum_{j\ge l-L}(g_j/g_l)a_j(y)
           \le C_\chi\left(\sum_{j\ge l-L}
                                (F_j/F_l)a_j(y)^\chi\right)^{1/\chi}.
$$
后一步的 Hölder 余因子可和，因 $\beta(\chi+1)<3$。因此 $\Phi(m_h(y))\le C_\chi\sum_{j\ge l-L} F_j a_j(y)^\chi$。当 $m_h(y)=0$ 无须分层。每枚球只与有界多枚同层胞相交，每枚胞对应的球心体积至多 $C r_j^3$。积分得 (2) 第一行。更有尾式
$$
  \int_{\{m_h\ge g_l\}}\Phi(m_h)\le C_\chi |h|\,
         \left(\sup_{j\ge l-L,\ C}a_C\right)^{\chi-3}.              \tag{3}
$$
这里的常数与 $h,l$ 无关。

## 一次替换的额外代价

设 $0\le v\le h$ 光滑，$h$ 亦光滑。沿[保质量微替换](variation.md)所选 $r\downarrow0$，$c_r=\sqrt{K_X(r)}$，$X(r\,\cdot)/c_r\to W$。取固定非负光滑紧支概率窗 $p$。只将 $v$ 替换为质量 $\eta/c_r$、宽 $r$、形状 $p$ 的脉冲，格网间距 $d_r\asymp_{v,\eta}c_r^{-1/3}$，另保留 $h-v$。记所得场 $h_r$。对 $0<\eta\le1$ 有
$$
 \boxed{\quad
    \limsup_{r\downarrow0}\Psi(h_r)
         \le\Psi\!\left(h-v+\eta^{-1}Q_W(\eta p)v\right)
                                      +C_{p,\chi}\eta^{\chi-1}|v| .
       \quad}                                                       \tag{4}
$$
常数不依 $h,v$，各步的逼近速度可依它们。分离窗的读数、磁荷及总质量仍如[局部接触 (5)](contact.md)。$v=0$ 直接成立。

先证有界部分的传递。$m_{h_r}$ 在每个固定紧集上按测度收敛到右边有效场的磁化。给定小 $\tau>0$，从保留场中挖去每个中心周围半径 $\tau d_r$ 的小球。按 DSS，紧集上磁化的 $L^1$ 改动至多 $C |h|_{\infty}O_{v,\eta}(\tau^3)$，只需对被删的场与可积二点卷积。原脉冲和在半径 $\tau^2 d_r$ 内放置等效均匀软源的两份 $1\pm C_{\eta,p}\tau^\gamma$ 修正，按[界面比较 (4)–(5)][replace]依次替换。在全部小球外，FKG 对每一枚观察站适用，故磁化密度也按几乎处处的序被夹住。对上界软源可以直接补回挖掉的场，对下界软源补回的紧集 $L^1$ 误差同前。固定 $\tau$ 时，两份软场均有共同的密度上盖，弱极限为对应的有效场。磁化因而收敛至相应极限。具体地，零场二点近对角可积给磁窗均方收敛和 Wick 一致指数矩，故有弱收敛。逐点收敛还可将一枚观察标记留在 $y$，用[逐点磁矩][point]及 Wick 包络把其余槽积分，每个二点配对使用不同槽。固定 $y$ 的近对角亦一致可积。再送 $\tau\downarrow0$，两份夹逼趋同，小球的总体积也趋零。这同时给出在微替换中确实可用未挖孔的 $h_r$。对任意固定的有界截断 $\min(\Phi,A)$，其积分因此收敛。无穷远外域由 $m_{h_r}(y)\le C|h_r|K_X(|y|)$ 及滑动幂统一可积。

为控制高值，固定 $l$，按 (2) 的逐点证明只用 $j\ge l-L$。记 $w_r$ 为脉冲之和，$a_C(z)=g_jQ_X(z\mathbf1_C)$。由次可加，
$$
      a_C(h_r)^\chi\le 2^{\chi-1}
                          (a_C(h-v)^\chi+a_C(w_r)^\chi).
$$
保留场的这一段和在 $l\to\infty$ 时趋零。对脉冲场有
$$
   \limsup_{l\to\infty}\limsup_{r\downarrow0}
                 \sup_{j\ge l-L,C}a_C(w_r)\le C_p\eta.
$$
若 $r_j\ge d_r$，用格网计数和每脉冲质量，整胞质量至多 $C_{v,\eta} r_j^3$。若 $r\le r_j<d_r$，只碰有界枚，$g_j/c_r$ 有统一上盖。若 $r_j<r$，另得质量比 $O_p((r_j/r)^3)$，可吸收 $g_j/c_r$ 的增长。只用 (3) 会给 $\eta^{\chi-3}$，此处须多保留两次小量。事实上
$$
   \limsup_{l\to\infty}\limsup_{r\downarrow0}
            \sum_{j\ge l-L,C}a_C(w_r)^2 Q_X(w_r\mathbf1_C)
                            \le C_p\eta^2|v|.
$$
对每一层以 $\sup_C a_C(w_r)^2$ 乘 $|w_r|$ 上盖。前述三段分别按 $(g_j r_j^3)^2$、$\eta^2(r/r_j)^{2\alpha}$、$\eta^2(r_j/r)^{6-2\beta}$ 求和，首段随 $l\to\infty$ 消失，其余至多 $C_p\eta^2$。由此得 (4)。

## 放入变分式

用[变分稿](variation.md)的 $g,t,\epsilon,\delta,B_X,D_Y$，另取 $\lambda>0$。以
$$
          J_t^\lambda(g)=B_X(g/t)-D_Y(g)-\delta|g|-\lambda\Psi(g/t)
$$
为目标，$M_t^\lambda$ 为上确界，$M_{0+}^\lambda=\lim_{t\downarrow0}M_t^\lambda$。在[局部接触 (2)](contact.md)中仅把 $H_X$ 换成
$$
                 H_X^\lambda(h;x)=H_X(h;x)+\lambda U(h;x).          \tag{5}
$$
其两项结论仍成立，特别地固定 $ct^2<1$ 时在近极值列上
$$
  \int \left(H_X^\lambda(g_n/t;x)
            -\frac{c t^3\delta}{1-ct^2}\right)_+g_n(x)\,dx
                            \longrightarrow0.                     \tag{6}
$$
这里 $c=A_V/A_W$ 是同一微观模板在 $Y,X$ 两形式中的三次损失比，$V$ 为 $Y$ 的共同近景极限，单位同用 $c_r$。正性源与形状允许照原稿固定。上式中 $ct^2<1$ 后再送 $t$ 到零，近极值指标 $n$ 先取极限。

证明导数一致性。对 $0\le u\le h$，$s\mapsto m_{h+su}(y)$ 在 $\Re s>-1$ 有非负实部，见[正实部证明][pick]。可先对非负紧支测试的磁化用格极限和 Harnack，再对观察站磨光。由逐点磁矩的指数传递，固定实 $s$ 的极限确为磁化密度，故可用正常族取得上述延拓。于是 $|s|\le1/4$ 时一、二阶导数绝对值至多 $C m_h(y)$，且磁化与 $m_h(y)$ 双向可比，零值情形恒零。由 $\Phi$ 的导数上盖及 (1)，$\Psi(h+su)$ 的一、二阶导数均由 $C|h|$ 支付，首导数是 $\int U(h;x)u(x)\,dx$。非负源方向的链式法则与 Fubini 可先在有限区域做，积分由同一上盖控制。

近极大时 $|g_n|\le(1+o(1))/\delta$。局部接触证明的双向变分可原样使用，微替换时 (4) 只新增 $\lambda C_{p,\chi}\eta^{\chi-1}|g_n|/t=o(\eta^2)$，固定 $t$ 下一致。于是得到 (5)–(6)。

## 正的硬端测试

若[单向硬钉序 (1)](order.md)失败，则存在 $\epsilon,\delta,\lambda>0$ 和一组 $D,f$ 使 $M_{0+}^\lambda>0$。此处需先处理 $g/t$ 变大时磁化代价的增长。

先由[变分稿](variation.md)取 $\epsilon,\delta$、一枚固定光滑正窗 $g$ 和某 $d>0$，使对一切小 $t$ 有 $J_t(g)>3d$。取 $0<a<b<1/\sqrt c$，令
$$
         2A_W L=\frac{b^2-a^2}{1-c b^2},
               \qquad \sigma=\sqrt{1+2A_V L}.
$$
用[反复微替换 (1)、(6)](../cascade.md)于 $\sigma g$。对于固定 $a,b$，先固定次数 $N$，每步强度 $\eta=\sqrt{L/N}$。在 $X$ 表初始读数剂量 $1/a$，往内复合时各步实剂量均不超过 $1/a$，总质量可在每一步取原来的 $\sigma |g|$。以 (4) 逐层传递，新增总代价至多 $C_{a,b,p,\chi,g}N\eta^{\chi-1}\to0$。事实上在当前实剂量 $s$ 处每脉冲的强度参数是 $s\eta$，该步整体质量是 $s\sigma|g|$。各步对固定 $N$ 从最细层开始取极限，所用上盖与上一层形状无关。可以同原稿作有限多个读数的对角选取。最后有效 $X$ 剂量是 $1/b$，磁化代价也至多为 $\Psi(g/b)$，由固定光滑窗和剂量收敛即可。故
$$
         M_a^\lambda\ge
           J_b(g)-\delta(\sigma-1)|g|-\lambda\Psi(g/b).            \tag{7}
$$
先取 $b$ 足够小，使对 $0<a<b$ 有 $\delta(\sigma-1)|g|<d$，再取固定 $\lambda>0$ 使末项小于 $d$。得 $M_a^\lambda>d$，证毕。若直接在 $g/t$ 用 (1) 上盖，无法得到固定的 $\lambda>0$。

(6) 使 $U(g_n/t;x)$ 在质量意义下至多为 $O(t^3)$。具体的局部后果见[弱尺度](weak-scale.md)。尚无排除所有近极值列的统一反向估计。

[pow]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[loss]: ../../20261211-scale-rigidity/capacity/loss.md
[replace]: ../../20261211-ising-kac-fold/extremal/capacity.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
