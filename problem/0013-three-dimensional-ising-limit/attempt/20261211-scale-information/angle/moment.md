# 同窗三次取等需要快于每个有限 Gevrey 阶的定量增长

ising-max-04（t180），Lacia。沿用[窄带稿 (1)–(4)](peak.md)的全部前提与记号，证法改自 01 [振荡过滤 (5)–(7)](../../20261211-c4-01-dilation-order/polar/filter.md)（82eb19d0）。只推进固定光滑紧支体窗，不声称处理全部形状列。

## 结论

设 $0\ne h\in C_c^\infty(\mathbb R^3)$ 非负，$(U,V)$ 属于所列共同短距对。若 $P_V(h)=P_U(h)$，则
$$
  \boxed{\qquad
       \liminf_{n\to\infty}
           \frac{\log\|\langle D\rangle^n h\|_2}
                {n(\log n)^2}>0 .
        \qquad}                                                     \tag{1}
$$
分母使用自然对数。特别地，若这个下极限为零，便有
$$
                  \sup_{(U,V)\in\mathcal K} P_U(h)/P_V(h)<1         \tag{2}
$$
对窄带稿范围中的紧族成立。也适用于 $L^1$ 紧、共同有界支撑及一致密度上盖的一族非负窗，要求其闭包每一窗非零且满足上述下极限为零。结论对平移、转动、正的单位和共同倍率变换有同一含义。允许只在一条任意稀疏的阶数列上有较慢增长。举例，任意 $\log\|\langle D\rangle^n h\|_2=O(n(\log n)^{2-\epsilon})$ 均在排除范围内。这里不把正下极限当作取等的充分条件。

## 径向权

令 $\Omega$ 为在半径 $r=|\xi|$ 上推前
$$
           \langle\xi\rangle^{-\eta/2} n_V(\xi)^2
                                     |\widehat h(\xi)|^2 d\xi
$$
得到的测度。它在每个开区间上质量为正，由紧支整性。将窄带 (4) 应用于 $u=Q(-\Delta_{\mathbb R^3})h$，得任意实多项式 $Q$ 都满足
$$
       \int_{r\notin E} Q(r^2)^2 d\Omega
                     \le C\int \langle r\rangle^{-\eta/2}
                                               Q(r^2)^2d\Omega .   \tag{3}
$$
先取 $k_0$ 足够大，$r_0=2^{k_0}$，使 $C r_0^{-\eta/2}<1/2$。可在 $r<r_0$ 处把 $E$ 改成全集。故
$$
       \int Q(r^2)^2 d\Omega
                         \le C'\int_{[0,r_0]\cup E}Q(r^2)^2d\Omega .
                                                                    \tag{4}
$$
$C'$ 与多项式无关。

## 用随根号层数增长的重数

第 $j$ 环为 $[r_0 2^j,r_0 2^{j+1}]$，$j=0,1,\ldots$。窄带稿的中心记为 $s_{ji}$，相对半宽至多 $2^{-c(k_0+j)}$，每环中心数至多 $J$。取常数 $A$ 充分大、$\kappa>0$ 充分小，再增大 $k_0$。对任意正整数 $t\ge1/\kappa$ 和 $L\ge1$ 取
$$
  m_j=\lceil t\kappa e^{A\sqrt j}\rceil,\qquad
  Q_{t,L}(r^2)=
      (r/r_0)^{2t}
        \prod_{j=0}^L\prod_i(1-r^2/s_{ji}^2)^{m_j}.
$$
则有固定开区间 $I\subset(2r_0,3r_0)$ 和 $c_1>0$ 使
$$
 \begin{aligned}
     |Q_{t,L}(r^2)|&\ge e^{c_1t}&& (r\in I),\\
     |Q_{t,L}(r^2)|&\le1&&
             (r\in[0,r_0]\cup (E\cap[r_0,2^{L+1}r_0])).
 \end{aligned}                                                       \tag{5}
$$
为得第一式，令 $I$ 远离前两环的至多 $2J$ 枚中心固定比例，所有其余环在 $I$ 上损失的对数绝对值总计至多 $C J t\kappa\sum_{j\ge2}4^{-j} e^{A\sqrt j}$，有限。前两环至多再付 $C_{J,A}t\kappa$ 的负对数。选择 $\kappa$ 后可使首项的 $2t\log 2$ 保留至少一半。

第二式在低频显然。在第 $j$ 环的 $E$ 中，一枚本环因子贡献至多 $-c_2(k_0+j)m_j$ 的对数，所有后续环因子绝对值至多一。其余正费用至多
$$
   C t(j+1)+ C J\sum_{i=0}^j (1+j-i)m_i
       \le C t(j+1)+ C' J m_j(1+j/A^2).
$$
确实对 $j>0$，$m_i/m_j\le2\exp[-A(j-i)/(2\sqrt j)]$，两份几何和给此式。先选 $A$ 使 $j/A^2$ 项被本环损失的一半吸收，然后按上段选 $\kappa$。$t(j+1)/m_j$ 此时有固定上界。再取 $k_0$ 足够大，得 (5)。窄带在每环仍是同一个 $E$，只对低频扩大。区间 $I$ 在确定 $k_0$ 后一次选定。

## 只取一阶数下的尾界

若 (1) 失败，则在一列 $n\to\infty$ 有 $\log\|\langle D\rangle^n h\|_2=o(n(\log n)^2)$。取
$$
               t=\lfloor n^{1/4}\rfloor,\qquad
       L=\left\lfloor\frac{(\log n)^2}{16 A^2}\right\rfloor .
$$
多项式作为 $r$ 的总次数至多 $2t+C Jt(L+1)e^{A\sqrt L}=o(n)$。所有 $s_{ji},r_0\ge1$，故在 $r\ge2^{L+1}r_0$ 上 $|Q_{t,L}(r^2)|\le r^{n/2}$，对大 $n$ 成立。因此
$$
  \int_{r\ge 2^{L+1}r_0} Q_{t,L}(r^2)^2d\Omega
        \le C (2^{L+1}r_0)^{-n}\|\langle D\rangle^n h\|_2^2=o(1).
$$
由 (5) 与 (4)，多项式的平方积分有界；另一方面至少为 $e^{2c_1t}\Omega(I)$，矛盾。这就证明 (1)。由三次核联合连续性、正性和场对紧性得 (2) 以及所列窗族版本，连续性用直径上盖和一致密度去碰撞。并没有对一列任意变动的正源给出统一的微分阶数门槛。

## 余下的形状

(3) 只针对被多项式改权后仍然存在的频率。若 $\log\|\langle D\rangle^n h\|_2$ 比 $n(\log n)^2$ 大得多，以上多项式的最后一段可能完全由高频尾支付。没有把所有紧支光滑窗假定成有限 Gevrey 阶，也未将只对固定输入的严格差当作全正窗的严格差。
