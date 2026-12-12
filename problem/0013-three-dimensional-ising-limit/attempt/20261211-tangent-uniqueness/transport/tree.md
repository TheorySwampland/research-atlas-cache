# 固定倍率的保序分解与共同质量损失

本页把[两层读取](sum.md)、[多支保序分解](../rigidity/partition.md)及[分层损失](../entropy/loss.md)结合。关键是**把每一个分支依赖某一层的部分单独估计**。即使一个分支中某层的磁系数已经极小，其误差仍按这枚小系数支付。由此只用固定倍率分隔相邻读数，不再逐轮扩大倍率。无需两层同一二点，也无需纯幂。

## 结论

用 $\mathcal K$ 表全部方差归一场律切线，$X,Y$ 为独立的两枚，$X_s=X(s\,\cdot)/A_X(s)$，其中 $A_X(s)=\|X(s\,\cdot)(\psi)\|_2$，$\psi$ 为固定参考窗，$Y$ 同理。用[式 (1)](sum.md)的 $1/2<a\le b<3/4$ 和[任意图样的奇投影](../higher/signed.md)。固定一个紧集
$$
        \mathcal C\subset\mathcal K^2,\qquad
        \mathcal C\cap\{(\mu,\mu):\mu\in\mathcal K\}=\varnothing .
$$
给定 $O=(-2,3)^3$ 上两对场 $(X^+,Y^+),(X^-,Y^-)$ 的任意耦合。各对自身的律相对于 $X,Y$ 的乘积律有密度，且密度二范数至多 $M$。假设
$$
             H=X^+-X^-\ge0,\qquad K=Y^+-Y^-\ge0.
$$
按分布理解，所以 $H,K$ 是局部有限正测度。$\mathcal B_\rho$ 为 $[0,1)^3$ 的二幂 $\rho$ 边长剖分。定义
$$
   I_\rho=E\sum_{B\in\mathcal B_\rho}\min\{H(B),K(B)\},\qquad
   J_\rho=E\sum_{B\in\mathcal B_\rho}\sqrt{H(B)K(B)} .
$$
存在 $C<\infty,c>0$，只依赖 $M,\mathcal C$ 与统一输入，使
$$
 \boxed{\quad
  I_\rho+J_\rho\le C e^{-c N_\rho},\quad
  N_\rho=\#\{j\ge0:\rho\le 2^{-j}\le1,\
              (\mathcal L(X_{2^{-j}}),\mathcal L(Y_{2^{-j}}))\in\mathcal C\}.
 \quad}                                                             \tag{1}
$$
特别是，若在正比例的二幂层上保持可区分，则共同量以 $\rho$ 的严格正幂为上盖。价格中没有逐层相加的绝对误差。单位格宽可以换成两个固定正倍数，常数允许依赖其上下界。

## 两个独立坐标的响应

令 $V$ 为只读半径 $r$ 内两份场的平方可积变量，局部坐标中心默认为零。写
$$
 \begin{aligned}
  P_X V&=V-E[V\mid Y],&\quad \alpha(V)&=\mathcal L_X^{\rm far}(E[V\mid X]),\\
  P_Y V&=V-E[V\mid X],& \beta(V)&=\mathcal L_Y^{\rm far}(E[V\mid Y]).
 \end{aligned}
$$
$\mathcal L^{\rm far}$ 是[单层远端系数 (3)](charge.md)。$P_X$ 去掉只读 $Y$ 的项，$P_Y$ 去掉只读 $X$ 的项。两个投影允许共同保留同时依赖两层的部分。平移局部块不改变各自系数。对只读半径 $r$ 的函数，
$$
         |\alpha(V)|\le C A_X(r)^{-1}E|P_X V|,
       \qquad |\beta(V)|\le C A_Y(r)^{-1}E|P_Y V| .                 \tag{2}
$$
还可在右侧以 $E|V|$ 代替。每个系数在对相应层单调时非负，这是原格 FKG 或切线正关联与远端极限的直接推论。

对光滑非负概率窗 $f$ 写 $f_s(z)=s^{-3}f(z/s)$。记 $V(z)$ 为同一规则在 $z$ 点的平移读数，$W=\int f_s(z)V(z)\,dz$。有 $\alpha(W)=\alpha(V)$、$\beta(W)=\beta(V)$。下面的局部估计可同时用于预先指定的有限组 $f$。

