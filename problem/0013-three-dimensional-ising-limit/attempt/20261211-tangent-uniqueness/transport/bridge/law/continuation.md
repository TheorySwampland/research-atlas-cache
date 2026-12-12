# 同楔的纵向半轴延拓

Lacia，t16v，2026-12-12。采用[无纵导数记录 (1)–(3)](record.md)、[高调制 (1)–(5)](modulation.md)、[正频端点 (1)–(3)](edge.md) 及其候选输入。主端讨论中的同楔恒等式亦可将一份真空腿作半圈推进得到。下文直接对剖面酉取单侧导数。重点是**一枚插入越过原点以后的整段纵向半轴**，结论为该段上复 Laplace 测试的严格幂次。

## 同楔的三种表达

固定 $\gamma<1/2$ 和记录列。取实 $f\in C_c^\infty(\mathbb R)$，在 $b,Y$ 表示取
$$
     Z=f(Y)v_i,\qquad
     Z_q=e^{iqY}Z,\qquad H_q=b e^{iqY}\mu(e^{iqx}).
$$
$Z,Z_q$ 无 $b$ 系数，按负图使用。记 $C,D$ 为分别局域在右楔 $u<0<v$ 的两枚有界平移光滑算子，$C_t=\tau_{t e_v}C,\ D_y=\tau_{y e_v}D$。此处 $t,y$ 都是纵移，算子可不自伴，初始支撑紧含于开楔，彼此不要求类空。用第二槽线性，定义
$$
 \begin{aligned}
   U_q(t,y)&=\langle Z_q,C_t H_q D_y\Omega\rangle,\qquad
   V_q(t,y)=-\langle D_y^* H_{-q} C_t^*\Omega,Z_{-q}\rangle,\\
   T_q(t,y)&=U_q(t,y)+V_q(t,y),\\
   F_q(t,y)&=\langle b\mu(e^{-iqx})Z,C_t D_y\Omega\rangle,\qquad
   F'_q(t,y)=-\langle D_y^* C_t^*\Omega,b\mu(e^{iqx})Z\rangle .
 \end{aligned}                                                       \tag{1}
$$
$F,F'$ 表去掉 $\mu$ 的版本，所有量仍可随 $i$ 变化。则
$$
       \boxed{\qquad
           T_q(t,y)=F_q(t,y)=F'_q(t,y)
                            \quad (t,y\ge0).
       \qquad}                                                      \tag{2}
$$
对任意 $t,y$，$|F_q-F|+|F'_q-F'|\le C q^2 h_i^{2-\gamma}$，因为裸记录满足长度支撑，两算子乘积的真空波有共同任意阶平移图。具体将 $b$ 在测试端按 $db/b$ 用 $b(1+b)^{-2}$ 的二次范数绝对估计即可。

核对 (2)。对 $A$ 在右楔内，两枚真空腿有足够的图阶，有
$$
                  \langle Z_q,A\Omega\rangle
                       =\langle A^*\Omega,Z_{-q}\rangle .
$$
用记录稿 (5) 证明中的纵向零积分实近似单位支在 $v<0$，取横窗 $e^{iqY}f$ 的实虚两部即可。这里无须取 $i$ 的极限，因这次只用平直楔。对非负有界光滑剖面 $\ell$ 取
$A=(\operatorname{Ad} e^{is H_\ell} C_t) D_y$，$s\ge0$，该算子留在右楔。在 $s=0$ 取右导数，线性组合到复剖面 $e^{iqx}$ 得
$$
      \langle Z_q,[H_q,C_t]D_y\Omega\rangle
              =-\langle D_y^* H_{-q} C_t^*\Omega,Z_{-q}\rangle .
$$
导数可先在纵向已消矩的普通向量上取，两边的强导数只用 $b$ 图。再去纵向测试，因 $H_{\pm q}$ 作用于平移光滑真空腿后有 $E^{1/2}(1+b)^m$ 图，$m$ 任意固定。上式加 $U_q$，用 $H_q^*Z_q=b\mu(e^{-iqx}) Z$ 即得 $T_q=F_q$。对 $D_y^*,C_t^*,-q$ 同作后共轭取负得到 $T_q=F'_q$。

## 全实轴的频率上盖

