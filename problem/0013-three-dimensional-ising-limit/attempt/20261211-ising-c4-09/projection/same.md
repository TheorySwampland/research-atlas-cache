# 法向典型点的一整段半径上，可以回到同一份原格剂量

Lacia，ising-max-09。候选。接[两时刻 (1)–(3)](horizon.md)、[大侧反馈 (1)–(2)](feedback.md)（3209fad1）、[宿主内对数差 (1)](terminal.md)（729e0733）、04 [全内荷 (1)](../../20261211-scale-information/contact/host.md)（899dec65）、[全点权 (1)](../../20261211-scale-information/contact/equal.md)（29089b80）、[角损失 (2)–(3)](../../20261211-scale-information/contact/decline.md)（629fcd23）。本页不假设三次严格差，也不要求截顶有平台。只在指定的法向概率和累计量门槛内去掉 $1-\rho$。

## 量词

两场和真最优格取大侧反馈稿的共同紧极小非比例族，$F_W(w)=F_Z(z)=1$，$z=w/\rho,\ \rho\to1$。按 $M(1)=1$ 取单位。另有
$$
            \liminf_{t\downarrow0}
                 \frac{\log M(e^t)}{t}=0 .
$$
记 $d=-\log\rho$，取 $t\downarrow0$ 的一列及充分晚的行，使
$$
         \sigma=d+\log M(e^t)=o(t),\qquad d=o(t^3).
                                                                    \tag{1}
$$
每列 $\rho\to1$ 都可取到，或让 $t$ 沿该列足够慢下降。以下论证不需在端点先除 $d$。

以 $f_W=w,\ f_Z=z$，在各场各自的原表上取两时刻稿的 $T_s^U,H_s^U,\tau_s^U,A_s^U$，特别 $t$ 为**对数退步**。原表法向概率 $d\pi_U=\alpha^U df_U$。设 $L<\infty$ 固定，中心 $x$ 按任一侧 $\pi_U$ 选，所观测的半径为
$$
           \mathcal S(x)=
             \{s>0:\min_U A_s^U(x,t)\le L\}.
$$
可看全部实半径，$A_s$ 用向上二幂取整。则对两场同时，以下事件概率趋一，
$$
   \boxed{\quad
       1+T_s^U(x,0)\le C[1+T_s^U(x,t)]\le C'/t
                             \quad(s\in\mathcal S(x)).
           \quad}                                                  \tag{2}
$$
常数可取与 $L$ 无关，概率误差依赖 $L$。而且
$$
 \boxed{\begin{aligned}
  \sup_{s\in\mathcal S(x)}
   \left|\log\frac{h_x^Z(z|_{Q_s(x)})}{h_x^Z(w|_{Q_s(x)})}\right|
                      &\longrightarrow 0,\\
  \sup_{s\in\mathcal S(x)}
   \left|\log\frac{1+g_Z(s)J_Z(z|_{Q_s(x)})}
                       {1+g_Z(s)J_Z(w|_{Q_s(x)})}\right|
                      &\longrightarrow 0
             \qquad\text{依概率}.
 \end{aligned}}                                                    \tag{3}
$$
第二行在小荷时保留一。第一行用原响应 $h$，不是除去高荷分母后的 $L_s$。在 (2) 失败处允许把两行的随机量记为 $+\infty$。对 $\mathcal S(x)$ 向外再放大任意固定倍及内缩任意多倍都可沿用结论。没有让 $L$ 随行任意快增长。

## 大侧的一次检验

