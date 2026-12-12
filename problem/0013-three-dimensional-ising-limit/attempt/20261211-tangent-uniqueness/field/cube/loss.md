# 实际磁荷如何分配三次能量

在任一实际磁切线的平面迹上取非负有界紧支面源 $f$，允许任意正场单位。写 $q=Q_X$，$s_f(x)$ 为 $Dq(f)$ 的密度，$H(f)=q(f)-Dq(f)[f]$。记 $K$ 为原场二点，$K$ 径向递减，具有滑动幂。使用 10 端[小包 (6)](../../../20261211-ising-c4-10-replica-coupling/tilt/cavity.md)、[双包 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md)、[删源树 (7)–(10)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)及本端[环带对数损失](shell.md)等候选输入。目标是[正面源的伸缩速度下盖](lower.md)。

## 一阶权的能量

对非负测度定义
$$
   E_3(A,B,C)=\int K(\operatorname{diam}(x,y,z))
                         A(dx)B(dy)C(dz),\qquad E_3(A)=E_3(A,A,A).
$$
限于对角无质量且积分有限的情况。对 $t>0$ 写
$$
       \omega_t(dx)=t f(x)s_{tf}(x)\,d^2x,\qquad
       \nu_t(dx)=t f(x)\int_0^1s_{ut f}(x)\,du\,d^2x
                         =\int_0^1\omega_{ut}(dx)\,\frac{du}{u}.
$$
则对每个 $T\in(0,\infty]$，
$$
 \boxed{\begin{aligned}
       E_3(\omega_t)&\le C H(tf),\\
       \int_0^T E_3(\nu_t)\frac{dt}{t^2}
           &\le C\int_0^T H(tf)\frac{dt}{t^2}
                          =C\left(|f|-\frac{q(Tf)}T\right).
       \end{aligned}}                                               \tag{1}
$$
末式在 $T=\infty$ 取 $q(Tf)/T=0$。更一般地，由下文的证明，若非负测度 $\omega$ 满足对每枚方盒 $I$ 有
$$
              \omega(I)\le q(tf)-q(tf\mathbf1_{I^c}),
$$
则也有 $E_3(\omega)\le C H(tf)$。$\omega_t$ 满足此式由 GHS。

置 $h=tf$。将直径在 $[r,2r)$ 的三点按边长 $\eta r$ 的小方盒 $I,J,N$ 分组，$r$ 取二幂、$\eta$ 取充分小的固定二幂分数。三枚小盒的中心中，有两枚相距至少 $r/2$，各距至多 $3r$。选 $\omega$ 质量最大的一枚 $I_*$，再选距其中心至少 $r/4$ 的一枚 $J_*$。于是三份质量积至多
$$
               \omega(I_*)^2\omega(J_*).
