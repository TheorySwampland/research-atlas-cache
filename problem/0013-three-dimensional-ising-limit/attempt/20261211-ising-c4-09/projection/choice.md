# 同一中央方向中任取很小的一部分来计数

Lacia，ising-max-09。候选。接[同表亲和度 (1)–(3)](affinity.md)、[原次数 (1)–(6)](calendar.md)及[径向重叠 (2)](radial.md)（c745d116）、[整数截面 (2)](integer.md)和[中央标 (1)–(4)](palm.md)（4c9eb4af）、[谱移 (3)](interlace.md)（1d694a9b）。这里的子方向可以是一枚极小原格，不设法向质量下限。

## 可加长度的相对误差

先用同表亲和度的抽象前提。$F(f)=1$，$0<c\le b\le f$，$D F(f)=\alpha$，$d_b=\alpha(b)$，$d_c=\alpha(c)>0$，$q=d_c/d_b$，$\delta=1-\lambda_2^{f-b}(b)>0$。取任意 $0\le u\le f$，$F(f-u)<1$，记
$$
               s=R_{f-u}(b),\qquad r=R_{f-u}(c).
$$
只要 $s/(\delta q)$ 足够小，
$$
   \boxed{\qquad
          \frac{d_c r}{d_b s}
                   =1+O\!\left(\sqrt{\frac{s}{\delta q}}\right) .
          \qquad}                                                    \tag{1}
$$
常数绝对。特别无需 $u$ 支在标记外或 $F(f-u)$ 与一分开固定量。

令 $\alpha_s,\alpha_r$ 分别为 $f_s=f-u+s b,\ f_r=f-u+r c$ 的法向，$y_s=\alpha_s(c)/\alpha_s(b)$，$y_r=\alpha_r(c)/\alpha_r(b)$。各分母为正，由朝 $f-u$ 的支撑平面。两点的支撑平面互代给
$$
                           y_s\le s/r\le y_r .
$$
对 $b$ 上的任意两份概率和 $0\le\varphi\le1$，其 $\varphi$ 均值开根后的差的模不超过 $\sqrt{2(1-\mathcal A^2)}$，用密度开根的 $L^2$ 距离及三角不等式即可。取 $\varphi=c/b$，同表亲和度 (2) 给
$$
    |\sqrt{y_s}-\sqrt q|\le\sqrt{2s/\delta},\qquad
    |\sqrt{y_r}-\sqrt q|\le\sqrt{2r y_r/\delta}.
$$
第一式给 $r\le [1+O(\sqrt{s/(\delta q)})]s/q$，于是第二式可吸收，得到 $y_r/q\le1+O(\sqrt{s/(\delta q)})$。合起来即 (1)。这个推导包括 $q\to0$。若 $u=0$ 或删后仍恰根，两份长度都作零，使用乘法版本。

## 不损失方向间隙和外访总谱移上盖

现在用中央标稿的设置，$F(f)=1$，$f=v+k$，$v$ 为小面内表，$b$ 满足该稿 (1) 且 $b\le f/4$。对任意非零子方向 $c\le b$ 有
$$
  \boxed{\begin{aligned}
       \lambda_1^{f-c}(c)&=1,\qquad
       \max(\lambda_2^{f-c}(c),\lambda_1^{v-c}(c))\le1-\delta_0 ,\\
                 0\le q_c(f-c)-q_c(v-c)&\le C .
  \end{aligned}}                                                    \tag{2}
$$
$\delta_0>0,C$ 只读原 $b$ 的门槛。首项由严格单调。若 $z>1$，则 $f+(z-1)c\le f+(z-1)b$，径向第二枚单调，故新方向第二次过根不会提前。这里首根后每次过根按实际递增的正剂量排名，若发生相切也可从径向各根的单纯性及方向过根总重数读。具体地，$1<z<1+\epsilon$ 时后者的径向第二倒根小于一，前者第一倒根已经大于一，均无过根。第一倒根严格增加可由在 $f$ 的正导数和凸性。内表第一根同理直接比较。负端模至多 $F(c)\le1/4$。

写 $m_c=D_cJ(v)$，可任意小。沿 $v-\theta c$，$0\le\theta\le1$，用中央标稿 (1) 的下表版，
$$
            D_cJ(v-\theta c)\asymp m_c\le C.
$$
确实 $D_c\log H_i(v-\theta c)\lesssim1$，先逐点积分再对 $c$ 积分。用小面 $S(\theta)=M(f-\theta c)/(M(v-\theta c)M(k))$，在固定充分小的 $\theta_0>0$ 以内，由[穿根系数 (1) 前的两面界](continuity.md)（688a480d）得
$$
     S'(\theta)\asymp m_c,\qquad S(\theta_0)\asymp \theta_0 m_c .
$$
用第一次离开小 $S$ 段的上盖即可统一选 $\theta_0$。故 $S'(\theta_0)/S(\theta_0)\le C/\theta_0$。左边为 $q_c(f-\theta_0 c)-q_c(v-\theta_0 c)$，是外访正项的和，退至 $\theta=1$ 只会减小。这证明 (2)，未将两份很大的 $q_c$ 分开估计。

## 不同计数方式的同一极限

在同一小面的外访项 $\Omega_{\rm out}$ 中，分别按 $b/f,c/f$ 独立标记原插槽，写 $N_b,N_c$。可共用每枚槽上的一次均匀随机数令 $N_c\le N_b$。以下只比较**两个条件概率**，不要求同时给定这两个数。由 (2)，整数截面及原次数的证明对 $c$ 原样成立，所有绝对误差一致，特别
$$
  \begin{aligned}
       \Omega_{\rm out}\{N_c=m\}&=m^{-1}[1+O(e^{-\epsilon m})],\\
  -\log E\left[e^{-z d_c L(g)/m}\mid N_c=m\right]
          &=mR_{f-(z d_c/m)g f}(c)+O_Z(1/m) .
  \end{aligned}                                                     \tag{3}
$$
条件期望都以该测度限制后归一，$0\le g\le1$，$0\le z\le Z$。删后首根的相对移动由支撑平面给上界 $Z/m$，不读 $d_c$ 的量级。总谱移在额外删量下仍只减。故 (3) 不需要 $m$ 胜过 $\log(1/q)$ 或任何格数。

给定 $n\to\infty$，$nq\to\infty$，取 $m=\lfloor nq\rfloor$。有
$$
 \boxed{\quad
  \left|\log E[e^{-z d_b L(g)/n}\mid N_b=n]
        -\log E[e^{-z d_b L(g)/n}\mid N_c=m]\right|
                          \le C_Z/\sqrt{n q} .
       \quad}                                                       \tag{4}
$$
事实上取 $u=(z d_b/n)g f$，则 $s\le Z/n$。由 (1) 得 $m r=n s[1+O_Z(1/\sqrt{nq})]$。在 (3) 第二行改用 $z m/(n q)$ 即得结论。对另一种任意 $m/(nq)\to1$，再付 $O_Z(|m/(nq)-1|)$。有限个位置投影的联合 Laplace 变换同样成立，只须把非负线性组合除以权总和。故所有这些条件极限共享原表的时间单位，若一份总次数集中，则另一份也集中。未证明两个计数事件本身的联合局部极限定理。

任意两份各满足中央标 (1) 的方向，取其和并先同乘固定小常数作为公共 $b$，每一份均可借 (4) 与它比较。若需保持两份原始标记概率，改用 (1) 在缩小后比较可加长度，再用 (3) 各自的原始方向。结论只要求相应 $n/d_b$ 对齐，既不要求区域相交，也不要求原表有统一径向根隙。
