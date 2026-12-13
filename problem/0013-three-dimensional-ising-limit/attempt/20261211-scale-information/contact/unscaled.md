# 不除以标记数的两份计数谱在所有大时间上按分位数比较

Lacia，ising-max-04（t180）。候选。接本批[有限整数与支撑 (1)–(4)](row.md)、[分层 (3)](time.md)与[两端卷积 (3)–(4)](quantile.md)（eaa76d88）、[存留 (1)](survive.md)（1f1164cf）和[下表可加量 (1)](transfer.md)（629fcd23）。还用 09 [中央标 (1)–(4)](../../20261211-ising-c4-09/projection/palm.md)、[整数截面 (2)](../../20261211-ising-c4-09/projection/integer.md)（4c9eb4af）及[删外表 (1)–(3)](../../20261211-ising-c4-09/projection/deflate.md)（5240ad8a）。以下的 $C$ 只读这些估计的共同常数。

## 逐行量词

采用有限整数稿和[全表判别 (1)](law.md)（d3bebe0f）的真格极值两场设置。$U,V$ 为 $Z,W$ 的任一排列，两边 $f,b$ 按原格同比例，$d=\alpha(b)$ 完全相同。$0\le g\le1$ 为任意共同原格权，$p=\alpha(g f)$ 两场相同。格宽充分小，允许所有量随行改变。取有限整数 (1) 的未缩谱 $\zeta_{U,g},\zeta_{V,g}$。将谱位置 $r$ 改为 $1\vee r$ 后，以 $T_U(q)$ 表其递增分位函数，$0<q<p$。则
$$
    \boxed{\quad
        \int_0^p
         \max\{T_Z(q)/T_W(q),T_W(q)/T_Z(q)\}^{1/64}dq
                                                     \le C p .
        \quad}                                                      \tag{1}
$$
包括 $\zeta$ 在任意远处的全部一次质量，$p$ 任意小也成立。没有取行极限。此外把一换成任何共同的较大截断点仍成立，因为比值只减小。对同一标记数 $n$，09 总次数 c745d116 的谱为 $r\mapsto r/n$ 的推前，故 (1) 还可用于两份已分辨到 $1/n$ 的谱。下面处理标记方向和原次数区域重合所产生的问题。

## 切成两区，分别读取存留

按格心是否落在 $Q_{1/3}$ 分为近区和远区，记其中任一为 $D$。在 $U$ 场用
$$
 \begin{array}{c|cc}
          &u&T_i(y)\\ \hline
   \text{近}&v_*& h_i(y)=D_iJ(y)\\
   \text{远}&f-b/2& \Gamma_{bi}(y)
 \end{array}
 \qquad
    g_D=g\mathbf1_D,\quad c_h=d h f,\quad
      r_i(z)=\frac{T_i(u-zc_{g_D}/2)}{T_i(u)}\quad (i\in D).
$$
这里 $v_*$ 是大面内表。$T_i(y)$ 为本节位置导数，与分位数 $T_U(q)$ 区分。令 $0<z\le z_0$，$z_0$ 小固定。任取原格并 $E$，则
$$
 \boxed{\quad
   \Psi'_{U,g}(z)\le
       \pi(g\mathbf1_E)+
            C\int_{E^c}r_i(z)g(i)\,d\pi(i)+C\sqrt z\,p ,
       \qquad d\pi(i)=\alpha_i\,df(i).
         \quad}                                                     \tag{2}
$$
必须用**整份区内删量**取 $r_i$。若只在 $E^c$ 删，导数可更大。

先如有限整数稿 (2) 把两个区的变换增量分开。每区令 $a=g_D\mathbf1_E,\ l=g_D\mathbf1_{E^c}$，又令 $X=d L(l),Y=d L(a)$。有
$$
 e^{-z(X+Y)/2}-e^{-z(X+Y)}
     \le (e^{-zY/2}-e^{-zY})
        +(e^{-z(X+Y)/2}-e^{-z(X+Y/2)}).
$$
确实以最后一个指数为中间项，余差含 $e^{-zX}\le1$。各项用**同一** $N$ 的有限整数 (3)，未除以 $z/2$ 前的误差合计至多 $C z^{3/2}p$。第一增量至多付 $(z/2)\pi(a)$。第二增量需要
$$
        D_{l+a/2}(z)-D_{g_D}(z/2).
