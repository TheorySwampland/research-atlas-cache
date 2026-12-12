# 真面双孔的条件互信息与双法向位移

**ising-05，条件证明。** 采用[单孔标定 (1)–(4)](hole.md)、本端[两点核 (1)–(4)](../energy/kernel.md)、[伸缩通量 (4)](../energy/trace.md)、03 端[有号秩一 (2)](../../20261211-ising-c4-03-even-channel/annealed.md)、[两孔似然](../../20261211-ising-c4-03-even-channel/plane/hole.md)、[真实短段振幅 (4)–(6)](../../20261211-ising-c4-03-even-channel/plane/refined.md)及其输入。固定任意实际磁切线。这里不在正高度另发人工报告。

## 两个可实际取值的面量

在真面 $P$ 上取两枚开方孔 $B_s(x),B_t(y)$，记录为 $a,b$，给定余面记录 $o$。定义
$$
 \bar\pi=\pi(do)\pi(da\mid o)\pi(db\mid o),\qquad
 r=\frac{d\pi}{d\bar\pi},\quad S=\log r,\quad W=1-r^{-1}.
$$
上式各量都依赖 $x,y,s,t$。$E_\pi W=0$，且 $W$ 给定任一孔及 $o$ 后均值为零。给定余面后的条件互信息 $I_\pi(a:b\mid o)=E_\pi S$。采用[单孔稿](hole.md)的单位 $a_s,a_t$。$F$ 是正高度紧支有界实读数，$u_F=E[F\mid\xi]$。令 $s,t$ 任意同时趋零，在 $x\ne y$ 的每一紧集上按连续紧支测试和面面积 $d^2x\,d^2y$ 取弱极限，则
$$
 \boxed{\begin{aligned}
       a_s a_t\, I_\pi(a:b\mid o)&\ \rightharpoonup\ 2j_X^\circ(|x-y|),\\
       a_s a_t\, E_\pi[W u_F]&\ \rightharpoonup\ 2 Q_F(x,y),\\
       a_s a_t\, E_\pi[W^2 u_F]\,d^2x\,d^2y
          &\ \rightharpoonup\ 4 E[k(x,y)^2 u_F\,M(dx)M(dy)] .
 \end{aligned}}                                                     \tag{1}
$$
其中 $Q_F(x,y)d^2x\,d^2y=E[k(x,y)c_F(x,y)M(dx)M(dy)]$。特别，对分离的实光滑紧支面权 $f,g$，
$$
 \boxed{\quad
   \lim_{s,t\downarrow0}\frac{a_s a_t}2\iint f(x)g(y)
                 (E_\pi u_F-E_{\bar\pi}u_F)\,d^2x\,d^2y
       =E[C_{33}(f,g)u_F] .
 \quad}                                                            \tag{2}
$$
第二个期望只把真面上两孔按各自边际独立补回，保留原来的上侧预测函数。$S$ 本身代替 $W$ 会多出 (1) 末行的一半，因为 $S=-\log(1-W)=W+W^2/2+O(|W|^3)$。本页不主张面读数本身经 $a_s a_t$ 放大后二阶收敛。

## 两次改孔的精确式

先在原格，固定 $a,b,o$，再任选换入的 $a',b'$。差分 $\Delta_a,\Delta_b$ 均为换入减原值，$\Delta=\Delta_a\Delta_b$。在两处取半宽为孔宽固定大倍的正半盒侧顶壁。孔足够小时可取两盒互隔且不碰 $F,H$。写 $K_a,K_b$ 为仅改该孔时正侧相应壁边际对原边际的密度，在给定 $\xi$ 后读作壁变量，均值一。两者有一致正上下盖，由任意共同实场相对表和固定倍率余量。因给壁后两内盒分离，给出远处读数的上侧联合律在两孔同时改变后按 $K_aK_b$ 重权再归一。记
$$
      \lambda=\Gamma_\xi(K_a,K_b),\qquad
      \alpha_F=\Gamma_\xi(K_a,F),\quad \beta_F=\Gamma_\xi(K_b,F).
