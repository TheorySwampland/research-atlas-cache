# 固定倍率压力积分与整锥剩余谱的矩

Lacia，ising-06。采用[剪切乘子的边界式 (1)–(3)](boundary.md#结论)、[时间平均 (1)–(3)](averaged.md)、[整锥剩余谱 (1)–(7)](spectrum.md)、[奇剪切正损失 (3)–(7)](../pencil/comparison.md)及各自上游候选。两支的权重与[单条切线的模作用和反射式 (1)](../pencil/mirror.md#判别)相同。这里直接在 $H=H_w$ 的两个 Mellin 半轴上比较，容许中心总测度无穷。有限总量时另用 07 [整锥图的两个对数极限](../../20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)。

## 结论

记 $s=3/2-i\xi$，$k(s)=\|\mathcal E_w(s)\|^2$。其与奇压力正谱的准确常数见[谱密度 (1)](frequency.md#结论)。设某对 $0<d_1<d_2$ 满足
$$
           \liminf_{R\to\infty}\int_{d_1R}^{d_2R}
                                  k(3/2-i\xi)d\xi<\infty .          \tag{1}
$$
则[剩余谱稿 (1)](spectrum.md#结论)成立，故有该稿的 $z,\rho$，且
$$
 \boxed{\qquad
          z=0,\qquad
          C_*=\int_0^\infty\alpha(1-e^{-2\pi\alpha})d\rho(\alpha)
                                  <\infty .
       \qquad}                                                      \tag{2}
$$
特别对 $m$ 几乎每一枚切线，整锥标准部分含两份真剪切列。对**每一**对 $0<d_1<d_2$ 都有
$$
  \boxed{\qquad
      \liminf_{R\to\infty}\int_{d_1R}^{d_2R} k(3/2-i\xi)d\xi
                     \ \ge\ C_* \log(d_2/d_1).
        \qquad}                                                     \tag{3}
$$
若 $B>0$，则 $C_*>0$。当 $m$ 有限，(3) 的下极限是极限且取等。故有限总量时只有两种情形，或每段都趋于正无穷，或固定倍率压力积分均按同一个有限常数乘对数宽度趋于极限。这里没有对无穷测度排除只在远处中心出现的额外损失。

## 两个半轴

记 $x=\log(\xi/R)$，$v=R e^x$，$T_R(x)=H(3/2-i v)$，
$$
       S_R^-(x)=H(1/2-i v),\qquad S_R^+(x)=H(1/2+i v).
$$
以下 $S_R=S_R^-$。由[实际差商 (3)](boundary.md#结论)，
$$
 \begin{aligned}
     2\pi v k(3/2-i v)
        &=\sum_{\pm}\int_\mathbb R
                 w_v^\pm(t)\|S_R^\pm(x+t)-T_R(x)\|^2dt,\\
         w_v^\pm(t)&=\frac{e^t}{(e^t\pm1)^2+v^{-2}} .
 \end{aligned}                                                       \tag{4}
$$
当 $v\to\infty$，两份权单调趋于
$$
          w^-(t)=\frac1{4\sinh^2(t/2)},\qquad
          w^+(t)=\frac1{4\cosh^2(t/2)} .
$$

取 $I=(\log d_1,\log d_2)$，沿 (1) 取实现下极限的序列。(4) 的右端在 $x\in I$ 积分后有界。对每个 $I'\Subset I$ 有
$$
                  \int_{I'}\|T_R(x)-S_R(x)\|^2dx=O(R^{-1}).
                                                                    \tag{5}
$$
确实对 $|t|\le 2/R$，$w_v^-(t)\ge c_I R^2$，故
$$
          \int_{x\in I}\int_{|y-x|<2/R}
                         \|T_R(x)-S_R(y)\|^2dy\,dx\le C R^{-2}.
$$
在 $T_R(x),S_R(x)$ 之间插入 $S_R(y),T_R(z)$，平方后对 $y,z$ 在 $x$ 左右各宽 $1/R$ 的段内独立平均。三项分别由上一式乘 $C R$ 控制，得 (5)。这一步避免把变动的内线值直接当成边值。

对有界 $t$ 段，$w_v^-(t)$ 有共同正下界。故 (5)、(4) 给[剩余谱稿 (1)](spectrum.md#结论)中的有界性，可用任一指定的 $\psi_0$，区间取 $I'$ 即可。以下用该稿 (2)–(4)。另外当 $|t|\ge1$，两份 $w_v^\pm$ 都至少 $c e^{-|t|}$。因此
$$
     \int_{I'}\int_\mathbb R
           e^{-|t|}\|S_R^\pm(x+t)-T_R(x)\|^2dt\,dx\le C_{I'} .      \tag{6}
$$

## 穿过宽度为 $\pi$ 的条带

固定实数 $u$ 和 $\epsilon>0$，写
$$
    g_\epsilon(t)=\frac1{\sqrt{4\pi\epsilon}}e^{-t^2/(4\epsilon)},
    \qquad
    B_R^\pm(x,u)=\int g_\epsilon(t-u)
                          (S_R^\pm(x+t)-T_R(x))dt .
$$
负号是先前的边界，正号可从负号用同一解析函数取得，
$$
       B_R^+(x,u)=\int g_\epsilon(t-u-i\pi)
                              (S_R(x+t)-T_R(x))dt .                 \tag{7}
$$
事实上 $H(1/2-iR e^{x+t})$ 在 $0<\Im t<\pi$ 全纯，上边即 $S_R^+(x+\Re t)$。由[Poisson 上盖 (1)](boundary.md#结论)，在 $t=r+iy$ 处其范数至多
$$
                 C\,\frac{(R e^{x+r})^{1/2}+
                                 (R e^{x+r})^{-1/2}}{\sqrt{\sin y}} .
$$
这是将 Poisson 权除以 $(1+\xi^2)^{-1}$ 再取上确界所得。竖边对 $y$ 可积，乘 Gaussian 后在实轴两端趋零。先用有限矩形和闭半平面的局部连续性，再送两条竖边到无穷，得 (7)。两水平边的绝对收敛也由 (5) 前所用的边界平方可积性按 $v=R e^{x+t}$ 换元直接得到。

由 (5) 可在 $B_R^\pm$ 中将基点 $T_R(x)$ 换成 $S_R(x)$，误差在 $L^2(I')$ 趋零。按 (6) 和 Cauchy，可将两枚 Gaussian 窗在实轴先截成光滑紧支，截断误差在此二次空间随截断长大一致趋零。于是[剩余谱下界 (4)](spectrum.md#频带下极限)给
$$
 \begin{aligned}
     \liminf_R\int_{I'}\|B_R^\pm(x,u)\|^2dx
       &\ge |I'|\left(z+\int
          |\gamma_\pm(\alpha)e^{iu\alpha-\epsilon\alpha^2}-1|^2
                                              d\rho(\alpha)\right),\\
      \gamma_-(\alpha)&=1,\qquad \gamma_+(\alpha)=e^{-\pi\alpha}.
 \end{aligned}                                                       \tag{8}
$$
取开区间指标可从下用连续窗逼近。时间窗截断放开时，右侧乘子逐点收敛，原点附近由一次绝对矩给 $C|\alpha|$，远端由窗的一次范数给常数。这里常数可依赖 $u,\epsilon$。故按 (2) 所用的 $\min(1,\alpha^2)$ 可积性取极限。正号中的因子由 (7) 或直接完成平方得到，符号取决于所读的是 $1/2-i v$。

选两枚非负连续紧支测试 $\eta_\pm$，$\eta_\pm\le w^\pm$，其中 $\eta_-$ 在零点邻域为零。由 Jensen，
$$
       \int \eta_\pm(u)\|B_R^\pm(x,u)\|^2du
         \le\int(\eta_\pm*g_\epsilon)(t)
                         \|S_R^\pm(x+t)-T_R(x)\|^2dt .
$$
将右端卷积窗换回 $\eta_\pm$，在 $x\in I'$ 积分后的误差随 $\epsilon\downarrow0$ 一致趋零。确实两窗差乘 $e^{|t|}$ 的一致范数趋零，故可用 (6)。在两份支撑上 $w_v^\pm\to w^\pm$ 一致，沿所取序列先对 $R$ 用 (4)、(8) 及 Fatou，再令 $\epsilon\downarrow0$。最后从下穷尽两份权和 $I$，得到
$$
 \begin{aligned}
  2\pi\liminf_R\int_{d_1R}^{d_2R}k(3/2-i\xi)d\xi
     \ \ge\ |I|\sum_\pm\int w^\pm(t)
          \left(z+\int|\gamma_\pm(\alpha)e^{it\alpha}-1|^2
                                                 d\rho(\alpha)\right)dt .
 \end{aligned}                                                       \tag{9}
$$
这同时解释了基点和两支都必须在取平均之前保留。

## 计算系数

$w^-$ 在零点不可积，故 (1) 强制 $z=0$。由[剩余谱 (3)](spectrum.md#结论)，在共同的满测集上 $P JF=JF$，再由[适配轴的旋转](../pencil/comparison.md#回到整锥)也有另一剪切列。余下两项为
$$
 \begin{aligned}
  \int w^-(t)|e^{it\alpha}-1|^2dt
         &=2(\pi\alpha\coth(\pi\alpha)-1),\\
  \int w^+(t)|e^{-\pi\alpha}e^{it\alpha}-1|^2dt
         &=1+e^{-2\pi\alpha}
                  -2e^{-\pi\alpha}\frac{\pi\alpha}{\sinh(\pi\alpha)} .
 \end{aligned}
$$
首行用 $w^-=\sum_{n\ge1}n e^{-n|t|}$，积分成 $4\sum_{n\ge1}\alpha^2/(n^2+\alpha^2)$，由 $\sinh$ 的乘积对数导数得所写值。次行令 $y=e^t$，由 $\int_0^\infty y^{i\alpha}(1+y)^{-2}dy=|\Gamma(1+i\alpha)|^2$。相加为
$$
                        2\pi\alpha-1+e^{-2\pi\alpha}.
$$
在每对 $\pm\alpha$ 上用[模反射 (2)](spectrum.md#结论)，合计 $2\pi\alpha(1-e^{-2\pi\alpha})$ 对正半轴的 $\rho$ 积分。没有单独积分可能发散的有号一次项。这就证明 (2) 与所用区间的 (3)。换任一区间，若下极限有限可照算，若无穷则自动成立。$B>0$ 时 $z,\rho$ 不可同时为零，故 $C_*>0$。

## 中心总量有限时的极限

以下 $m$ 有限并假定 (1)。记 $J^*J=D I$，这是平均剪切谱平坦性。由 $z=0$，$J$ 的像在标准部分。$L=D_+-D_{\rm g}$ 在任一 $JF$ 上的谱律为 $\|F\|_0^2$ 乘一份有限测度，该测度在 $\alpha\ne0$ 恰为 $\rho$，见[谱投影的压缩 (5)–(6)](spectrum.md#从一枚差得到有界列)。由 (2) 及详细平衡，$L$ 的一阶绝对矩有限，期望为 $C_*\|F\|_0^2$。对紧支光滑 $F$，$JF$ 还在 $D_{\rm g}$ 的算子域，$D_{\rm g}JF=J D_0 F$，其中 $D_0$ 在参考空间生成 $F_t$。故联合谱给 $D_+$ 的一阶绝对矩有限。

令
$$
             f_R=\mathcal S[e^{-iR a}F],\qquad
                         a=(M^2+k^2)/(2b).
$$
[截锥群的显式分解](../pencil/comparison.md#截锥群的比较)及该稿 (3) 给
$$
 \begin{aligned}
   \ell_R(F)&=\int \frac b{2R}\mathscr L(f_R)\frac{db\,dk}b\\
     &=\langle JF,K_R JF\rangle-D\langle F,K_{R,1}F\rangle
                      \ \longrightarrow\ C_*\|F\|_0^2 .
 \end{aligned}                                                       \tag{10}
$$
确实先在固定 $b,k$ 处，(3) 的首项由平坦平均谱等于 $D\|r f_R\|^2$。两个生成元展开后推进、$R a$ 和横动量导数都相消，只剩 $b/(2R)$ 乘上述参考长度平方与真实长度平方之差。所用波在共同生成元域，内部长度高阶矩由投影比较及 $f_R$ 的迅降给出，外部在正紧 $b$ 带用普通微分即可。参考期望趋于 $\langle F,D_0 F\rangle$。真实期望趋于 $\langle JF,D_+JF\rangle$，因为截锥图第一块递增，按[两个非负对数](../pencil/mirror.md#端点对数)分别积分即可，固定一枚初始截锥和极限的期望均有限。

还须从 (10) 恢复每一频带。[频率密度的证明](frequency.md#正谱的识别)给
$$
       \mathscr L(f_R)=2\int |(\mathcal M f_R)(3/2+i\xi)|^2
                                    k(3/2+i\xi)\frac{d\xi}{2\pi}.
$$
对 $q$ 在正紧段上，$M_q=\sqrt{b q}$，有
$$
 \frac{b}{2\pi R}\big|(\mathcal M f_R)(3/2-iR q)\big|^2
               =\frac{M_q}2 |F(b,k,M_q)|^2+O_F(R^{-1}).
                                                                    \tag{11}
$$
确实[正弦 Mellin 式](../pencil/comparison.md#振荡时间的精确换算)的 Gamma 与正弦前因子模平方等于 $R^2q^2+1/4$。余下积分用 $y=\log M$，振幅 $M^{-1/2}F$，相位 $R(q y-(M^2+k^2)/(2b))$，驻点 $M_q$，二阶导数为 $-2Rq$。与[时间平均稿 (10)](averaged.md#回到同一枚-mellin-乘子)同样的单变量计算给 (11)。在包含全部驻点的一枚稍大正紧段外，由分部得到任意逆幂误差，按[频率上盖 (2)](frequency.md#结论)可积去。

对每个固定正紧段，先选 $F$ 使 (11) 主项在一枚外参数小片和该段的直积上有严格正下界。(10)、(11) 及非负性给该段上 $k(3/2-iR q)R\,dq$ 的共同质量上盖。故对任意允许的 $F$，(11) 的误差积分为 $o(1)$。于是
$$
      \int\frac{db\,dk}b\int
             \frac{M_q}2|F(b,k,M_q)|^2 k(3/2-iR q)\,R\,dq
                 \ \longrightarrow\ C_*\|F\|_0^2 .
$$
取 $F=(2/M)^{1/2}\chi(b,k)u(M^2/b)$，$\chi$ 在 $db\,dk/b$ 下归一，因 $dM=M_q\,dq/(2q)$，得这些正测度模糊收敛至 $C_*\,dq/q$。极限测度在每个端点无原子，证 (3) 的等号。

**范围。** 本页只使用一段压力积分的有限下极限，其本身未由一般上界取得。若 (1) 在所有频带失效，只能读到每段积分发散。有限测度证明的 (10) 将两个完整列的期望相减，不能直接移到总量无穷的情形。
