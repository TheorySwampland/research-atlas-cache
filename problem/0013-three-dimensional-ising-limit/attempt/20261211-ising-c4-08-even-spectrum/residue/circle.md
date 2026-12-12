# 同一实圆盘内外两枚磁点的角频配对

本端 ising-c2-08，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，$K_X(1)=1$。取内菱形增广网，圆盘取 06 [截锥交 (1)][intersect]的外正则版。用 12 [同向极限 (1)–(4)][limit]、[偏心延拓][complex]、[调和导数 (1)–(3)][spin]、t16w [盘外角谱 (1)–(5)][outer]、[单磁质量 (1)–(3)][mass]及各自候选前提。两侧普通实磁点在盘内、盘外，分别只取模四分之一次幂、负四分之一次幂。本文补它们的混合谱和实偏心内点的逐阶上盖。与 t16w [磁权盘外角谱][weight]不同，这里固定单条切线，不在各个尺度改变实际物理单位。

## 同一圆周方向的两侧

取零时面圆盘中心 $(R,0)$，半径 $R$，真空模算子 $\Delta_R$。对 $0<q<1$，从中心沿负 $x$ 轴分别走 $R\sqrt q$ 与 $R/\sqrt q$，得到点 $p_+(q),p_-(q)$。记
$$
       b_R^\pm(q)=\Delta_R^{\pm1/4}X(0,p_\pm(q))\Omega .
$$
先在点所在开域内以实单位质量窗涂抹，按所引点波稿去窗。令 $\Pi_m$ 表绕圆心正向旋转 $\phi$ 时特征 $e^{im\phi}$ 的投影。定义
$$
        A_{m,R}(q)=R q^{-m/2}\Pi_{-m} b_R^+(q),\qquad
        B_{m,R}(q)=R q^{-m/2}\Pi_{-m} b_R^-(q),\qquad m\ge1 .
$$
关于 $y$ 轴向坐标的镜反射 $y\mapsto-y$ 给另一频率符号的相同 Gram 读数。记
$$
         v_t=J_X[e^{-tM_{\rm in}^2}],\qquad n(t)=\|v_{t/2}\|^2,
                   \qquad h=\Lambda^2 .
$$
$M_{\rm in}$ 为磁质量，$h$ 为实际的内部截锥长度平方。沿用 $u_0=t_{\rm phys}-y,\ v_0=t_{\rm phys}+y$ 的旧坐标，$u>0$ 为 $v_0$ 的平移频率，$4a u=M^2+k^2$。写
$$
 \begin{gathered}
      t_p=\frac{1-p}{4u},\qquad T_q=\frac{1/q-1}{4u},
                      \qquad c_u=\frac{2\sqrt\pi}{\sqrt u},\\
      C_u(p,q)=\frac{c_u}{\sqrt{1/q-p}}n(t_p+T_q),\\
      A_u(p,q)=\frac{c_u}{\sqrt{1-pq}}\,
                 \langle e^{u h/2}v_{t_p},e^{u h/2}v_{t_q}\rangle,\\
      B_u(p,q)=\frac{c_u}{\sqrt{1/(pq)-1}}\,
                 \langle e^{-u h/2}v_{T_p},e^{-u h/2}v_{T_q}\rangle .
 \end{gathered}                                                      \tag{1}
$$
后面两个标量核由 12 与 t16w 的极限给出，第一个是本页混合核。$p,q$ 均为实数，$0<p,q<1$。

固定 $0<a<b<\infty$，$m/R^2\in[a,b]$。则有
$$
 \boxed{\begin{aligned}
   \langle A_{m,R}(p),B_{m,R}(q)\rangle
                         &= C_{m/R^2}(p,q)+o(1),\\
   \|A_{m,R}(q)\|^2 &\le C.
 \end{aligned}}                                                       \tag{2}
$$
两式对 $p,q$ 独立在 $(0,1)$ 的内紧集时一致。若 $\varphi$ 为 $[a,b]$ 上连续函数，
$$
 \boxed{\begin{aligned}
   R^{-2}\sum_{aR^2\le m\le bR^2}
       \varphi(m/R^2)\langle A_{m,R}(p),A_{m,R}(q)\rangle
                &\longrightarrow\int_a^b\varphi(u)A_u(p,q)\,du,\\
   R^{-2}\sum_{aR^2\le m\le bR^2}
       \varphi(m/R^2)\langle B_{m,R}(p),B_{m,R}(q)\rangle
                &\longrightarrow\int_a^b\varphi(u)B_u(p,q)\,du .
 \end{aligned}}                                                       \tag{3}
$$
特别每个 $u>0$ 上，三份核合成半正定矩阵核。未由 (3) 把两项各自换成逐阶等式。

## 普通二点中的一份随机游走核