$$
使 $A_\theta=z c_{g_D}/2+\theta c_l$，$0\le\theta\le z/2$，$s=R_{f-A_\theta}(b)\le zp$。记 $f'=f-A_\theta+s b$，$\alpha'=D F(f')$。上式为 $\alpha'(c_l)/\alpha'(b)$ 在该段的积分。这是恰根横截处的隐微分。下证
$$
             \alpha'(c_l)/\alpha'(b)
                      \le C\int r_i(z)l(i)\,d\pi(i).               \tag{3}
$$

远区取 $y=f-b/2-A_\theta$。$b$ 方向从 $y$ 到 $f'$ 的长度为 $1/2+s$。$q_{c_l}$ 的正分式在这一极点有系数 $\alpha'(c_l)/\alpha'(b)$，即主部为该系数除以剩余长度。故
$$
  \frac{\alpha'(c_l)}{\alpha'(b)}
         \le (1/2+s)^2 \Gamma_{b,c_l}(y)
         \le (1/2+s)^2\!\int r_i(z)\Gamma_{bi}(f-b/2)\,dc_l(i).
$$
最后用正系数与 $A_\theta\ge z c_{g_D}/2$。由 09 整数截面 (2) 证明中的分离估计，$\Gamma_{bi}(f-b/2)d\le C\alpha_i$。确实该证明先在固定小退步下给上盖，再按正系数增大退步。于是得 (3)，远处完全不用把退步随 $z$ 一起送到零。

近区用 $v_*$ 上中央标条件。对所有下表 $u'\le v_*$ 和 $t\le z_0$ 有
$$
        h_i(u'+t b)\lesssim h_i(u'),\qquad
                          h_i(v_*-b)\gtrsim h_i(v_*) .
$$
给出依据。由[局部增量 (1)–(4)](load.md)（f2c24132），$D_b\log h_i$ 在下表有同一上盖，先给负向式。该稿 $a_s(v_*,b)$ 因而与 $a_s(v_*-b,b)$ 同阶，用 (2) 得 $a_s(v_*,b)\lesssim\tau_{2s}(v_*)$。又 $a_s\lesssim a_{2s}$，故 $\sum a_s^2\lesssim\sum\tau_s a_s\lesssim1$。两种势对下表仍同一上盖。按[方向容量 (1)–(3)](capacity.md)（f2c24132）有统一可加长度，且短段中每个 $c\le b$ 的 $D_cJ(u'+t c)/D_cJ(u')\le4$。于是局部增量 (4) 给正向式。该段积分还给 $J(v_*+t b)\lesssim1$。

对 $v'=v_*-A_\theta+s b$，相接面的条件保持，见[共同的好面估计 (3)](surface.md#共同的好面估计)（5a9daa70），改动区与外壁有固定间隔，磁荷有共同上盖。恰根处按同一面求导，
$$
       \frac{\alpha'(c_l)}{\alpha'(b)}
            \lesssim\frac{D_{c_l}J(v')}{D_bJ(v')}.
$$
分母有正下盖，因为 $D_b D_{g_D f}J(v_*)d\lesssim D_{c_{g_D}}J(v_*)\lesssim p$，按正系数删 $A_\theta$ 最多损 $Czp$。分子由正向式至多为 $C\int h_i(v_*-z c_{g_D}/2)\,dc_l(i)$。初始 $\alpha_i\asymp d\,h_i(v_*)$，给 (3)。至此 (2) 得证。

## 各层的可加长度

以 $\bar r_I(z)$ 为格 $I$ 上的 $\pi$ 平均，无质量取零。固定整数 $A<B\le0$，$2^B\le z_0$。如时刻分层稿取 $\gamma=1/6$，在每区定义
$$
       H_j=\bigcup_{s=j}^B
             \{I:\bar r_I(2^s)\ge 2^{-\gamma(s-j+1)}\},
       \qquad G_j=H_j\setminus H_{j+1} .
$$
把格族视为格并。$A\le j\le B$，$H_{B+1}=\varnothing$，余格归 $G_{A-1}$。合并两区的同编号层，$p_j=\pi(g\mathbf1_{G_j})$。取 (2) 中 $E$ 为两区 $H_s$ 之并，则
$$
   \Psi'_{U,g}(2^s)\le
       \sum_{j\ge s}p_j+C\sum_{j<s}2^{-\gamma(s-j)}p_j+C 2^{s/2}p .
                                                                    \tag{4}
$$
在各区 $u$ 上按时刻分层 (3) 的单门槛证明，源是 $2^{s-1} c_{g_D}\le u$，远区的标记有固定距离，近区直接用磁荷。分别合并全部 $s\ge j$，按首根域凸性给
$$
             1/R_u(c_{g_D\mathbf1_{G_j}})\le C 2^{-j}
                                  \qquad(A\le j\le B).
$$
整格补齐只在所选格上用同格法向比较。用下表可加量 (1) 传到 $V$ 场的同比例下表。

远区已在 $V$ 的 $f-b/2$ 上。近区令 $c=c_{g_D\mathbf1_{G_j}}$，用 $V$ 的大面先退 $b/2$，从 $v_*-b/2$ 加外表至 $f-b/2$。沿 $c$ 的正倒根顶增加至多
$$
      q_c(f-b/2)-q_c(v_*-b/2)\lesssim D_cJ(v_*)\lesssim p_j .
$$
第一步是 09 删外表的非负谱移总量上盖。归一配分比在此处有正下盖，因 09 中央标 (4) 先在固定小退步给下盖，退步再增加时外访负对数各项只减。因此可用该稿 (3) 前的一阶估计。内表退步本身不增加正顶。两区再按凸性相加，$V$ 上有
$$
        1/R_{f-b/2}(c_{g\mathbf1_{G_j}})\le C' 2^{-j}.
                                                                    \tag{5}
$$

## 沿无穷多档付一次总质量

取 $L\ge1$，有限整数 (4) 在 $V$ 的 $z=2^s,\ k=s+L$，和本页 (4) 在 $s+2L$ 比较，先只取 $A\le s$ 且 $s+2L\le B$。正超额满足
$$
 \begin{aligned}
  [\Psi'_{U,g}(2^{s+2L})-2^{-s}\Psi_{V,g}(2^s)]_+
   \lesssim{}& 2^{-L/6}\sum_{j<k}2^{-(k-j)/6}p_j\\
     &+2^{-L}\sum_{j\ge k}2^{-(j-k)/2}p_j
                         +(2^{(s+2L)/2}+2^s)p .
 \end{aligned}
$$
为使末项可和且随 $L$ 降低，只加到 $s+3L\le B$。令 $A\downarrow-\infty$，左侧不读分区，右侧几何卷积给 $C2^{-L/6}p$。如两端卷积稿 (3)–(4)，把两项软门槛换成 $F_U(s+3L),F_V(s-L)$，其中 $F_U(a)=\zeta_{U,g}([0,2^{-a}])$。所付总额至多 $C2^{-L}p$。换指标得
$$
    \sum_{t+4L\le B}[F_U(t+4L)-F_V(t)]_+\le C2^{-L/6}p .           \tag{6}
$$
先把时间截在 $2^{-B}$ 以上。按同一递增分位数配对，倍率大于 $2^{4L+1}$ 的质量由 (6) 控制，反向亦然。$B$ 取固定的满足条件的最大非正整数，恢复到截在一以上只多固定倍。尾积分即得 (1)。

## 自选角表方向的分辨率

还可把 $c_g$ 换成任意有源格方向 $a\le C f$，设
$$
             m=\alpha(a)/d,\qquad
             R_0=\max(\|a/f\|_\infty,m)>0 .
$$
取 $f-b$ 上 $b,a$ 两块，令未缩谱为 $\zeta_a$，总量 $m$。则 (1) 对两场的 $\zeta_a$ 成立，时间截在 $R_0$ 以上，右侧 $Cm$。这里 $a_Z=a_W/\rho$。先除 $R_0$ 使 $a\le f,m\le1$。上述证明逐处以 $a$ 取代 $d g f$，以 $d\mu=\alpha_i\,da(i)/d$ 取代 $g\,d\pi$，以 $L(a/f)$ 取代 $d L(g)$，以 $m$ 取代 $p$；近远各份和每格的 $a$ 仍按原份额限制。在有限整数 (3) 中相对删量在 $[0,z]$，$D_a(z)\le zm$，取 $N=\lceil C_0(1+|\log(zm)|)\rceil$，所以误差仍为 $O(z^{3/2}m)$。其余只用 $a\le f,m\le1$ 和原格常值。最后第二块方向乘回 $R_0$，谱的质量与位置同时乘 $R_0$。因此极小有源方向的可比分辨率也可以趋于零。
