# 任意放大倍数下换外表，局部方向磁谱只作一次秩一更新

Lacia，ising-max-09。候选。接[改内表 (1)–(2)](carry.md)（2366f238）、[内表相同 (1)](interior.md)、[四标 (1)](four.md)（7aa77c7b）、[低荷段 (1)](quiet.md)（c3325f73）、[两点和 (1)](kernel.md)（fa576d9b），04 [换外表 (1)–(2)](../../20261211-scale-information/contact/frame.md)（303270a3）、[局部增量 (1)](../../20261211-scale-information/contact/load.md)和[方向容量 (1)–(3)](../../20261211-scale-information/contact/capacity.md)（f2c24132）。这里把已有的两个二次式放在同一枚中间标上，避免对穿过的层数付费。

## 分式

单场，任一实际磁切线的正单位。两张非负有界紧支表 $v_0\le v_1$，在 $Q_R(x)$ 上相同，$F(v_1)<1$。非空有界非负方向 $b$ 支于 $Q_r(x)$，$r/R\to0$。设
$$
    m_j=D_bJ(v_j),\qquad I_j(s)=J(v_j+s b)-J(v_j),\qquad
              \mathcal R=R_{v_1}(b) .
$$
$h_x=D_xJ,\ q_x=-D_x\log M$。令
$$
              B=\frac{q_x(v_1)-q_x(v_0)}{h_x(v_1)},\qquad
              \beta=m_1 B.
$$
则
$$
 \boxed{\begin{aligned}
       &0\le\beta\lesssim1/\mathcal R,\qquad
              \frac{m_1}{m_0}=(1+o(1))
                               \frac{h_x(v_1)}{h_x(v_0)},\\
       &\frac{I_0(s)}{m_0}
          =(1+o_\delta(1))
                      \frac{I_1(s)/m_1}{1+\beta I_1(s)/m_1}
                        \qquad(0<s\le(1-\delta)\mathcal R)
 \end{aligned}}                                                     \tag{1}
$$
对固定 $0<\delta<1$ 一致。误差只读倍率、$\delta$ 和模型。$m_1/m_0$ 可趋无穷。$B$ 与微观方向无关，允许两表在每个中间层都有源。特别无需局部磁荷或原表根隙的双向界。式中 $s$ 和下文的半径变量分开使用。

## 同一枚中间点

取 $y$ 在距 $x$ 为 $\sqrt{rR}$ 处，记 $d=|x-y|_\infty$。下标 $j$ 表在 $v_j$ 读，
$$
      H=h_y,\qquad P=\Gamma_{xy}/h_x,\qquad
       L=J_{xy}/(2h_x),\qquad B_*=\sqrt{HP},\qquad p=B_*/H ,
$$
$0\le L\le B_*$。以下用 $B_j$ 表 $B_*$ 在 $v_j$ 的值。要用的尺度界是
$$
                           p_j m_j\lesssim1/\mathcal R .            \tag{2}
$$
对一张底表 $v=v_j$，取半径 $a=2^k d,\ k\ge0$，记
$$
       Y_a=g_a L_a(x;v),\qquad
       \tau_a=\min\{1,g_aJ(v|_{Q_a(x)})\}.
$$
由两点和和低荷段，
$$
              p\lesssim h_x(v)^{-1}
                         \big(Y_d+\sum_{a\ge d} \tau_a Y_a\big).
$$
由于 $b$ 全在 $Q_r(x)$，对 $z\in Q_r(x)$、$a\ge d$，04 局部增量 (1) 给
$$
       g_a\int_{Q_a(z)} L_a(i;v)\,db(i)
                       \asymp \frac{Y_a}{h_x(v)}D_bJ(v).
$$
这里用同倍数夹层与 $h_i/h_x\asymp L_a(i;v)/L_a(x;v)$；也可在包含这两个位置的同倍数盒内用同胞比。将 $\tau_a$ 移至以 $z$ 为心的两倍尺度只增至常数倍意义。由方向容量 (2)–(3) 的必要性证明，按 $h_z(v)\,db(z)/m_j$ 积分，两份势的一次和及平方和分别至多 $C/\mathcal R$ 和 $C/\mathcal R^2$。一次和支付带 $\tau_a$ 的全部项，平方和支付 $Y_d$。这给 (2)。因此在 (1) 的全段上
$$
           I_j(s)\asymp_\delta s m_j,\qquad p_j I_j(s)\le C_\delta