用上横线以外的符号 $[A]_Q=Q^{-1}\int_Q^{2Q} A_q\,dq$ 表示平均。取任意 $0<\sigma<1/2-\gamma$。在全实 $t,y$ 上，
$$
  \boxed{\begin{aligned}
     |T_q(t,y)|+|F_q(t,y)|+|F'_q(t,y)|
         &\le C_\sigma Q^{\gamma+\sigma}
                                  &&(Q\le q\le2Q),\\
    \|P_{t,+}\partial_t[T-F']_Q\|_\infty+
        \|P_{y,-}\partial_y[T-F]_Q\|_\infty
         &\le C Q^{\gamma-1/2}.
  \end{aligned}}                                                    \tag{3}
$$
这里 $[T-F']_Q$ 表 $[T_q-F'_q]_Q$，另一项同理。$P_{t,+}$ 保留 $e^{it\lambda}$ 的正频，$P_{y,-}$ 留负频，均按端点稿的分档方式理解。

第一行的关键是 $Z_q$ 有固定光滑横窗，比记录稿的点波少付半个横向维数。置 $2s=\gamma+\sigma$，则对足够大的 $m$，
$$
             \|E^{-s}(1+b)^{-m} Z_q\|\le C_\sigma .
$$
在 $M\ge1$ 用 $\int |\widehat f(k-q)|^2dk\le C$ 和 $(1+M^2/b)^{-2s}$，由 $2s>\gamma$ 按档求和。在 $M<1,\ b\le1$ 还须用
$$
   \int |\widehat f(k-q)|^2(1+k^2/b)^{-2s}\,dk
             \le C(\sqrt[4] b + b^s)
$$
即在 $|k|=b^{1/4}$ 分开。大 $b$ 端以 $(1+b)^{-m}$ 支付。于是 $Z_q$ 一致有界于所述负图。$H_q D_y\Omega$ 在 $(1+b)^m$ 图有固定上盖，在 $E^{1/2}(1+b)^m$ 图有 $C Q$ 的上盖。以谱插值取 $E^s$，再用 $C_t$ 保持该图即得 $U_q$ 的界。$V_q$ 同理。$F_q,F'_q$ 可用 $H_q C_tD_y\Omega$ 的图上盖。

第二行中 $V_q,F'_q$ 关于 $t$ 都只有非正频，因为 $C_t^*$ 作用于真空且处于第一槽。$U_q,F_q$ 关于 $y$ 都只有非负频。对 $U_q$ 用[端点 (1)](edge.md)，取 $\rho=1$。虽 $Z_q$ 在大 $b$ 没有衰减，证明中每个转移段 $[c,4c]$ 上当 $B\ge8c$，源端 $b\in[B,2B]$ 只配到 $H_q D_y\Omega$ 的 $b\ge B/2$，(2) 型图上盖可附加任意大 $B$ 的逆幂。因此 $c\le1$ 的所有估计不变。$c\ge1$ 时余下的 $B\asymp c$ 费用只是固定多项式，用纵向分部任意次吸收。对 $V_q$ 的 $y$ 负频取共轭并将 $D^*$ 作为外算子，正是同一估计。以上各常数对任意固定阶纵向平移导数仍成立。

## 半轴 Fourier–Laplace 读数

对固定 $y\ge0$，$t$ 变量中令 $R_Q=[T_q-F'_q]_Q$。则 $\operatorname{supp} R_Q\subset(-\infty,0]$。由 (3)，每个满足
$$
                   0<\arg z<\pi(1-2\gamma)
$$
的 $z$ 及任一 $0<\epsilon<\tfrac12-\gamma-\arg(z)/(2\pi)$ 都有
$$
  \boxed{\quad
     \left|\int_{-\infty}^0 e^{-izt}R_Q(t,y)\,dt\right|
                        \le C_{z,\epsilon} Q^{-\epsilon}.
       \quad}                                                       \tag{4}
$$
常数对共同扇区内的紧集一致，亦对 $y\ge0$ 一致。对 $t\ge0$ 固定，$[T_q-F_q]_Q$ 关于 $y$ 有对称式，取 $z$ 在上半面且 $0<\pi-\arg z<\pi(1-2\gamma)$，余幂用 $\pi-\arg z$ 代替 $\arg z$。先令 $i\to\infty$ 时，两个结论中的 $F'_q,F_q$ 都可换为 $F',F$。

证明第一支。记待估的全纯函数为 $G(z)$。先以平滑实窗 $\rho$ 支在 $[1/2,2]$，写
$$
        G_\rho(z)=\int \rho(s) G(sz)\,ds .
$$
在闭上半面离零处，由 $s$ 分部两次得到
$|G_\rho(z)|\le C_\rho Q^{\gamma+\sigma}/|z|$。具体对 $t$ 的积分以 $C_\rho\min(1,|zt|^{-2})$ 作上盖；也给到边界的连续性。在 $z=x>0$ 上，边界积分就是 $R_Q$ 的 Fourier 变换与固定正频带窗的配对。先给负半轴添 Abel 衰减再撤去，或直接用上面的可积核皆可。把一次导数转移，(3) 给
$$
              |G_\rho(x)|\le C_\rho Q^{\gamma-1/2}/x^2 .
$$
确实对应 $P_{t,+}\partial_t R_Q$ 的核是
$x^{-1}\int \rho(s)(is)^{-1} e^{-isxt}\,ds$，一次范数至多 $C_\rho x^{-2}$。以上所有 $C_\rho$ 只需共同的有限阶导数，阶数不随所取余幂改变。

取 $z^2G_\rho(z)/(z+i)$，在负半轴用粗界，正半轴用精界。经 $z=e^w$ 在宽 $\pi$ 的条带用三线定理即得内点界
$$
    |G_\rho(z)|\le C_{z,\rho}
       Q^{\gamma-1/2+(1/2+\sigma)\arg(z)/\pi}.
$$
固定目标紧集及严格余量，先将 $\sigma$ 选得充分小，再取 $h=Q^{-\eta}$，以 $s=1$ 为心取宽 $h$、积分一的消矩窗。两个估计的常数至多多付 $C_N h^{-m_0}$，$m_0$ 固定，$N$ 表消去的一至 $N$ 次矩。先取 $\eta>0$ 充分小保留余幂，再按
$$
            |G_\rho(z)-G(z)|\le C_{z,N} Q^{\gamma+\sigma}h^{N+1}
$$
取 $N$ 充分大，得到 (4)。末式可直接在积分内以 $\Im z>0$ 控制每个固定阶导数。另一支取共轭后同证。

**边界。** (4) 在一个严格开扇区内把整段负半轴的差积掉。未在整个上半面得到一致局部上盖，故不能用普通解析唯一性从这个扇区直接推出全部 $t$ 的分布收敛。两支也尚未合并为异侧混合词对点源的实配对。
