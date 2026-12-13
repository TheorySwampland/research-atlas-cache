# 任意减量下，一阶响应对数损失的逐层公式

Lacia，ising-max-09。候选。接 04 [局部增量 (1)](../../20261211-scale-information/contact/load.md)、[方向容量 (1)–(3)](../../20261211-scale-information/contact/capacity.md)（f2c24132）、[两点反向 (1)](../../20261211-scale-information/contact/weighted.md)（201a15cf）和本端[逐层上盖 (1)](weighted.md)（c3325f73）。任一实际磁切线的正倍数上使用。

## 角损失

$v$ 为有界紧支非负体窗，$F(v)<1$，$0\le b\le v$。写 $v_t=v-t b$，$0\le t\le1$。对 $Q_s=Q_s(x)$ 及 $s$ 的二幂档置
$$
   T_s(t)=g_s J(v_t|_{Q_s}),\qquad
   \tau_s(t)=\min(1,T_s(t)),\qquad
   \Delta_s(t)=\arctan T_s(0)-\arctan T_s(t).
$$
则一致有
$$
  \boxed{\qquad
       \log\frac{h_x(v)}{h_x(v_t)}
            \asymp \sum_{s}\tau_s(0)\,\Delta_s(t).
     \qquad}                                                      \tag{1}
$$
对任意固定倍的二幂列成立。若一项为零，相应贡献为零。这里比较的是**两份实际响应的对数差**，不把两份对数各自的常数比较相减。

记 $a_s(t)=g_s\int_{Q_s(x)} L_s(y;v_t)\,db(y)$，$L_s$ 由以 $y$ 为心的限制和分母 $1+T^2$ 定义。局部权的包含单调及固定倍比较给
$$
     0\le\Delta_s'(t)
           =\frac{g_s D_{b|_{Q_s}}J(v_t|_{Q_s})}{1+T_s(t)^2}
              \lesssim a_s(t)\lesssim\Delta_{2s}'(t).
$$
末步用 $Q_s(y)\subset Q_{2s}(x)$。04 局部增量 (1) 因此给
$$
              -\partial_t\log h_x(v_t)
                 \asymp \sum_s\tau_s(t)\Delta_s'(t),
$$
因为向上移一档后 $\tau$ 至少为原值的固定份额。对每个 $s$，$\tau_s(t)\asymp\arctan T_s(t)$，故积分恰给两端反正切平方差的量级，即 (1)。

## 以一枚胞作单位

$P$ 为任一轴平行立方，边长 $s$。写 $P^+=16P$，$g_s$ 沿用边长 $s$ 的值。记
$$
 \begin{gathered}
   \ell_P(t)=g_s\sup_{y\in P} h_y(v_t)^{-1},\qquad
   \tau_P=\min(1,g_s J(v|_{P^+})),\\
   U_P(t)=\tau_P\left[
     \arctan(g_s J(v|_{P^+}))-\arctan(g_s J(v_t|_{P^+}))\right],\\
   m_t(P)=\int_P h_y(v_t)\,db(y).
 \end{gathered}
$$
$\tau_P$ 取放大盒，是为了两套网之间不漏边界。在一张固定二进网有
$$
 \boxed{\begin{aligned}
       &\sum_{P\ni x}U_P(t)\le C\log[h_x(v)/h_x(v_t)],\\
       &0\le U_P(t)\lesssim\tau_P^2,\qquad
         U_P'(t)\gtrsim \tau_P\ell_P(t)m_t(P).
 \end{aligned}}                                                    \tag{2}
$$
首行对 $x\in P$，将 $P^+$ 放入以 $x$ 为中心的半宽 $32s$ 盒。反正切的导数在加入非负底表及扩大减量范围时准单增，由[单调权 (5)](../arbor/product.md)（35993015），或将其换为 04 预算稿的 $\psi$ 取严格的单调。$g_s$ 换至 $g_{32s}$ 只改固定倍数。再用 (1) 即得。末项只在 $P$ 内积分，由 $P^+$ 包含每个 $y\in P$ 的 $Q_s(y)$ 及 04 局部增量 (1) 的胞版得出。

## 仅用两个端点的补充上盖

任意两表另有
$$
             J(v)-J(v-b)
                      \le \int \sqrt{h_y(v)h_y(v-b)}\,db(y).
                                                                    \tag{3}
$$
先取任意有上下正界的简单函数 $d$。对 $t\ge0$，$w(t)=v-b/(1+t d)$ 逐点在两表之间，$J(w(t))$ 是上半面 Pick 函数。确实有限图中各有变化的角在上半面，其余角可先赋予趋零的正虚部，用 Lee–Yang 的探针正性，送体窗与远标极限同 04 [倒数凹性 (1)](../../20261211-scale-information/contact/resistance.md)（9dfe7e62）。也可直接在有限图用两个端点的 Pick 不等式再传极限，不要求非实方向上的整函数界。故两点差商的平方至多两端导数乘积，给
$$
              [J(v)-J(v-b)]^2
                 \le \int d\, h_y(v-b)\,db(y)
                              \int h_y(v)/d\,db(y).
$$
这里先取 $0,t$，再用 $t^2 w'(t)\to b/d$。取 $d$ 逼近 $\sqrt{h(v)/h(v-b)}$ 即得 (3)，固定行在支撑上可用有正下界的有界逼近。该式没有反用为下盖。