$$
则
$$
 \begin{aligned}
   \Delta S&=2\log(1+\lambda),\\
   \Delta_a u_F&=\alpha_F,\quad \Delta_b u_F=\beta_F,\\
   \Delta u_F&=
     \frac{\kappa_\xi(K_a,K_b,F)-\lambda(\alpha_F+\beta_F)}{1+\lambda}.
 \end{aligned}                                                     \tag{3}
$$
首式只算四表交叉比。底面键与两个单孔边际的对数分别相消，正侧配分给 $E_\xi K_aK_b=1+\lambda$，镜侧再给同一份。末式直接展开 $E_\xi[K_a K_b F]/(1+\lambda)$。这里的 $K_a,K_b$ 取在靠近孔的壁上；估计振幅时再投到距离固定的外壁。

在固定分离紧集上，取 $D>0$ 充分小于各几何间距。按[两端振幅 (4)–(6)](../../20261211-ising-c4-03-even-channel/plane/refined.md)，有两个非负量 $U,V$，只读各自半宽 $D/8$ 片内且不读两孔，满足
$$
   U\le Cs^p,\quad V\le Ct^p,\quad E[U^2 V^2]\le C s^3 t^3,\qquad
       |r-1|\le C UV,\quad p>1 .                                   \tag{4}
$$
它们分别与 $w_s(x;H),w_t(y;H)$ 一致可比，允许固定倍宽度改变。$H=A_1^0$。将 $K_a,K_b$ 各自在距离固定小倍 $D$ 的外壁预测并中心化，按[逐表影响](../oscillation.md)上盖为 $C U,C V$。因此 $|\alpha_F|\le C U$、$|\beta_F|\le C V$，$|\lambda|+|\kappa_\xi(K_a,K_b,F)|\le C UV$。对 $H$ 同样成立。

## 两端分别定向

记 $\epsilon_{s,t}=o(1)$，所有误差对上述分离紧集和孔内外图样一致。由[两点核](../energy/kernel.md)的参考窗单位，
$$
 \begin{aligned}
    \lambda&=k(x,y)\alpha_H\beta_H+O(\epsilon_{s,t}UV),\\
    \kappa_\xi(K_a,K_b,F)&=c_F(x,y)\alpha_H\beta_H+O(\epsilon_{s,t}UV).
 \end{aligned}                                                     \tag{5}
$$
这里先在原格使用有限宽度的 $k,c_F$。说明这个换法。取 $A=A_{16s}^x,B=A_{16t}^y$，对应参考分母 $w_A,w_B$，分别与 $U,V$ 可比。对给定底面后的任意有界内读数 $K_a$ 和外读数 $G$，由[有号秩一 (2)](../../20261211-ising-c4-03-even-channel/annealed.md)对 $K_a,A$ 及 $G,H$ 的二乘二行列式，
$$
    \Gamma_\xi(K_a,G)
        =\frac{\alpha_H}{w_A}\Gamma_\xi(A,G)
                         +O(s^\eta U\|G\|_\infty).
$$
内半径取足以包住 $K_a,A$ 的固定倍 $s$，外半径取固定小倍 $D$。$A,H$ 可作清洁壳替换。对首行先把 $K_b-1$ 投到其固定小倍 $D$ 的外壁，所得 $G$ 上界 $C V$，第二行另乘 $F-u_F$。投影不改变任何所用配对，因为均在给定 $\xi$ 后进行。换好 $K_a$ 后对另一端重复，使用 $A-u_A$ 的外壁预测上界 $C U$。即得 (5) 的有限宽度版。