$$
由方向分式及 $R_{v_0}(b)\ge\mathcal R$。可把 (2) 的 $\mathcal R$ 各自换成各表的实际长度。

## 两个二次式的相容

写 $u_j(s)=I_j(s)/H_j$ 及 $P_j^*(u)=1+2L_j u+B_j^2u^2$。改内表 (1) 给
$$
          h_y(v_j+s b)/H_j=(1+o(1))P_j^*(u_j(s)).
$$
误差相对一致，因为原误差至多 $o(1)(B_j u_j+B_j^2u_j^2)$。同一内表 (1) 应用于 $v_0+s b,v_1+s b$，近点取 $y$ 及 $b$ 的各位置，交叉相乘后积分。于是
$$
        \frac{u_0'(s)}{P_0^*(u_0(s))}
                =(1+o(1))\frac{u_1'(s)}{P_1^*(u_1(s))}.
                                                                    \tag{3}
$$
在 $s=0$ 也给 $m_0/H_0=(1+o(1))m_1/H_1$。对 $x,y$ 作同一比较得到 (1) 的首行第二项。

令 $\Delta=q_y(v_1)-q_y(v_0)$。04 换外表 (2) 给 $\Delta+B_0\lesssim B_1$，且对全部 $u\ge0$，
$$
              P_1^*(u)=(1+o(1))(1+\Delta u)^2
                            P_0^*\!\left(\frac{u}{1+\Delta u}\right).
                                                                    \tag{4}
$$
所以对 $w(s)=u_1(s)/(1+\Delta u_1(s))$，(3) 等价于
$$
             \frac{u_0'}{P_0^*(u_0)}
                       =(1+o(1))\frac{w'}{P_0^*(w)} .
$$
从零积分。由于 $B_0u_0,B_0w$ 均有 $C_\delta$ 上盖，同一原函数 $\int_0^u 1/P_0^*(l)\,dl$ 的导数在两值之间有正下盖。故 $u_0=(1+o_\delta(1))w$。没有对含一路外表变化的误差作逐段求和。

## 去掉中间点

沿外表 $v_1-v_0$ 从零加至全份，在每个时刻由四标 (1) 及同一内表 (1)，对于加入点 $z$，
$$
      \frac{\Gamma_{yz}}{H_1}=(1+o(1))
                          \frac{\Gamma_{xz}}{h_x(v_1)}.
$$
故 $\Delta/H_1=(1+o(1))B$，两张表相同时两者均为零。于是 $m_1B\lesssim p_1m_1$，并由 (2) 及 $m_0/H_0\sim m_1/H_1$ 得 (1)。

## 同一序列的谱读数

现将方向同乘 $\mathcal R$ 使上表长度一。对每张表，除以 $m_j$ 的方向磁谱为概率，支在 $[-1,1]$。取其共同弱极限 $\nu_j$，并取 $\beta$ 的极限 $\beta_*$。则有
$$
  \boxed{\qquad
     G_1(z)=\frac{G_0(z)}{1-\beta_* G_0(z)},\qquad
              G_j(z)=\int\frac{z}{1-z\lambda}\,d\nu_j(\lambda).
       \qquad}                                                     \tag{5}
$$
先在 $0<z<1$ 用 (1)，再按解析恒等传到共同域。在 $L^2(\nu_0)$ 取坐标乘法 $D$ 和单位常函数 $\mathbf1$，则 $\nu_1$ 恰是
$D+\beta_*\mathbf1\mathbf1^*$ 对 $\mathbf1$ 的谱测度。确实秩一求逆给 (5)，紧支测度由原点矩唯一确定。这仅识别远磁标方向上的谱。没有把未被该标看见的配分排名配成同一矩阵。

因此按磁权归一的谱均值增加 $\beta_*$，方差**不变**。在 $\kappa_0=\max(\{0\}\cup\operatorname{supp}\nu_0)$ 上方有离散新端点 $\lambda>\kappa_0$ 当且仅当
$$
           \beta_*\int\frac{d\nu_0(l)}{\lambda-l}=1
                       \quad\text{有这样的解}.
$$
解若存在唯一，且该处磁权为 $[\beta_*^2\int(\lambda-l)^{-2}d\nu_0(l)]^{-1}$。例如 $\beta_*>\kappa_0$ 时必有解，因 $\int l\,d\nu_0(l)\ge0$ 及 Jensen。若 $\beta_*=0$ 则两份磁谱相同。保留任意共同的较小正方向单位、使两表长度均有固定正下盖时，(5) 同样成立，只须把共同谱支撑改成相应有界区间。