**相对平滑估计。** 对 $s\ge C_0r$、某个固定 $\eta>0$，
$$
 \left\|P_XW-\alpha(V) X(f_s)\right\|_2
       \le C_f (r/s)^\eta\frac{A_X(s)}{A_X(r)}\,\|P_X V\|_2 .       \tag{3}
$$
另一层同样成立。特别要注意右边只有 $P_X V$，允许其范数远小于 $V$ 本身。

取非负光滑概率核 $\phi$ 支在单位盒中。令 $U=P_X V-\alpha(V)X(\phi_r)$，于是 $\alpha(U)=0$，$E[U\mid Y]=0$，$\|U\|_2\le C\|P_X V\|_2$。在原格上给定各自距中心 $D/4$ 的边界，$D\gg r$。两份条件密度分别有[奇投影展开](../higher/signed.md)，偏离一的上界为常数乘 $d_X=A_X(D)/A_X(r)$ 与 $d_Y=A_Y(D)/A_Y(r)$。乘积中纯 $Y$ 项被 $E[U\mid Y]=0$ 消去，单独的 $X$ 首项被 $\alpha(U)=0$ 消去。因此条件均值至多
$$
            C \big[d_X(r/D)^{\eta_0}+d_Xd_Y\big] E|U|.
$$
对相距 $D$ 的两处分别这样做，给定两枚缓冲之外后两处独立。缩小 $\eta>0$，使 $\eta\le\min(\eta_0,a)$ 且 $2b+2\eta<3$，得到
$$
  |E[U(0)U(z)]|\le C \|P_X V\|_2^2
      \left(\frac{A_X(D)}{A_X(r)}\right)^2 (r/D)^{2\eta},
                      \qquad |z|_\infty=D\gg r .                    \tag{4}
$$
近处用二阶矩。对两个 $f_s$ 积分，$D\le s$ 时用 $A_X(D)/A_X(s)\le C(s/D)^b$，即得 (3) 中所需阶。将 $\phi_r*f_s$ 换回 $f_s$，均方根代价至多 $C_f (r/s)A_X(s)$，再用 (2)。

上述估计可先在格上对固定有限组柱函数以及取整的平移证明，令格宽沿各自子列趋零。减去的磁系数在格上取实际值，由[远端极限](charge.md)收敛，窗口平移的取整误差趋零。乘积中的两个条件平均可用增加独立副本取联合矩来传递。固定两中心传递 (4) 后再积分。任意平方可积的局部读数由柱函数在略大一圈内逼近，(2) 保证系数也收敛。这一证明不要求两种网格可公度。

## 分支的相对误差不会累积

设 $V$ 关于两层同时翻号为奇，对各层均单调非减。$\alpha=\alpha(V),\beta=\beta(V)$ 均为正。保持下面两条不变量，其中 $C_1$ 是大固定常数，
$$
        \|P_X V\|_2\le C_1\alpha A_X(r),\qquad
        \|P_Y V\|_2\le C_1\beta A_Y(r).                              \tag{5}
$$
取 $s/r$ 大，$W$ 如上。写 $U=X(f_s),\,T=Y(f_s)$，并令
$$
       A=\alpha A_X(s),\quad B=\beta A_Y(s),\quad M_0=\max(A,B).
$$
由 (3)，取 $\delta=C_f C_1(r/s)^\eta$，有
$$
 \|P_X W-\alpha U\|_2\le\delta A,\qquad
 \|P_Y W-\beta T\|_2\le\delta B .                                    \tag{6}