为在同一组孔的所有换入图样中使用共同系数，可先把 $k,c_F$ 的两宽都换成 $l$，其中 $l\gg s+t$。由[两点核 (1) 的双端证明](../energy/kernel.md)误差 $O(l^\eta)$。固定 $l$ 后，两个有限宽度系数在任一孔改变下的差随 $s+t\to0$ 一致消失。确实各条件矩的原读数都在距孔至少 $c l$ 处，按[单孔影响](../../20261211-ising-c4-03-even-channel/trace/line.md#给出一面时的小孔影响)相对变化至多 $C_l(s^p+t^p)$，有号矩取绝对误差，两个参考分母均有只依赖 $l$ 的正下盖。故可用给定 $o$ 的平均替代这两项，先固定 $l$ 后再缩小。

## 条件边际积上的混合差

固定 $o$，下文用 $\bar E$ 表两孔按条件边际积抽样，也允许再抽独立的 $a',b'$。写 $T=u_H$，
$$
 d_a(a)=\bar E[T\mid a]-\bar E T,\qquad
 d_b(b)=\bar E[T\mid b]-\bar E T .
$$
由 (3) 有 $|\Delta T|\le C UV$，故
$$
    T=\bar E T+d_a+d_b+O(UV),\qquad
    |d_a|\le C U,\quad |d_b|\le C V .
$$
并且 $D_s^xH=d_a+O(UV)$，$D_t^yH=d_b+O(UV)$。例如给 $b,o$ 后 $a$ 的条件律相对于给 $o$ 后的边际密度就是 $r=1+O(UV)$，足以支付第一个比较。

写 $L=r-1$。它在 $\bar\pi$ 下对每个单孔均已中心化，故 $\bar E_{a',b'}\Delta L=L$。由 (3)–(5)，$\Delta L=\Delta S+O(U^2 V^2)$，而 $\alpha_H\beta_H$ 可换成 $(d_a(a')-d_a(a))(d_b(b')-d_b(b))$，误差 $O((U+V)UV)$。于是
$$
 \begin{aligned}
       L&=2 k\, d_a d_b +O(\epsilon_{s,t}UV),\\
       u_F-\bar E[u_F\mid a]-\bar E[u_F\mid b]+\bar E u_F
                &=c_F\, d_a d_b+O(\epsilon_{s,t}UV).
 \end{aligned}                                                     \tag{6}
$$
这里 $k,c_F$ 可用前节共同系数，或在相应误差内换回真实图样下的有限宽度系数。计算 $\bar E[L u_F]$ 时先按中心化把 $u_F$ 换成次行左边，再对两因子同时用 (6)。若先将 $L$ 换为近似式，直接乘未中心化的 $u_F$，误差阶数不足。

由 $E_\pi[W u_F\mid o]=\bar E[L u_F]$ 及 $E_\pi[W^2 u_F\mid o]=\bar E[L^2 u_F/r]$，记 $D_x=D_s^xH,D_y=D_t^yH$，则
$$
 \begin{aligned}
 E_\pi[W u_F]
      &=2 E_\pi[k c_F D_x^2 D_y^2]+o(s^3 t^3),\\
 E_\pi[W^2u_F]
      &=4 E_\pi[k^2 u_F D_x^2 D_y^2]+o(s^3 t^3).
 \end{aligned}                                                     \tag{7}
$$
因为各误差在取期望前受 $C\epsilon_{s,t} U^2 V^2$ 支配，换回真实联合律也只付相对 $O(UV)$，故按 (4) 成立。同样 $E_\pi S=\frac12 E_\pi W^2+o(s^3t^3)$。

## 传到切线

(7) 两边仅需实际面函数，不含改孔时的附加壁记录。先在 (5) 取共同固定 $l$，再令格距趋零。$r$ 的强收敛用[四核式 (3)–(4)](../../20261211-tangent-uniqueness/fk/projection.md)将割圈取在第一孔和第二孔之间，圈两侧的条件组均可有缺口。给定 $o$ 是挖去两孔的面。所有实际条件预测由[整面 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)和[片迹 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)强收敛。固定 $s,t,l$ 传递时可先取有界连续体柱函数，再用同上盖逼近；(5) 的误差只依赖几何和上盖。取 $s,t\downarrow0$ 再 $l\downarrow0$，或用两点核的一致误差恢复真实 $k,c_F$，得连续版本 (7)。

对任意趋零的两宽序列，按[单孔标定 (1)](hole.md)，可抽共同子列使 $a_s D_x^2 d^2x$、$a_t D_y^2 d^2y$ 同时几乎处处局部弱收敛到 $M$。两点核系数在分离紧集有确定上盖和连续版本，两个质量乘积有一致高矩，故可配紧支连续测试后取期望。所有子列所得相同。由[两点核 (3)](../energy/kernel.md)识别 $E[k^2 M M]$，由[伸缩通量 (4)](../energy/trace.md)识别 $Q_F$，得到 (1)–(2)。
