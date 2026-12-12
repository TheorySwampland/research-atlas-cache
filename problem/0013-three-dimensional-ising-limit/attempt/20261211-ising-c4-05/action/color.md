# 用两组正磁窗控制标记跳跃和短时位移

**ising-05，条件证明。** 固定任一实际磁切线。采用本端[逐表两段乘积 (5)、(7)–(10)](../second.md)、[平面单梯度 (1)](../energy/rank.md)、[两点核 (4)](../energy/kernel.md)、[联合入域 (1)](../evolution/domain.md)、07 的[联合闭型 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)、[标记传递 (1)](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)与[全平面尾 (1)](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。基态恒等式与 t16x [远参考 (1)](../../20261211-ising-kac-fold/mirror/reference.md)同源。本页同时用两组有限正窗，不用 t16x 的小时条件矩。联合入域仍保留其原列的热浴和分离跳跃输入。

取参考 $H=A_1^0$，记 $\mu=\pi(d\xi)M_\xi(dx)$，$\mathscr E=L^2(\mu)$。$K$ 为 07 的标记非负生成元，$S_t=e^{-tK}$，$\mathfrak h(v)$ 为其闭型，域 $\mathscr V$。简写
$$
       d\mathcal J=\pi(d\xi)\,k(x,y)M_\xi(dx)M_\xi(dy).
$$
跳跃前后为同一面记录，$v_x=v(\xi,x)$。取严格壁臂指数 $1<p<3/2$，$\sigma=2p-2\in(0,1)$。常数允许依所选指数。

## 结论

对每一紧集 $D$、$0<r\le1$、$0<s\le r$ 及任意 $v\in\mathscr V$，
$$
 \boxed{\qquad
       \int_{\substack{|x-y|\ge r\\ x\in D\ {\rm 或}\ y\in D}}
                     |v_x|^2\,d\mathcal J
          \le C_D(s/r)^\sigma\big(\mathfrak h(v)+s^{-1}\|v\|^2\big).
 \qquad}                                                            \tag{1}
$$
若用两端乘积 $|v_x v_y|$，可去掉紧集限制，并允许任意 $0<s\le r<\infty$，
$$
 \boxed{\qquad
       \int_{|x-y|\ge r}|v_xv_y|\,d\mathcal J
           \le C(s/r)^\sigma\big(\mathfrak h(v)+s^{-1}\|v\|^2\big).
 \qquad}                                                            \tag{2}
$$
另有标记半群的短时位移界。令 $d\mathcal P_t$ 是正算子 $S_t$ 的对称转移测度，两个端点分别为 $(\xi,x),(\eta,y)$。对任意 $v,w\in\mathscr E$，
$$
 \boxed{\qquad
 \int_{|x-y|\ge r}|v(\xi,x)w(\eta,y)|\,d\mathcal P_t
       \le C \min(1,(t/r)^\sigma)\|v\|\|w\| .
 \qquad}                                                            \tag{3}
$$
这里 $S_t$ 保正但不要求保一。$\mu$ 有限，$S_t1$ 有界，可在标准记录空间用转移核，或对有限分割先作计算。特别对有界 Lipschitz 位置乘子 $f$，
$$
        \|[S_t,f]\|\le C\|f\|_\infty^{1-\sigma}
                                    (t\,\operatorname{Lip} f)^\sigma .
                                                                    \tag{4}
$$

## 正窗比较

对 $s>0$、$z\in\mathbb R^2$ 写 $h_s^z=b_{A_s^z}$，即按参考 $H$ 的磁预测梯度。每个固定窗全平面有确定正上下盖，常数可依几何，见联合闭型稿的全局比较。由标记交织、[有界势](../../20261211-ising-c4-07-radial-comparison/shell/form.md)及换单位，
$$
           h_s^z\in\operatorname{Dom} K,\qquad
                  |K h_s^z|\le C s^{-1}h_s^z .
                                                                    \tag{5}
$$
因为 $K h_s^z/h_s^z$ 恰为换用该窗自身作参考的法向生成元预测梯度，$C$ 不依赖 $s,z$。任意非零有限正和 $h$ 仍有 (5)。因而 $S_t h\le e^{Ct/s} h$，由对 $e^{-Ct/s}S_t h$ 微分和保正即可。

以下列出所需点态比较。按[逐表两段乘积](../second.md)、[贴壁两端](../wall.md)与[全平面尾稿末节](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)，
$$
 \frac{h_s^z(x)}{h_s^x(x)}
    \asymp 1\quad(|x-z|\le C_0s),\qquad
 \frac{h_s^z(x)}{h_s^x(x)}
    \le C (s/|z-x|)^{2p}\quad(|z-x|\gg s).
                                                                    \tag{6}
$$
确实原格上保留 $x$ 的近窗宽 $l\ll s$，近窗到 $s$ 的振幅相消，远处则 $x,z$ 各多一段从 $s$ 到 $|x-z|$ 的严格壁臂。固定倍位置用清洁 Harnack。

还有两项同参考比较。对任一固定紧集 $D_1$ 和 $0<s\le r\le1$、$x,y\in D_1$、$|x-y|\le 2r$，
$$
 \begin{aligned}
   h_s^z(x)&\le C_{D_1} h_r^x(x)
         (s/r)^p(r/|x-z|)^{2p}
               &&(c r\le |x-z|,\ z\in D_1),\\
   h_s^z(y)&\ge c_{D_1} h_r^x(x)(r/s)^p
               &&(|y-z|\le C_0s,\ z\in D_1).
 \end{aligned}                                                       \tag{7}
$$
常数可依固定 $c>0,C_0$。首式中 $d=|x-z|\ge r$ 时直接以近端的 $r$ 高参考窗相除，额外两段为 $(r/d)^p(s/d)^p$，$d\asymp r$ 时近端一段改用固定倍比较。第二式先把 $h_r^x(x)$ 换成 $h_r^y(y)$。在原格以 $x$ 附近固定大倍 $r$ 的共同盒为中转，记 $W$ 为该尺度到 $H$ 的共同外振幅。以任一 $w=x,y$ 为根，有
$$
 \Gamma_\xi(A_l^w,H)\asymp U_w W,\qquad
 \Gamma_\xi(A_l^w,A_r^w)\asymp U_w .
$$
这正是[两点稿 (4)](../energy/kernel.md)和[同面变化 (5)](../information/side.md)的共同段，允许 $|x-y|$ 比 $r$ 小，因两式逐个根使用。若 $r$ 不小，外因子改为常数。于是两份 $h_r$ 在对应根的值可比。从 $s$ 到 $r$ 的振幅不超过 $C(s/r)^p$，给第二式。

最后取 $D$ 在固定球内，$D_2$ 为充分大的同心闭球。对 $x\in D$、$y\notin D_2$、$s\le1$，
$$
 \begin{aligned}
 h_s^x(x),\ h_s^y(y)&\ge c_D s^{-p},\\
 \sup_{|z-x|\le1}h_s^z(y)&\le C_D s^p,\qquad
 \sup_{|z-y|\le1}h_s^z(x)\le C_D s^p(1+|y|)^{-2p}.
 \end{aligned}                                                       \tag{8}
$$
下盖用 $h_1^w(w)\ge c$，因为 $H$ 对高度一的移动近参考的比值由 (6) 上盖。第二行首项以 $y$ 为远根，分子与分母到原点固定盒共用一段。盒内 $s$ 高磁窗到该固定尺度额外付 $Cs^p$，盒外长段两者均按相同振幅双侧比较，见[两段乘积](../second.md)。末项与 (7) 首式在 $r=1$ 时相同，近端在固定紧集的参考可比，远端的距离可任意大。以上均先取原格不等式，在每个固定几何只传有限宽的条件协方差比较，再取连续梯度版本。也可用确定性紧分割和统一位置模传递，所需的不等式只在 $\mu$ 或 $\mathcal J$ 几乎处处使用。

## 基态不等式

任取 (5) 的有限正和 $h$，则
$$
 \int k(x,y)h_xh_y
       \left|\frac{v_x}{h_x}-\frac{v_y}{h_y}\right|^2
                        \,\pi(d\xi)M(dx)M(dy)
             \le\mathfrak h(v)+Cs^{-1}\|v\|^2 .
                                                                    \tag{9}
$$
具体取有界 $v\in\mathscr V$，从 $\mathfrak h(v)$ 减去 $\langle |v|^2/h,Kh\rangle$。有界型域元素的乘法和有正下盖时的倒数在型域内，来自联合闭型的 Markov 部分及常数入域。势相消，记录微分给 $h_x^2|D_y(v_x/h_x)|^2$，跳项恰为左边。丢掉前项用 (5)。一般 $v$ 以有界截断及 Fatou 传递。特别可同时用两枚正和，逐点相加两项上盖。记
$$
           R_h(x,y)=h_y/h_x,\qquad
           B_R(a,b)=R|a|^2+R^{-1}|b|^2-2\Re(\bar a b).
$$
(9) 左边是 $\int B_{R_h}(v_x,v_y)d\mathcal J$。对正数 $P,Q$，
$$
 \begin{aligned}
 B_P(a,b)+B_Q(a,b) &\ge
                (2\sqrt{Q/P}-4)|a b|,\\
 B_1(a,b)+B_Q(a,b) &\ge (Q-1)^2 |a|^2/(Q+1).
 \end{aligned}                                                       \tag{10}
$$
首式按两笔平方的算术几何平均，次式对 $b$ 配方。$B_1$ 可直接用 $h=1$，费用 $\mathfrak h(v)+C\|v\|^2$。

## 两色覆盖

先在有限大框内取随机平移的正方网格，粗格边长 $r/4$，平移在一个格内均匀。各格只取距边至少边长 $1/32$ 的内方片，独立以相同概率染成红或蓝。对 $|x-y|\ge r$，两点必在两个不同的格，同时落在内方片的概率至少 $1-2(1-(15/16)^2)>0$，再要求 $x$ 红 $y$ 蓝仍有固定正下盖。先取够大的框包括要估的紧集及完整相交格。令 $A,B$ 为红、蓝内方片的并。二者距离至少 $c r$。

每个颜色用网宽 $s$ 的细格点在该颜色内取中心，沿内方片边可略作调整，覆盖半径 $C_0s$，有界密度，即半径 $d\ge s$ 的圆内至多 $C(d/s)^2$ 枚。只需 $s\le c_1r$，$c_1$ 充分小。以下若某颜色为空则待算的交叉项为零。令 $h_A,h_B$ 为相应的 $h_s^z$ 之和。按 (6)，
$$
      h_B/h_A\le C(s/r)^\sigma\ \text{于 }A,\qquad
      h_A/h_B\le C(s/r)^\sigma\ \text{于 }B .                       \tag{11}
$$
确实己方有一枚相邻的同高响应，对方在距 $d\ge c r$ 的二幂档总共至多 $C(d/s)^2(s/d)^{2p}$。由 $p>1$ 可求和。于 $A\times B$，(11) 给 $R_{h_B}/R_{h_A}\ge c(r/s)^{2\sigma}$。由 (9) 及 (10) 首式控制交叉积分。取随机平移和颜色平均，再扩大框，得 (2)。若 $c_1r<s\le r$，直接改用 $c_1r$，常数仅改固定倍。

对 (3)，若 $t\le c_1r$ 取 $s=t$。以 $h=h_A+h_B$ 作 Schur 权，在 $A$ 上有
$$
          S_t(\mathbf1_B h)\le C S_t h_B\le C h_B
                                      \le C (t/r)^\sigma h .
$$
交换颜色亦然，故 $\|\mathbf1_A S_t\mathbf1_B\|\le C(t/r)^\sigma$。再平均并扩大框，较大 $t$ 用正压缩即可。用 $|f(x)-f(y)|\le\min(2\|f\|_\infty,\operatorname{Lip}(f)|x-y|)$，对距离从零到 $2\|f\|_\infty/\operatorname{Lip}(f)$ 积 (3)，得 (4)。

## 单侧平方

先限 $x,y$ 在任一固定紧区，$r\le |x-y|<2r$，$r\le1$。两色覆盖只用该区附近的有限格。取 $x\in A,y\in B$，(7) 给
$$
     h_B(y)\ge c h_r^x(x)(r/s)^p,\qquad
     h_B(x)\le C h_r^x(x)(s/r)^p(r/s)^2 .
$$
后式在 $d\ge cr$ 各档用 (7) 首式和点数上盖求和。因此 $R_{h_B}\ge c(r/s)^\sigma$。在 (9) 取 $h_B$ 和一，(10) 次式给 $|v_x|^2$ 的所需估计。对反向只要交换颜色。对 $r$ 到一的距离用二幂档，细宽仍用同一个 $s$，故 $\sum_{d\ge r}(s/d)^\sigma\lesssim (s/r)^\sigma$。

相隔单位以上、两点仍在固定紧区的部分用固定倍数个同类覆盖，或直接用该区中的 (7) 首式和 (8) 第一行。最后只剩一端在 $D$，另一端在 $D_2$ 外。取细宽 $s$ 的网格分别覆盖 $D$ 和 $D_2$ 外至任一大框内的所需部分。位于对应集合的磁窗之和在己方至少 $c s^{-p}$，在另一方至多 $C s^{p-2}$。近侧窗的数量至多 $C_D s^{-2}$，远侧窗在距离 $d\gg1$ 一档至多 $C(d/s)^2$，求和使用 (8)。故仍可由 (10) 次式得到两种方向的估计，费用为 $C_D s^\sigma(\mathfrak h(v)+s^{-1}\|v\|^2)$。扩大框后即得 (1)。