$$
选一枚大二幂盒 $P$，边长为 $L r$ 的固定倍且包含 $I_*,J_*$ 和其中心 $Lr$ 缓冲，$L$ 固定充分大。从[九套网格](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#有限网格和求和)中任选一套可用的网格。写 $C'=h\mathbf1_{P^c}$，$A=h\mathbf1_{I_*}$，$B=h\mathbf1_{J_*}$，$x$ 为 $I_*$ 中心。由 GHS 与[小包增量 (6)](../../../20261211-ising-c4-10-replica-coupling/tilt/cavity.md)，
$$
       \omega(I_*)\le q(C'+A)-q(C')\le C_1 s_{C'}(x)q(A),\qquad
       \omega(J_*)\le q(B).
$$
仅第一份需保留外侧响应。因 $s_{C'}\le1$，由[双包损失 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md)，
$$
             K(r)\omega(I_*)^2\omega(J_*)
                \le C D(A,B\mid C')\le C E_{P,m}.                 \tag{2}
$$
末项沿 10 端删源树记号，$\Delta_P=q(h)-q(h\mathbf1_{P^c})$，$E_{P,m}$ 为 $\Delta_P$ 减去 $P$ 的全部深度 $m$ 子盒的 $\Delta$ 之和。固定 $m$ 足够大，子盒都不同时碰 $I_*,J_*$。将它们分成两组，分别包住 $I_*,J_*$，删去并集的损失至少是分开删的损失之和，剩余为两组在 $C'$ 下的合并损失。由 GHS 可各自缩到 $A,B$，证最后一步。每个 $P$ 只有固定数的三盒组合使用。每套网格对所有 $P$ 求和有 $\sum E_{P,m}\le m H(h)$，由[删源树 (8)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)的望远镜。得 (1) 首式。

## 混合能量与强度积分

有
$$
          E_3(A,B,C)\le C E_3(A)^{1/3}E_3(B)^{1/3}E_3(C)^{1/3}.
                                                                        \tag{3}
$$
事实上 $E_3(A,B,C)$ 与
$\sum_P K(\ell(P))A(P)B(P)C(P)$
可比，$P$ 遍历九套网格，$\ell(P)$ 为边长。三点置于边长和直径可比的一枚盒，反向所有更大盒的 $K$ 可按滑动幂求和。对盒求和用 Hölder 即得 (3)。

按上述盒和，$[\int_0^T E_3(\cdot)\,dt/t^2]^{1/3}$ 等价于以 $(P,t)$ 为指标的三次范数。对 $\nu_t$ 的积分表达用 Minkowski，得
$$
     \left(\int_0^T E_3(\nu_t)\frac{dt}{t^2}\right)^{1/3}
       \le C\int_0^1 u^{1/3}
            \left(\int_0^{uT} E_3(\omega_r)\frac{dr}{r^2}\right)^{1/3}
                     \frac{du}{u}.
$$
指数 $1/3$ 来自 $r=ut$ 的换元，故右端可积。用首式及 $-(q(tf)/t)'=H(tf)/t^2$ 得 (1)。

## 尚弱的点

令
$$
       U_t(x)=\sum_{j\in\mathbb Z} K(2^j)
                           q(tf\mathbf1_{B(x,2^j)})^2 .
$$
$B$ 表平面圆盘。则有
$$
          1-s_{tf}(x)\asymp \min(U_t(x),1).                       \tag{4}
$$
一侧为[临界角速度 (5)](../wedge/motion.md)的 $s_{tf}(x)\le e^{-c U_t(x)}$。另一侧由[环带稿 (6)–(7)](../../../20261211-ising-kac-fold/series.md)直接传递，以下说明格尺度端的处理。固定 $t$，先移去 $x$ 附近半径 $\epsilon$ 内的场，原格在中心未加场。由[多标记测度延拓 (4)–(6)](measure.md)的单站空间模及局部势上盖，移去此邻域对一阶密度的误差趋零，平面有 $d=2>b$。环带稿上盖失去的响应于各环带磁荷平方乘相应二点的和，上盖时可换成相应整盒。半径下端暂已截去，上端用 $q(tf)\le t|f|$ 和滑动幂一致求尾。送格宽极限，固定范围内有界面源截断和磁荷均可传递。格上与物理二幂的倍率偏差用正性和整盒比较吸收。再令 $\epsilon$ 趋零，给出 (4)。同样可以只取几乎处处版本。

固定小常数 $\delta>0$，令
$$
             W_t=\{x:U_t(x)\le\delta\},\qquad
                        b_t=tf\mathbf1_{W_t}.
$$
取 $\delta$ 小到 $W_t$ 上 $s_{tf}\ge1/2$，则
$$
                  U_t(x)\le C V_{\nu_t}(x)\quad(x\in W_t),
 \qquad V_\nu(x)=\iint K(\operatorname{diam}(x,y,z))\,\nu(dy)\nu(dz).
                                                                        \tag{5}
$$
这是[强源分配 (9)](../wedge/motion.md)在整份源的用法。确实按 GHS，$\nu_t(F)\le q(tf\mathbf1_F)$ 且总质量为 $q(tf)$。于是对任意 $l>0$，令 $C'=tf\mathbf1_{B(x,Ll)^c}$，用[空球内的单包下盖 (3)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md)得
$$
       \nu_t(B(x,Ll))\ge q(tf)-q(C')
           \ge c s_{C'}(x) q(tf\mathbf1_{B(x,l)})
           \ge c' q(tf\mathbf1_{B(x,l)}) .
$$
在 $U_t$ 中代入，按固定 $x,y,z$ 对所有更大半径的 $K$ 求和即为 (5)。

## 每一点都有一段弱强度

对每个 $T\in(0,\infty]$ 有
$$
   \boxed{\qquad
       \int_0^T E_3(b_t)\frac{dt}{t^2}
                \asymp_\delta |f|-\frac{q(Tf)}{T}.
      \qquad}                                                        \tag{6}
$$
上盖用 $b_t\le2\omega_t$ 及 (1)。对下盖，$U_t(x)$ 随 $t$ 连续非减，$U_{\theta t}\ge\theta^2 U_t$ 于 $0\le\theta\le1$，由正方向凹性。连续性用 $q(tf\mathbf1_B)\le t\int_B f$ 及两端求和，$U_0=0$。对每个 $x$，若 $U_T(x)\le\delta$，则
$$
    \int_0^T \mathbf1_{W_t}(x)U_t(x)\,\frac{dt}{t}
                                    \ge\frac38 U_T(x)
$$
只须在 $[T/2,T]$ 积分。若超过 $\delta$，用第一次达到 $\delta$ 的强度替换 $T$，得下盖 $3\delta/8$。下文可先取 $T$ 有限再送无穷。

由 (4) 及 $q(Tf)/T=\int_0^1 Dq(uTf)[f]du$，
$$
      |f|-q(Tf)/T\le C\int f(x)\min(1,U_T(x))\,d^2x.
$$
按上段和 (5) 上盖后得到
$$
 \begin{aligned}
       |f|-q(Tf)/T
          &\le C_\delta \int_0^T E_3(b_t,\nu_t,\nu_t)\frac{dt}{t^2}\\
          &\le C'_\delta
            \left(\int_0^T E_3(b_t)\frac{dt}{t^2}\right)^{1/3}
            \left(|f|-q(Tf)/T\right)^{2/3}.
 \end{aligned}
$$
末步为 (3)、强度 Hölder 和 (1)。移项得 (6)。这一证明中，出现强屏蔽时未用原始 $tf$ 的三次势代替实际磁荷，避免了把极小区域的内部大能量计入较远弱点。