对固定 $0<p,q<1$，内点与外点的两份实窗严格类空。交叉配对中两份模幂直接抵消，
$$
       \langle b_R^+(p),U_R(\phi)b_R^-(q)\rangle
                  =K_X\big(R\sqrt{p+1/q-2\sqrt{p/q}\cos\phi}\big).
                                                                    \tag{4}
$$
$U_R(\phi)$ 为绕中心的实旋转。可先用 $\Delta_R$ 的两端谱截断移槽，去截断后得到两个普通磁窗的真空配对。由固定半径下内外两圆的正距，可用分离核连续性去窗。这里只取真空二点，未将模共轭假设成球反演。

用[磁质量公式][mass]的热表示
$$
        K_X(r)=2\sqrt\pi\int_0^\infty
                  w^{-1/2}e^{-r^2w}n(1/(4w))\,dw .
$$
取 $A>B>0$，令 $P_m(t;A,B)$ 为独立的两枚率 $A,B$ Poisson 过程在时刻 $t$ 的差等于 $m$ 的概率。则
$$
          P_m(t;A,B)
              =e^{-(A+B)t}(A/B)^{m/2} I_m(2t\sqrt{AB}),
$$
$I_m$ 为修正 Bessel 函数，式子由两个 Poisson 系列展开即可。故 (4) 的第 $m$ 阶系数乘 $R^2(pq)^{-m/2}$ 恰为
$$
         2\sqrt\pi R^2\int_0^\infty
            w^{-1/2}n(1/(4w))\,P_m(R^2w;1/q,p)\,dw .                \tag{5}
$$
这也证明交叉系数在每个 $m$ 上严格正，两向量范数均非零。

写 $\Delta=A-B$，$D_\lambda=\sqrt{(A+B+\lambda)^2-4AB}$。对 $m\ge1$ 有
$$
      \int_0^\infty e^{-\lambda t}P_m(t;A,B)\,dt
          =D_\lambda^{-1}
             \left(\frac{2A}{A+B+\lambda+D_\lambda}\right)^m
                    \qquad(\lambda\ge0).
                                                                    \tag{6}
$$
对 $\lambda>0$，取 Fourier 系数即求 $1/(A+B+\lambda-Az-B/z)$ 的单位圆 Laurent 展开，两实根分居内外，按部分分式得到 (6)。再单调送 $\lambda\downarrow0$。因此 $\Delta R^2P_m(R^2w;A,B)dw$ 是概率，均值 $m/(\Delta R^2)+O(R^{-2})$，方差 $O(R^{-2})$。可对 (6) 在零点取两阶右导数。对 $0<\sigma<1$，该概率下的 $w^{-\sigma}$ 期望也一致有界。由 $D_\lambda\ge\Delta$，括号内的因子至多 $(1+\lambda/(2A))^{-1}$，按 $\lambda^{\sigma-1}d\lambda$ 积分给 $C_\sigma R^{2\sigma}\Gamma(m-\sigma)/\Gamma(m)$。上述界在 $A,B$ 有共同上界且 $\Delta$ 有共同正下界时一致，允许 $B\downarrow0$。

因 $0<\delta_-<1/4$，$w^{-1/2} n(1/(4w))$ 在小端至多 $Cw^{-1/2+\delta_-}$，大端有界。用稍高的负次幂去小端，由 (6) 的集中和连续性将 (5) 换成在 $w=(m/R^2)/\Delta$ 处的读数，乘回 $2\sqrt\pi/\Delta$。这就是 (2) 的首式。

## 实偏心内点的逐阶上盖

用 12 [偏心曲线][complex]和[中心角频][spin]的模条带。说明直接用于半径 $R\sqrt q$ 的改变。先将圆心移为零，设 $Z$ 为该点除以 $R$ 后的空间对称矩阵，$Z^2=qI$。在 $z=e^{i\theta},0<\theta<\pi$ 的边界曲线，
$$
        R(zI+Z)(I+zZ)^{-1}
               =R\left(\frac{(1-q)z}{1-qz^2}I+
                                     \frac{1-z^2}{1-qz^2}Z\right).
$$
置 $b_\theta=2\sin\theta/|1-qe^{2i\theta}|$。在边界普通点波与其绕圆心旋转 $\phi$ 的点波间，二点配对为
$$
              K_X\big(R b_\theta
                           \sqrt{1+q^2-2q\cos\phi}\big).
                                                                    \tag{7}
$$
事实上在 $\phi=0$ 时由 12 [双参数公式][spin]得到平方距离 $R^2 b_\theta^2(1-q)^2$，改变实角时额外项为 $2R^2 q b_\theta^2(1-\cos\phi)$。用管内 Lorentz 二点核即可。