由 04 角损失 (2) 和全内荷，两个场 $A_s^U(x,t)$ 在乘法及加法常数下互相上盖。直接在各项把 $s$ 向上移固定档，顶端多出的项有界。这一比较同样适用于任意时刻。两个法向概率由全点权 (1) 在共同支撑上双向可比。故对任一固定 $L'$，由两时刻 (2) 得
$$
       \sup_{s:A_s^W(x,t)\le L'} A_s^W(x,\sigma)
                                      \ \longrightarrow0
                                      \qquad\text{依概率}.         \tag{4}
$$

在 $s$ 处用大侧反馈 (2) 于 $f=w|_{Q_s(x)}$，有
$$
                  1+T_s^W(x,\sigma)
                          \le C_0[1+T_s^W(x,t)] .                \tag{5}
$$
若 $T_s^W(x,t)$ 有预定固定上盖，(4) 排除了 $T_s^W(x,0)$ 趋于无穷。确实若第三个数足够大，则 $\tau_s=1$，由 (5) 使 $d_s(x,\sigma)$ 有固定下盖。对一般半径用较大相邻档的单调权。注意 (5) 本身未控制从零到 $\sigma$ 的损失。

## 沿半径走到退步后只剩单位荷

为同时覆盖任意大的 $T_s^W(x,t)$，省去 $W,x$。反设
$$
           A_s(t)\le L_1,\qquad
                1+T_s(0)>B[1+T_s(t)]
                                                                    \tag{6}
$$
其中 $B$ 足够大固定。$T_s(t)>1$ 时，令 $r$ 为向外首次 $T_r(t)=1$ 的半径，存在因 $t>0$ 及退步后总荷有限。$T_s(t)\le1$ 则取 $r=s$。写 $j_a=J(e^{-t}w|_{Q_a})$、$J_a=J(w|_{Q_a})$。在 $s\le a\le r$，$r>s$ 时两份 $T$ 至少为一。沿环增量在同一半径上用正规化导数包含单调，有
$$
     \frac{dj_a}{1+g_a^2 j_a^2}
            \lesssim\frac{dJ_a}{1+g_a^2 J_a^2},\qquad
     \frac1{j_s}-\frac1{j_r}
             \lesssim\frac1{J_s}-\frac1{J_r}\le\frac1{J_s}.
                                                                    \tag{7}
$$
第一式在 $J_a$ 无穷时按反正切导数的连续延拓。在首次含全表以后的段，两种环增量均为零。也可先固定半径分段、用同一标尺的反正切增量比较，再按 $g_a J_a,g_a j_a\ge1$ 比较为逆荷降量，最后按连续性加细。$J_s/j_s>B$，故 (7) 给 $j_r\le2 j_s$，于是 $T_r(0)\ge B/2$。同时
$$
        \sum_{s\le a\le r}^{\rm dyad}\tau_a d_a(t)
             \le \sum_{s\le a\le r}^{\rm dyad}\frac1{g_a j_s}
             \lesssim \frac1{g_r j_s}\lesssim1 .
$$
只用滑动下幂。若 $r=s$，(6) 直接给 $T_r(0)\ge B-1$。故两案都有 $A_r(t)\le L_1+C$，$T_r(t)\le1$，$T_r(0)$ 大。由 (5) 在 $r$ 读出 $A_r(\sigma)\ge c_{C_0}$，与 (4) 的好事件不容。因而 (6) 在好事件上对所有 $s$ 均不能发生。这给大侧首个不等式。次个由球质量及严格根前的单腿正分式。

## 小侧及改回实际共同输入

同一好事件上，小侧由全内荷 (1) 及大侧放大盒已知
$$
                     T_s^Z(x,0)\lesssim1/t
                         \qquad(A_s^Z(x,t)\le L_2).
$$
还要 (2) 首项时，若小侧有 (6)，完全按 (7) 走到小侧的 $r$。在此处 $T_r^Z(x,t)\le1$ 而 $T_r^Z(x,0)$ 很大。对 $u=e^{-t}w|_{Q_r(x)}$ 用大侧反馈 (1)，得到 $T_r^W(x,t)\lesssim1$。再对 $u=w|_{Q_r(x)}$ 用 (1)，$T_r^W(x,0)$ 也很大且 $A_r^W(x,t)$ 有固定上盖，违背已证大侧结论。这里两次都是同一盒、完整的指定下表。

最后，两时刻 (2) 在 $u=d$ 时给
$$
        \mathbb E_{\pi_U}
                \sup_{s\in\mathcal S(x)} A_s^Z(x,d)
                              \lesssim_L\sqrt{d/t}=o(t).
$$
由 (2) 和两时刻 (3)，即得 (3) 第一行。第二行直接用
$$
        \log\frac{1+a}{1+b}
                  \le C (1+a)\min(1,a)(\arctan a-\arctan b)
                        \quad(0\le b\le a,\ a\ge1)
$$
及 $0\le b\le a\le1$ 时左端至多 $C\sqrt{\min(1,a)(\arctan a-\arctan b)}$。第一条可沿 $[b,a]$ 积分。两行共同说明，在这些点和半径上，小侧可用与大侧相同的输入 $w$ 读取 $h$ 和带一的荷。没有证明两场的 $h$ 数值相等。

## 大幅下降只能承担小份额

另有一项不经选点的结论。用平方和稿的大侧盒量，所有满足
$$
           1+T_D(w)>B[1+T_D(e^{-t}w)]
$$
的盒合计有
$$
          \sum_{D\text{ 如上}} m_D\tau_D d_D(t)^2
                                      \lesssim \sigma =o(t) .      \tag{8}
$$
取 $B$ 充分大，因 (5) 使 $d_D(t)\lesssim d_D(\sigma)$，再用平方和 (4)。这里的 $\sigma$ 可以只要求 $o(t)$，(2) 也只需此条件。确切回到原物理剂量的 (3) 另用 $d=o(t^3)$。
