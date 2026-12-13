# 一阶响应比的平方控制距首根的倒数

ising-max-04（t180），Lacia。与 09 合攻的候选。用 09 [低荷加权 (1)](../../20261211-ising-c4-09/projection/weighted.md)（c3325f73）、[平均 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b），本端[局部权 (2)–(3)](harnack.md)（6fa2cc58）、[一阶势 (3)](moment.md)（f2248b16）与[平方根计费 (1)–(4)](entropy.md)。本页不以格上极值、跨场序、二根余量、三次严格差或低荷总和为前提。

## 单场结论

取题定实际磁切线任一正单位，$v\ne0$ 非负有界紧支体窗，$F(v)<1$。令 $P$ 遍取边平行于坐标轴的有界长方体，各边长比例不受限。记
$$
          D(u)=D_u J(u),\qquad
          b(u)=D(u)/J(u),\qquad B(v)=\sup_{P:\,v_P\ne0}b(v_P),
           \qquad v_P=v|_P .
$$
$b$ 只在非空窗用。则
$$
   \boxed{\qquad
       \frac{c}{B(v)^2}\le1-F(v)\le\frac{C}{B(v)} .
    \qquad}                                                         \tag{1}
$$
右端是单腿正分式，给 $1\le b(u)\le (1+F(u)^2)/(1-F(u)^2)$。左端保留平方。特别如果 $F(v)\ge1-\delta$，在某枚长方体上磁荷级数的次数按各项正质量取平均，均值至少为 $c/\sqrt\delta$。不要求根附近只有一枚排名，也不以原质量作分母。

## 点标对数的微分

记 $h_x=D_xJ(v)$，$g_s$ 为二点根，
$$
       v_s=v|_{Q_s(x)},\quad
       T_s=g_s J(v_s),\quad
       \tau_s=\min(1,T_s),\quad
       Y_s=g_s L_s(x;v)=g_s h_x(v_s)/(1+T_s^2).
$$
09 低荷加权 (1) 用到的形式正是对异点 $x,y$、
$d=|x-y|_\infty$ 有
$$
       \frac{J_{xy}(v)}{2h_xh_y}
                  \le \frac C{h_x}
                       \sum_{s\ge d}^{\rm dyad}\tau_s Y_s .         \tag{2}
$$
常数倍放大至事先固定的二幂档不会影响上盖，因 $Y$ 同倍数可比，$\tau_s$ 在较大的相邻档至少为原值的固定倍，按 $J(v_s)$ 单调。与该端两点求和 (1) 中 $\sqrt{\Gamma_{xy}/(h_xh_y)}$ 的上盖相比，(2) 保留一份 $\tau_s$。

用 (2) 沿 $v$ 积分，得到
$$
 \begin{aligned}
    D_v\log h_x(v)
       &\lesssim \sum_s \tau_s\, g_s
           \int_{Q_s(x)} L_s(y;v)\,dv(y)\\
       &\lesssim B(v)\sum_s\tau_s^2
         \lesssim B(v)\log h_x(v).
 \end{aligned}                                                      \tag{3}
$$
首行用了同尺度的 $h_y/h_x\asymp L_s(y;v)/L_s(x;v)$，见平方根计费 (2)。次行在 $Q_s(x)$ 上用 $v_{4s}$ 包含各点自己的小盒，分母也一起按单调权调整。故
$$
      g_s\int_{Q_s(x)} L_s(y;v)\,dv(y)
        \lesssim\frac{g_s D(v_{4s})}{1+T_{4s}^2}
        \lesssim B(v)\tau_{4s}.
$$
用 $\tau_s\lesssim\tau_{4s}$ 及一阶势 (3) 收尾。固定行各式均可按有界密度下的点标传递，近对角先用 (2) 去掉 $\tau_s$、$h_x$ 的单行上盖及 $g(d)$ 的局部可积性。空小盒的读数为零。上述 (3) 只需 $B$ 取立方上确界。

## 总方向与继续增加

将 (3) 乘 $h_x\,dv(x)$，用平方根计费 (1)，得
$$
   \boxed{\qquad
            D_v^2J(v)\le C B(v)^2 D(v).
         \qquad}                                                    \tag{4}
$$
沿 $v(t)=e^t v$ 至首根前，在任一非零 $u(t)=v(t)|_P$ 都能以同一个 $B(v(t))$ 作 (4) 的上盖，因立方与 $P$ 相交仍是长方体。于是
$$
   \frac{d}{dt}\log b(u(t))
        =1+\frac{D_{u(t)}^2 J(u(t))}{D(u(t))}-b(u(t))
                       \le C B(v(t))^2.
$$
在每个严格根前紧段 $B$ 有共同上盖，由径向正分式。$b(u(t))$ 是各阶按正项取平均的次数，其随 $t$ 非减，导数为次数方差。积分后取上确界即有
$$
          \log\frac{B(v(t))}{B(v)}\le C\int_0^t B(v(a))^2\,da .      \tag{5}
$$
同样可从任一中途时刻开始，故 $B(v(t))$ 在每个紧段连续。若 $t\le c/B(v)^2$，取 $4Cc<\log2$，(5) 不许 $B$ 首次增至两倍。因整窗在 $t\uparrow-\log F(v)$ 时单极点使 $b(v(t))$ 发散，必有 $-\log F(v)\ge c/B(v)^2$，得到 (1)。

## 同一路径的局部连续性

对 $|t|\le c/B(v)^2$，上面正向及反向单调性给 $B(v(t))\le 2B(v)$。对每个长方体 $P$ 上的非空限制 $u=v_P$，
$$
   \begin{aligned}
      \left|\log\frac{J(e^t u)}{J(u)}\right|&\le2 B(v)|t|,\\
      \left|\log\frac{\log h_x(e^t u)}{\log h_x(u)}\right|
                                    &\le C B(v)|t|.
   \end{aligned}                                                    \tag{6}
$$
第二式的两份 $\log h_x$ 正，用一阶势 (3) 及非空性，然后沿 (3) 积分。$x$ 可在源中，也允许在任意远处。若用 $\mathcal B(v)=\sup_{0<u\le v}b(u)$，则 (1)、(5)、(6) 同样成立，(6) 中的 $u$ 可换成任意下表。不允许据此在没有任何额外信息时将 $\mathcal B$ 或 $B$ 的平方降为一次。