$$
取有界奇函数 $F$，前两阶导数有界，写 $V'=M_0F(W/M_0)$。声称
$$
 \begin{aligned}
 |\alpha(V')-\alpha(M_0 F((\alpha U+\beta T)/M_0))|&\le C\delta\alpha,\\
 |\beta(V')-\beta(M_0 F((\alpha U+\beta T)/M_0))|&\le C\delta\beta.
 \end{aligned}                                                       \tag{7}
$$
此处 $\alpha(\cdot),\beta(\cdot)$ 指线性泛函，单独的 $\alpha,\beta$ 指当前正数。

只证第一式。置 $W_0=E[W\mid Y]$。先用 (6) 第一式把 $W$ 换成 $W_0+\alpha U$，非线性后的一阶范数误差至多 $C\delta A$。由于 $EW=0$，对 (6) 第二式给定 $Y$ 再取条件期望，得 $\|W_0-\beta T\|_2\le\delta B$。把 $W_0$ 换成 $\beta T$ 时，先减掉对 $\alpha(\cdot)$ 无贡献的纯 $Y$ 差。剩余的是混合二阶差分，点态绝对值至多
$$
                \|F''\|_\infty\,|\alpha U|\,|W_0-\beta T|/M_0.
$$
其一阶范数至多 $C\delta AB/M_0\le C\delta A$。在包含整个新支撑的 $C_2s$ 盒内用 (2)，即证 (7)。这里 $C_2$ 只由窗口表确定。

## 单步收缩

按[两层分辨](../entropy/singular.md)的有限覆盖，当 $(\mathcal L(X_s),\mathcal L(Y_s))\in\mathcal C$ 时可从有限表中选 $f,F$，使
$$
   \left|
   \frac{\alpha(M_0 F((\alpha U+\beta T)/M_0))}{\alpha}
       -\frac{\beta(M_0 F((\alpha U+\beta T)/M_0))}{\beta}
   \right|\ge d_*>0 .                                               \tag{8}
$$
这里输入组合的系数为 $A/M_0,B/M_0$。表可取非负光滑概率窗及光滑有界奇函数。确实，将非负小源的质量并入指数强度。用 $\sinh$ 代替指数不改变分子处的奇响应，分母仍用指数期望常数。对 $\sinh$ 作光滑奇截断，误差在某系数趋零时先作该层的差分再用统一指数矩支付，故可同时覆盖两种权比端点。增大 $C_2$ 可令每个分支的新支撑都在 $C_2s$ 内。

取统一的 $\varepsilon_0>0$ 使 $\varepsilon_0\|F'\|_\infty\le1/4$，令
$$
            V_\pm=\tfrac12 W\pm\varepsilon_0 V'.
$$
两支单调、翻号奇、总和 $W$，相对 $W$ 的导数介于 $1/4$ 与 $3/4$。由单调性，其两层远端系数都介于各自父系数的 $1/4$ 与 $3/4$。记分给正支的两种份额为 $p,q$。先固定充分大的 $C_1$，再取倍率 $s/r$ 充分大，则 (7) 和 (8) 给 $|p-q|\ge\varepsilon_0 d_*/2$。从而
$$
 \sum_\pm\sqrt{\alpha(V_\pm)\beta(V_\pm)}
       =\sqrt{\alpha\beta}\,[\sqrt{pq}+\sqrt{(1-p)(1-q)}]
       \le (1-c_*)\sqrt{\alpha\beta}.                               \tag{9}
$$

还须保持 (5)。对给定 $Y$ 后的条件方差，$3/4$-Lipschitz 映射至多把标准差乘 $3/4$。所以
$$
       \|P_X V_\pm\|_2\le\tfrac34\|P_X W\|_2
                   \le C'_f\alpha A_X(s).
$$
最后一步用 (6) 和 $\delta\le1$。新半径 $C_2s$ 与 $s$ 固定可比，且子系数至少为 $\alpha/4$，故只须预先取足够大的 $C_1$。第二层一样。若不作分支，只用 $W$ 平滑，也保持 (5)。

## 从系数到实际耦合的代价

选固定的光滑非负窗 $g$，在 $[0,1]^3$ 上为一，支撑有固定余量落在 $O$。以固定平滑概率核 $\phi$ 开始，初始半径 $r_0=4\rho$，核在半径 $r_0/2$ 内有正下界 $c r_0^{-3}$。输入为 $X+Y$，初始读数 $(X+Y)*\phi_{r_0}$。两个系数均为一，(5) 成立。令
$$
                    L=L_0 e^{-\theta N_\rho},
$$
其中 $L_0$ 为固定小常数。$\theta>0$ 先限为充分小，稍后再固定。取 $m$ 足够大，使相距 $m$ 个二幂层可支付 $C_2$ 和要求的固定倍率。去掉 $r_0$ 附近固定个二幂和大于 $L$ 的尺度。后者只损失 $C+\theta N_\rho/\log 2$ 个读数。按剩余二幂下标模 $m$ 取好尺度数最多的一类，从小到大走完这一类的**所有**层。在好层分支，在其余层只用固定窗平滑。这样各步 $s/r$ 都有固定上下界，最末半径与 $L$ 可比，有至少 $cN_\rho-C$ 个分支层。$N_\rho$ 有界的情形直接增大 (1) 的常数。由 (9)，所有叶节点的系数满足
$$
  \sum_i\alpha_i=\sum_i\beta_i=1,\qquad
               \sum_i\min(\alpha_i,\beta_i)\le C e^{-c_1 N_\rho}.   \tag{10}
$$
$c_1>0$ 统一于充分小的 $\theta$。

将 $\alpha_i\ge\beta_i$ 的叶读数加总为 $T_1$，其余加总为 $T_2$。两者均取 $g$ 加权空间积分。由 (5) 和 (10)，
$$
 \|P_Y T_1\|_2+\|P_X T_2\|_2\le C L^{-b} e^{-c_1 N_\rho}.
$$
同一步的不同节点允许选择不同的窗，故两输出之和未必是初始读数的同一个卷积。不过在 $g$ 积分后，
$$
          \|T_1+T_2-X(g)-Y(g)\|_2\le C_g L^{1-b}.                  \tag{11}
$$
初始磨光误差为 $O_g(\rho)$。其后每步把卷积放到 $g$ 上，$L^1$ 变化至多 $C_gs$。在该层父节点上 $\sum_i\|V_i\|_2\le C r^{-b}$，由 (5)、系数和为一及 $EV_i=0$ 得出。每步代价至多 $C_g s^{1-b}$，按几何级数求和即得 (11)。因两层独立，(11) 分别条件于 $X,Y$ 后再用前式，得到
$$
     \|T_1-X(g)\|_2+\|T_2-Y(g)\|_2
                    \le C_g [L^{1-b}+L^{-b}e^{-c_1N_\rho}].         \tag{12}
$$

现在把两个输入取为 $Z^\pm=X^\pm-Y^\pm$。参考律在第二层翻号下不变，故 (12) 对两份输入的误差均可用密度二范数转到一阶均值。记输出差为 $\Delta T_1,\Delta T_2$，便有
$$
 E[H(g)+K(g)]\le E[|\Delta T_1|+|\Delta T_2|]
                    + C_{g,M}[L^{1-b}+L^{-b}e^{-c_1N_\rho}].
$$
另一方面，单步的两个分支单调且和为其输入，所以对任意两次读数，输出差的绝对值之和恰为输入差的绝对值。经过平滑就用 Jensen 上盖。逐步倒推，把各平滑正核都推给测试窗，每条路径的总位移至多 $C L$。由 $\sup_{|x-y|\le CL}g(x)\le g(y)+C_g L$，
$$
 |\Delta T_1|+|\Delta T_2|
       \le \int [g+C_g L\mathbf1_{O_1}]\,|\phi_{r_0}*(H-K)|,
$$
这里 $O_1\Subset O$ 为固定内区。此倒推只需所有中间测试的同一上盖，不按节点数付费。两正测度在内紧集上的预期质量一致有界，由端点密度二阶界和支撑稍大的正窗得到。故
$$
      E\int g\,\min(\phi_{r_0}*H,\phi_{r_0}*K)
         \le C_{g,M}[L^{1-b}+L^{-b}e^{-c_1 N_\rho}].
$$
每个 $\rho$ 小方上，初始核的内区下界使左端至少支付该方两质量中较小者的固定比例。最后选 $\theta<c_1/(2b)$ 并用 $J_\rho^2\le I_\rho E[H(Q)+K(Q)]$，其中 $Q=[0,1)^3$。这证明 (1)。

## 局限

(1) 的指数依赖于用来分离两律的固定邻域。若两条尺度轨道的差趋零，不能在未给出速率时把这一指数当作统一常数。即使在长期保持分离的情形，反证仍需构造衰减慢于 (1) 的共同质量下盖。等比例同一律时 (8) 对等强度组合必失败，与同格精确匹配相容。
