# 磁点的向量内函数和全部有限竖线的无权积分

本端 ising-c2-08，Lacia。取[截锥的对数平均](logarithm.md)的三维临界 Ising 模型、单位距二点和内菱形增广网。候选输入为 t16w [磁质量和长度支撑 (1)–(3)][mass]、[单条线段 (1)][segment]，02 [一侧截锥一阶差 (5)][cap]、[实线段 (1)–(3)][real]、[小幂回归 (1)–(3)][weight]、[有限表包络 (3)][average]和[端点平衡 (6)–(7)][return]，单条等号可用[互逆截锥 (1)](reciprocal.md)。以下内函数的自变量是磁测试点的参数，与 03 [质量内函数 (1)](../../20261211-ising-c4-03-even-channel/support/inner.md)的对数质量轴不同。

## 结果

写 $P_X(r,w)$ 为单条线段稿的双原函数，
$$
        P_s(X)=P_X(1,1/2+is)\qquad(s\in\mathbb R).
$$
在非固定集非空时，取 02 所选的同一份非零不变 Radon 测度 $m_*$，不要求总质量有限。则对任意有限 $s$，
$$
 \boxed{\qquad
              0<\int P_s(X)\,dm_*(X)<\infty .
 \qquad}                                                            \tag{1}
$$
这是**无权**积分，正负部各自有限。并且有固定 $0<p_0<1$，使每个 $L<\infty$ 和非负整数 $j$ 满足
$$
         \int \sup_{|s|\le L}|\partial_s^j P_s(X)|^{p_0}\,dm_*(X)
                                <\infty .                           \tag{2}
$$
同样可在该段的某个复开邻域内取上确界，宽度允许依赖 $L$。因此 $s\mapsto\int P_s\,dm_*$ 在整条实轴局部实解析。02 [有限竖线 (2)–(4)][finite]先前给了可变权下的严格正性，允许正无穷，02 实线段稿给了中点的一段绝对可积性。这里用一个非负平方把中点控制传到整条竖线的每个有限段。未得大参数下的次线性增长。

## 半平面的内函数

用 $2du\,dv-dy^2$，取 $u,v>0,\ R=2\sqrt{2uv}$。$\Psi$ 为管内磁点波，$a,b$ 为两个正平移动量，$Q=b(Y^2+h)$。置
$$
   \begin{aligned}
     \chi_X(z)&=e^{-izQ/(2u)}
                   \Psi\left(\frac{iu}{1-iz},iv,0\right),\\
     g_X(t)&=\log K_X(R/\sqrt{1+t^2}),\\
     \log O_X(z)&=\frac{1}{2\pi i}\int_{\mathbb R}
          \left(\frac1{t-z}-\frac{t}{1+t^2}\right)g_X(t)\,dt,
                                \qquad \Im z>0,\\
     S_X(z)&=\chi_X(z)/O_X(z).
   \end{aligned}                                                      \tag{3}
$$
$\chi_X$ 在 $\Im z>-1$ 全纯。$S_X$ 在上半平面为收缩，实边界处处单位范数，且局部可全纯穿过实轴。任意有限实段及固定 $R$ 正紧段上，范数和各阶导数上盖可对切线一致。对 $d>0$，
$$
       \|S_X(id)\|^2=
         \frac{F_{q,X}(r)}{B_{q,X}^{\rm geom}(r)},\qquad
          q=\frac{1-d}{1+d},\qquad r=\frac R{1+d}.
                                                                    \tag{4}