圆盘模群保持各角频，模共轭交换两个相反角频，反射的两份边范数相等，由圆周镜反射和 (7) 皆可见。因而可将 12 的条带点波证明投到第 $-m$ 频率，在两实边的范数平方使用 (7) 的 Fourier 系数。具体对模谱有界截断先作条带反射，对固定测试向量用对数 Poisson 上盖。曲线在带中心给 $\Pi_{-m} b_R^+(q)$，两边合并的调和测度为 $d\theta/\pi$。可先在实测点上平滑再去窗，或在 12 已得的条带向量表示上直接作有界角投影。边界粗界由未投影范数给出，在 $\theta$ 两端只有固定负幂，取对数可积。若以实部配对验证反射，要同步取对向角频，不能将反酉看成保单个有向频率。

乘 $R^2 q^{-m}$ 后，(7) 的系数正是
$$
    2\sqrt\pi R^2 b_\theta^{-1}
        \int_0^\infty w^{-1/2} n(b_\theta^2/(4w))
                             P_m(R^2 w;1,q^2)\,dw .
$$
用了前节同一换元。由负次幂上盖和磁质量幂界，该值至多
$$
                C\, b_\theta^{-1}
                      (b_\theta^{-2\delta_-}+b_\theta^{-2\delta_+}) .
$$
这上盖的对数正部可按 $d\theta$ 一致积分，因为 $q$ 在内紧段。故 (2) 第二式成立。这里并未对盘外模幂使用同一上盖，盘外曲线的实支撑条件不同。

## 两侧的角带

写 $b_R(p,q)$ 和 $b_R^-(p,q)$ 分别为 12 [双变量角窗 (2)][limit]及 t16w [盘外复窗 (1)][outer]。这里加号侧的实际点 $b_R^+(q)$ 等于 $b_R(\sqrt q,\sqrt q)$，负号侧的 $b_R^-(q)$ 等于 $b_R^-(1/\sqrt q,1/\sqrt q)$。对 $t>0$ 固定，$R$ 充分大，取
$$
     b_R(e^{-t/R^2},\,q e^{t/R^2}),\qquad
     b_R^-(e^{t/R^2},\,q^{-1}e^{-t/R^2}).
$$
二者分别从相应的实际点虚转同一角
$i(\frac12\log(1/q)-t/R^2)$。两份 $y$ 坐标的公式符号相反，故第一参数要取互逆的指数。其 $\Pi_{-m}$ 分量分别为
$$
              R^{-1}e^{-tm/R^2} A_{m,R}(q),\qquad
              R^{-1}e^{-tm/R^2} B_{m,R}(q).
$$
逐角频由实角酉性和全纯唯一性得到，路径在内盘双圆盘及外盘积半平面内。反向角频连同零频均不放大，其平方和至多是相应真实点的模范数平方。正侧用 12 偏心点的几何上盖，负侧用切楔比较，均为 $O_q(K_X(R))$，故趋零。

在上述点波对内应用两份极限，按 $\varphi(u)=e^{-2tu}$ 便得 (3) 的全正轴版本。常数的核对如下。对 $\alpha=1-p$ 或 $\alpha=p^{-1}-1$，光向外坐标 $u,Y$ 中的普通波为
$$
          \sqrt{2u/\alpha}\ e^{-tu-uY^2/\alpha}v_{\alpha/(4u)}
$$
测度 $du\,dY/u$。再乘 $e^{\pm u(Y^2+h)/2}$，分别得到两侧的极限向量。在内积中对 $Y$ 的 Gaussian 积分给 (1) 中两个分母；交叉配对的两指数相消，给 $C_u(p,q)$。内紧参数移动的版本直接用两份上游的共同界及 Cauchy。对每一有限表取复线性组合，先用正测度及较小衰减率给指数权下的紧性，再由 Laplace 唯一性和极化得 (3)。区间端点没有原子。

## 角带上的互逆截锥

取 $p=q,\ \gamma=1/q>1$。对角带内的任一常数或变系数比较，(1) 的 $2\times2$ 矩阵等于下列两向量的 Gram 矩阵乘 $c_u$，
$$
          (1-q^2)^{-1/4}e^{u h/2}v_{t_q},\qquad
          (q^{-2}-1)^{-1/4}e^{-u h/2}v_{\gamma t_q}.
$$
因为 $\sqrt{(1-q^2)(q^{-2}-1)}=q^{-1}-q$。若一个正长度角带上这两向量以同一个常数成比例，则对 $t=\gamma t_q$ 在正轴的一段有
$$
             e^{-(\gamma-1)h/(4t)}v_t=C v_{t/\gamma}.
$$
实解析性使它对所有 $t>0$ 成立，按[互逆截锥 (2)–(5)](reciprocal.md#从一次-cauchy-等号到单倍率)立即固定。下文的[可变比例](proportion.md)给更弱的要求，[逐阶夹角](alignment.md)则完全不在不同角频之间预先选比例。

[intersect]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[limit]: ../../20261212-ising-12-scale-flow/limit.md
[complex]: ../../20261212-ising-12-scale-flow/complex.md
[spin]: ../../20261212-ising-12-scale-flow/spin.md
[outer]: ../../20261211-conformal-locality/disk/outer.md
[weight]: ../../20261211-conformal-locality/disk/weight.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