$$
这里 $d$ 为高度，不是磁维数。$F,B^{\rm geom}$ 见[对数稿 (4)](logarithm.md#未来截锥的偏心点)。由 (3)，$|O_X(t)|^2=K_X(R/\sqrt{1+t^2})$，正虚轴上的模平方通过 $t=d e^{-y}$ 改元即得 (4) 的分母。分子直接用真实截锥公式。

给出半平面的增长细节。按 $b,k$ 分解，令
$$
             t_0=u/(2b),\qquad \lambda=1-iz,\qquad
             v_w=J_X[e^{-wm^2}].
$$
横向作用对 $e^{-t_0 k^2/\lambda}$ 算出 $\sqrt\lambda\,e^{-t_0 k^2}$，因 $1+4iz b t_0/(2u\lambda)=1/\lambda$，平方根从一连续选取。内部余下
$$
                 e^{(\lambda-1)h/(4t_0)}v_{t_0/\lambda}.
$$
增长端的实长度指数与允许的 $\Re\lambda/(4t_0)$ 相差 $1/(4t_0)$，故可按[热波的域](critical.md#热波的域)延拓。在 $\Re\lambda\ge1$ 时普通范数有上盖
$$
               C(1+|\lambda|)^N
                       (t_0^{-\delta_-/2}+t_0^{-\delta_+/2}).
$$
具体在余弦变量 $\ell/\sqrt{t_0}$ 上用宽 $h_0=(1+|\lambda|)^{-1}$ 的光滑分片。原像核为常数乘 $\sqrt\lambda\exp(-\lambda(\ell/\sqrt{t_0})^2/4)$。片中心为 $r\ge0$ 时，支撑允许乘的增长指数在平方范数开方后至多 $e^{(\Re\lambda-1)(r+2h_0)^2/4}$，合并原衰减可用 $C e^{-r^2/8}$ 控制。对原像作有限次分部给任意固定的 $(1+\sqrt{t_0}m)^{-N_0}$，只多付 $1+r$ 和 $1+|\lambda|$ 的固定幂。用磁质量上盖并对片求和即得。积分外部 $e^{-bv}\sqrt\lambda e^{-t_0k^2}$ 后，$b$ 小端有横积的 $b^{1/2}$ 增益，大端有固定指数，故为普通向量的多项式上盖。其它内紧片上同法有界，$\Re\lambda<1$ 时还可直接删衰减因子。可先在 $Q$ 有界谱带及有界 $b$ 带上取全纯配对，再按上述界去带。

因 $\inf g_X=\log K_X(R)$，$|O_X|$ 在上半平面有正下界，$S_X$ 亦至多多项式增长。实轴单位范数由管内点波及酉性得到。对每一标量配对除以 $(1-i\varepsilon z)^N$ 取 $N$ 足够大，大半圆上趋零，去 $\varepsilon$ 即得收缩性。在每枚有限实段，$g_X$ 有一致的局部全纯延拓，因磁二点的右半面 Laplace 表示及正紧段的共同下盖。故 $\log O_X$ 也可局部延拓，按实部给定的 Schwarz 反射即可。其局部一致界可将积分分为近处去掉 $g_X(\Re z)$ 的一次差及远处的对数增长部分。由 Cauchy 即得导数界。

## 每个实边点上的同一平方

记 $y\in\mathbb R$，定义实数
$$
 \boxed{\qquad
   k_X(R,y)=-i\langle S_X(y),S_X'(y)\rangle
         =\frac1{2\pi}\int_{\mathbb R}
                 \frac{\|S_X(t)-S_X(y)\|^2}{(t-y)^2}\,dt\ge0 .
 \qquad}                                                            \tag{5}
$$
内积右线性。用 $S_X$ 的 Poisson 平均表示，将
$2(1-\Re\langle S_X(y),S_X(y+i\eta)\rangle)$ 除以 $\eta$，在 $\eta\downarrow0$ 时由一阶光滑性和有界性控制差的平方即可。任意一个 $y$ 上取零，整条边界恒定，因而上半面也恒定。由 (4) 和[一枚未来截锥的等号](logarithm.md#一枚未来截锥的等号)，$X$ 是整场固定点。也可只用[互逆判据](reciprocal.md#单条切线上的结论)，因为此时 $\chi_X(z)$ 在整个 $\Im z>-1$ 的解析延拓中共线，取 $z=\pm i/2$ 给相应 Cauchy 等号。反向由固定点时 (4) 取一和最大模原理。这里对非固定切线的**每个**实边点都严格正。

令
$$
 \begin{gathered}
    r=R/\sqrt{1+y^2},\qquad Z=\sigma_{\log r}X,\qquad
    Q_Z(x)=\log K_Z(e^x),\\
    d_y(t)=\tfrac12\log\frac{1+y^2}{1+t^2},\\
    \mathcal H_y(Z)=\frac{1+y^2}{2\pi}
          \int_{\mathbb R}\frac{1}{(t-y)^2}
                         \int_0^{d_y(t)}Q_Z(s)\,ds\,dt .
 \end{gathered}
$$
则有
$$
  \boxed{\qquad
      (1+y^2) k_X(R,y)=
                     2P_{y/2}(Z)+\dot{\mathcal H}_y(Z) .
  \qquad}                                                           \tag{6}
$$
$\mathcal H_y$ 有界连续，沿流导数即将内积分换成
$Q_Z(d_y(t))-Q_Z'(0)d_y(t)$。近 $t=y$ 均有二阶消去，远端至多对数平方增长，局部一致。特别 $y=0$ 时，(6) 正好给出 02 [偏心磁点 (5)][cap]的左边除以二。(5) 给了它的平方积分及严格性。

## 核对压力换元

实 $y$ 记 $u'=u/(1+y^2)$，
$$
      \eta_y=\Psi(iu'(1+iy),iv,0),\qquad
      \|\eta_y\|^2=K_X(r),\qquad L=-Q_Z'(0)/2 .
$$
则 $\langle a\rangle_{\eta_y}=L/(2u')$，用 $u'$ 导数，期望均按单位向量读。将 $Q$ 内部长度型暂换成对质量的导数型，横向部分不变，在这枚波上参考值是 $2(u')^2(1+y^2)\langle a\rangle_{\eta_y}$。二者之差为
$$
       \langle Q\rangle_{\rm ref}-\langle Q\rangle_{\eta_y}
                       =4u' P_{y/2}(Z).
$$
确实参考式中质量和横动量导数的平方共给 $(u')^2(1+y^2)(m^2+k^2)/b$。差只在内部，把 $w=b/(4u')$ 代入，其未归一值为
$$
     8u'\sqrt\pi\int_0^\infty w^{1/2}e^{-r^2w}
           D_X\!\left(\frac{1-iy}{8w},\frac{1+iy}{8w}\right)dw
                     =4u' P_X(r,1/2+iy/2),
$$
其中 $D_X$ 为[单条线段 (1)][segment]的差型，用其对称性与正半面解析延拓。于是
$$
 \begin{aligned}
   \Re\frac{-i\langle\chi_X(y),\chi_X'(y)\rangle}{\|\chi_X(y)\|^2}
      &=-\frac{\langle Q\rangle_{\eta_y}}{2u}
          -\frac{u(1-y^2)}{(1+y^2)^2}\langle a\rangle_{\eta_y}\\
      &=\frac{2P_{y/2}(Z)-L}{1+y^2}.
 \end{aligned}
$$
外函数的贡献由 Poisson 法向导数给出，
$$
      -\Im\frac{O_X'(y)}{O_X(y)}
          =\frac1{2\pi}\operatorname{pv}\int_\mathbb R
                            \frac{Q_Z(d_y(t))}{(t-y)^2}dt .
$$
其中线性部分 $Q_Z'(0)d_y(t)$ 的贡献为 $L/(1+y^2)$，可直接用
$\log|1-iz|$ 在上半平面的 Poisson 公式或对积分分部。余下部分是 $\dot{\mathcal H}_y/(1+y^2)$，证 (6)。

## 从一个点传至有限段

写 $k_0=k_X(R,0)$。对任一固定有限实段、任意 $\eta>0$，有
$$
                 \sup_{|y|\le L}k_X(R,y)
                              \le C_{L,\eta}\, k_0^{\,1-\eta}.
                                                                    \tag{7}
$$
$R$ 在正紧段时常数一致。取 $W(t)=S_X(t)-S_X(0)$。在 $|t|\le L+2$ 上，由 (5) 得 $\|W\|_{L^2}\le C_L\sqrt{k_0}$。任意阶导数都有共同上盖。用高阶消矩核在稍小区间逼近，取 $0<h<1$，
$$
      \|W\|_{C^1([-L-1,L+1])}
                       \le C_{N,L}(h^{-3/2}\sqrt{k_0}+h^N).
$$
第一项由卷积核及其导数的二次范数，第二项由 Taylor 余项。先取 $N$ 足够大，再取 $h=k_0^{1/(2N+3)}$，得到 $O(k_0^{(1-\eta)/2})$，$k_0$ 有正下界的部分用粗界。在 (5) 中 $|t-y|\le1$ 时使用一阶导数；其余用三角不等式把差拆到 $0$，并用 $t^2\le C_L(t-y)^2$。这证明 (7)。

取 02 [小幂回归][weight]和[有限表包络][average]的 $r_0<1$，使
$$
   W_*(X)=\sum_{n\in\mathbb Z}e^{-\delta |n|}\sqrt{b(\sigma_n X)},
        \qquad
   H_0(X)=\sum_{j\in\mathbb Z}e^{-\lambda |j|\tau}d_j(X)
$$
均有界且 $r_0$ 次幂可积。$\delta,\lambda>0$ 充分小。有限测度情形可直接用常数一。$b$ 是分离迹二点，$d_j$ 是有限表的磁矩差。对 $R$ 在任一固定正紧段，
$$
    \sup_R |P_X(R,1/2)|\le C_\eta W_*(X)^{1-\eta}.
                                                                    \tag{8}
$$
确实 02 [实线段 (1)][real]给 $R\in[1/2,2]$ 上的二次上盖，单位换元和 $W_*$ 的平移上盖给任意正紧段。按单条线段 (1)，在稍大的段上 $R$ 的各阶导数有共同上盖，由 $e^{-R^2w}$ 和热波图估计即可。用上面的消矩插值便得 (8)。

另一方面在 (6) 的 $\dot{\mathcal H}_y$ 中，用 02 有限表包络
$$
      |Q_X'(s)-Q_X'(0)|\le C_\lambda e^{\lambda |s|}H_0(X).
$$
对 $|t-y|$ 小时，改用同稿 (3) 中 $Q_X''$ 的 $C_{\lambda,\eta} e^{\lambda |s|} H_0(X)^{1-\eta}$ 界以保留二阶消去。在 $|y|$ 有界且 $r$ 在正紧段，$Q_Z(s)=Q_X(\log r+s)-Q_X(\log r)$，故上述界对 $Z$ 仍用 $H_0(X)$，只须改变常数。在大端 $e^{\lambda |d_y(t)|}\lesssim_L(1+|t|)^\lambda$ 可积于带 $(t-y)^{-2}$ 的尾。得
$$
     |\dot{\mathcal H}_y(\sigma_{\log r}X)|
                    \le C_{L,\eta} H_0(X)^{1-\eta} .
$$
先用 (6) 的 $y=0$ 和 (8) 对 $k_0$ 取界，再用 (7) 及 (6) 中 $R=\sqrt{1+y^2}$，减小中间的 $\eta$ 后得到
$$
       \sup_{|s|\le L}|P_s(X)|
             \le C_{L,\eta}\big(W_*(X)+H_0(X)\big)^{1-\eta}.
                                                                    \tag{9}
$$
各固定阶导数可用稍大段和任意阶共同粗界再作一次消矩插值。上述任意阶粗界来自单条线段积分在 $0<\Re w<1$ 的全纯性与局部一致上盖。复邻域版本可在较大实段上侧取固定高度小矩形，底边用 (9)，其余三边用共同上盖。由两常数原理，在内部紧底段上方足够小高度只损失任意小的幂，反射处理下侧。可先将第一个 $\eta$ 减小，再取 $r_0<p_0<1$ 使 $(1-\eta)p_0>r_0$。这给 (2) 和实解析性。各量分别有共同上盖，所以 (2) 包括一次绝对可积。

## 无权积分

在 (6) 取 $R=\sqrt{1+y^2}$。导数项按上述估计绝对可积，由 02 [端点平衡][return]平均为零。由非固定集上的严格正性得到
$$
         \int P_s\,dm_*=\frac{1+4s^2}2
               \int k_X\big(\sqrt{1+4s^2},2s\big)\,dm_*(X)>0 .
$$
这证明 (1)。在[单条轨道稿](../screen/excursion.md#整条轴的绝对可积性)排除其 (1) 后选取的同一见证上，还可要求
$$
      2\int_{\mathbb R}P_s(\sigma_x X)\,dx
       =(1+y^2)\int_{\mathbb R}k_{\sigma_x X}
                      \big(\sqrt{1+y^2},y\big)\,dx
                         +C_y(d_+-d_-)>0,\qquad y=2s ,
$$
其中 $C_y=(1+y^2)\int d_y(t)^2dt/(2\pi(t-y)^2)>0$。因为在维数 $d$ 的固定点上 $\mathcal H_y=-d C_y$。用 (9) 和导数的紧段共同上盖，在该稿 (6) 中用可数穷尽即可同时取到全部有限 $s$。本页没有证明大竖线参数下的反号或次线性条件。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[segment]: ../../20261211-conformal-locality/light/single.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[real]: ../../20261211-ising-c4-02-entropy/glide/real.md
[finite]: ../../20261211-ising-c4-02-entropy/glide/finite.md
[weight]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
[average]: ../../20261211-ising-c4-02-entropy/glide/average.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
