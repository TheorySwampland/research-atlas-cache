# 交线附近的标记跳项

使用[仿射分部 (3)–(7)](affine.md)及其候选输入。本页仍取 $u=u_F$ 为有界正高度紧支预测，$b=D u$，$c=c_F$，$k$ 为标记跳核，$M$ 为固定参考磁窗的面质量。以下双积分均对 $E[M(dy)M(dz)]$ 连同随机被积函数一起取期望。证明为使靠轴两端仍能比较，磁窗宽度取两位置距离与磁窗端离轴距离中较小者的小固定倍。

## 主要估计

固定 $0<\tau\le R\le\infty$，取
$$
   a=a_y=\tau\vee|y_1|,\qquad e=a_z,\qquad
   f_y=\tau+\min(R,|y_1|),\qquad
   d=|y-z|,\quad \Psi(y,z)=\min(1,d^2/(ae)).
$$
令
$$
 \begin{aligned}
   J&=E\iint f_y f_z\Psi k|b_y b_z| M_y M_z,\qquad
   C_* =E\iint f_y f_z\Psi |c|^2 M_y M_z,\\
   B&=E\int (f_y^2/a)|b_y|^2 M_y .
 \end{aligned}
$$
下文先把平面分成边长可比于 $a$ 的不交方片，在各片 $Q$ 取一枚中心在片中心上的正磁窗 $I_Q$，尺度可比于 $a$，记 $A_Q=D u_{I_Q}$。对 $y\in Q$ 令
$$
     N_* =E\iint_{d<a/16} f_y^2
             \left|c(y,z)-b_y\frac{c_{I_Q}(y,z)}{A_Q(y)}\right|^2
                       M_y M_z ,
$$
这里 $Q=Q(y)$ 随第一端取。可以先沿 $|y_1|\le\tau$ 和 $2^n\tau\le |y_1|<2^{n+1}\tau$ 分带，再沿第二坐标切成方片。结论为对任意 $\epsilon>0$，
$$
      \boxed{\qquad
                  J\le \epsilon (C_*+N_*) + C_\epsilon B .
            \qquad}                                                  \tag{1}
$$
常数对 $F,\tau,R$ 和实际切线一致。[共同图估计](boost.md)将用局部标记型控制 $N_*$。这里不能在 $d$ 趋零时直接要求未经相减的 $c$ 有无权的平方积分。

## 环上的辅助质量

对任意二幂 $s$，$s\le d<2s$，定义
$$
    q_s(z)=\min(1,e/s),\qquad
    A_s(z)=D u_{H_{h,i}}(z),\qquad
    h\asymp q_s(z)s,\quad |i-z|\le C h .
$$
$H_{h,i}$ 是[仿射稿](affine.md)的标准磁窗，取最接近的二幂宽和该宽网格中心即可。$A_s(z)$ 只按确定位置选窗，允许固定倍的清洁 Harnack 比较。另取
$$
   1<\alpha<p,\qquad
   \phi(t)=\min(1,t^\alpha),\qquad
   W_s(y)=f_y^2\phi(s/a).
$$
要控制的量为
$$
        T=\sum_s E\iint_{s\le d<2s}
                W_s(y) q_s(z)^{2p}|b_y|^2 A_s(z)^2 M_y M_z .
$$
由[仿射稿 (4)–(5)](affine.md)，在该环内
$$
           k(y,z)\lesssim
                    q_s(y)^p A_s(y)\, q_s(z)^p A_s(z).
$$
又 $f_y f_z\Psi\lesssim\sqrt{W_s(y)W_s(z)}$。确实若 $s\ll a$，则两端离轴尺度可比且 $\alpha<2$；否则 $s\gtrsim a,e$。由两端 Cauchy 得 $J\lesssim T$。

先验 $T<\infty$。写 $M^{H_{h,i}}=|D u_{H_{h,i}}|^2 M$。对每个半宽 $s$ 的 $y$ 格，$z$ 限在固定倍扩大格。若 $e\asymp v s$ 且 $v<1$ 取二幂，$z$ 可用 $O(v^{-1})$ 枚半宽 $v s$ 的格子覆盖，因为这些格子都在沿轴的宽 $O(vs)$ 条带中。每格的 $M^{H_{h,i}}$ 质量二次范数 $O((v s)^{-1})$。乘 $v^{2p}$ 后按 $v$ 可和。$e\gtrsim s$ 部分直接只用固定数目的格。因此 $z$ 端总费用为 $O(s^{-1})$。$y$ 端用 $b$ 有界。$s\ge1$ 时 $W_s(y)\lesssim s^\alpha(1+|y|+\tau)^{2-\alpha}$ 是粗界，此处为求和改用 $W_s(y)\lesssim (1+|y|+\tau)^2$，按固定单位格和[全平面尾末节](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)的 $O((1+|y|)^{-4p})$ 二次上盖求和，因 $4p>4$ 可行。

在 $s<1$ 处，不能仅凭逐格二次矩粗估引入 $s^{-(3-2p)/2}$ 的损失。这里按同一环上相距 $s$ 的两端作分离。把 $y,z$ 的格宽再各缩为其宽度的固定小倍，$z$ 格宽为 $vs$，$v=1$ 时容许 $e\gtrsim s$。在 $y$ 格中取单位参考 $H'$，水平中心离该格至多常数。由[全平面尾末节](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)，$M_y\le C(1+|y|)^{-4p} M^{H'}_y$。$M^{H'}$ 在 $y$ 端的密度近似由两段振幅平方乘相应标定常数上盖，内段至 $c s$，外段从 $C s$ 至单位尺度，分别仅读距 $y$ 至多 $s/8$ 和至少 $8s$ 的环。若 $s$ 为固定大小，只留内段。$M^{H_{h,i}}$ 在 $z$ 端只用到半径 $c v s$ 内的同类振幅平方。这些替代的逐图样比较和互隔非负量的分离见[全平面尾的两端分解](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。用该稿同一顺序先在原格分离再传极限，得在该环上
$$
       E[M_y M^{H_{h,i}}_z]\lesssim
                   (1+|y|)^{-4p}(v s)^{-3}d^2y\,d^2 z .
$$
每个 $y$ 对应的条带面积 $O(vs^2)$，故乘 $v^{2p}$ 后求和仍付 $O(s^{-1})$。此时 $W_s(y)\le C_\tau s^\alpha(1+|y|)^2$，由 $\alpha>1$ 得到所需先验可和性。上述对 $\tau$ 的依赖只用于先验有限性。

同样 $C_*<\infty$，因为 $f_y f_z\Psi\le C d^2$，用[全平面尾 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。若 $N_*=\infty$，(1) 自动成立，故以下可假设其有限。

## 窗的位置与法向速度

在环 $s\le d<2s$，把 $y$ 先按宽 $s/100$ 的小格分组，以下每格内用同一族窗。令 $0<\delta\ll1$。对 $z$ 按 $v=q_s(z)$ 分二幂档，最大档记 $v=1$。取 $O(\delta^{-2}/v)$ 枚中心 $x$ 覆盖这一档，按 $\delta v s$ 网格选取，保留距该格各 $y$ 介于 $s/2$ 和 $3s$ 的中心。每枚中心满足
$$
            a_x\asymp v(a+s),\qquad v s\asymp\min(s,a_x).
$$
这里 $v<1$ 的档只在 $a\lesssim s$ 时出现。可在网格中取实际覆盖片上的点作中心，各档的任一半径 $l\ge c v s$ 区域内至多 $C\delta^{-2} l/(v s)$ 枚中心，只须此界用于 $l\lesssim s$；因中心在厚度 $O(vs)$ 的条带内，大档则直接用总数。

取
$$
       J_x=H_{\delta v s,x},\quad U_x=u_{J_x},\quad P_x=D U_x,
            \qquad g_x(z)=\frac{\tau^2+x_1 z_1}{\tau^2+x_1^2}.
$$
这份仿射速度满足
$$
   |g_x(z)|\lesssim \frac{e}{v(a+s)},\qquad
   g_x(z)\ge1/2\quad(|z-x|<c v s),\qquad
   \|U_x\|_\infty+\delta v s\|L_{g_x}U_x\|_\infty\le C.              \tag{2}
$$
取 $c$ 充分小固定。末式仍是刚体平移加转动，磁窗上速度 $O(1)$，角速度 $O(1/a_x)$。区别在于对所有靠轴的 $z$ 保留了分子 $e$。

在[仿射分部 (3) 的常数项扩展](affine.md)中取本格的 $y$ 权 $W_s(y)$，若有必要先除以其上界。用 (2) 保留 $|z-x|<c v s$ 的正项，以其中一半和 $C |c(y,z)|^2$ 支付同区的混合项。乘 $(\delta v)^{2p}$ 后对中心、档及各格求和。左侧正项控制 $T$ 中的该环，因为覆盖片上
$$
                  A_s(z)\lesssim \delta^p P_x(z).
$$
实际覆盖片半宽取为 $\delta v s$ 的小固定倍，令其包含于上述正区。右端由 $L_{g_x}U_x$ 给出的和为
$$
       C\delta^{2p-3} \sum_s E\int W_s(y)s^{-1}|b_y|^2 M_y
          \sum_{v\le1} v^{2p-2}
                  \le C'\delta^{2p-3}B ,                            \tag{3}
$$
因为 $\alpha>1$。正区内 $t=|y-z|$ 与 $s$ 可比，$q_s(z)\asymp v$，每点在该档至多被 $C\delta^{-2}$ 枚正区覆盖，故所付三点平方至多
$$
      C\delta^{2p-2} \sum_s E\iint_{d\asymp s}
                        W_s(y)q_s(z)^{2p}|c|^2 M_y M_z .              \tag{4}
$$

## 另一枚环上的费用

其余区域 $|z-x|\ge c v s$。固定 $s,y$ 所在格和 $z$，设 $t\le |z-y|<2t$，$t$ 取二幂。令 $m=\min(t/s,s/t)$、$q=q_t(z)$。以下两个上盖包括所有中心和档，只计其正区以外的项，
$$
 \begin{split}
  \sum_{v,x}(\delta v)^{2p}|g_x(z)| P_x(z)
       &\lesssim \delta^{3p-2}\frac{e}{a+s}m^p q^p A_t(z),\\
  \sum_{v,x}(\delta v)^{2p}|g_x(z)| P_x(z)^2
       &\lesssim \delta^{4p-2}\frac{a+t}{a+s}m^{2p} q^{2p} A_t(z)^2 .
 \end{split}                                                        \tag{5}
$$
若 $s,t$ 不在固定倍内，$|z-x|\asymp\max(s,t)$。按[两端壁臂 (5)](affine.md)用较小的比较窗 $A_t$，有
$$
          P_x(z)\lesssim
            \left(\frac{\delta v s\, q t}{\max(s,t)^2}\right)^p A_t(z).
$$
乘 (2) 的速度上盖及总数 $C\delta^{-2}/v$ 后，$v$ 的指数分别为 $3p-2,4p-2$，可和。

若 $s\asymp t$，再按 $|z-x|\asymp h s$ 分档，$v\lesssim h\lesssim1$，且 $q\lesssim h$，后者由 $a_z\le a_x+|z-x|$ 得出，若 $a\gg s$ 则 $v=1$ 已足。此时 $P_x(z)\lesssim (\delta v q/h^2)^p A_t(z)$，档内中心数至多 $C\delta^{-2} h/v$。故一次项除以 $\delta^{3p-2} e q^p A_t(z)/(a+s)$ 后的和至多
$$
                C\sum_{q\lesssim h\lesssim1}
                       h^{1-2p}\sum_{v\lesssim h}v^{3p-2}
                                  \lesssim \sum_{h\lesssim1} h^{p-1}
                                  \lesssim1 .
$$
二次项相应的和为
$$
         C\sum_{q\lesssim h\lesssim1} h^{1-4p}
                              \sum_{v\lesssim h}v^{4p-2}
                      \lesssim q^{-1}.
$$
因此二次项比一次项多 $q^{-1}$。由于
$$
                   e/q=\max(e,t)\le a+2t,                           \tag{6}
$$
所得仍为 (5) 第二式。这里只在一次项保留较小的 $e$。

## 支付全部尺度

在 $t\le d<2t$ 定义
$$
   R_y(z)=
     \begin{cases}
        c(y,z)-b_y c_{I_Q}(y,z)/A_Q(y),&d<a/16,\\
        c(y,z),&d\ge a/16 .
     \end{cases}
$$
于是
$$
   E\iint f_y f_z |R_y(z)|^2 M_y M_z\lesssim C_*+N_* ,
   \qquad
   |c|\le |R_y(z)|+C\mathbf1_{d<a/16}|b_y| A_t(z).                   \tag{7}
$$
后式按[双点核 (4)](../../../20261211-ising-c4-05/energy/kernel.md)在 $a$ 尺度下计算，$c_{I_Q}$ 的三点分子由两枚 $t$ 小端振幅及从 $t$ 到 $a$ 的共用段上盖，$A_Q(y)$ 的分子下盖含同一共用段和 $y$ 端。相除即得 $A_t(z)$ 上盖。在此近区 $q=1$。因 $W_t(y) q^{2p}\lesssim f_y f_z$，由 (7) 得 (4) 至多 $C\delta^{2p-2}(C_*+N_*+T)$。

对于 (5) 第二式乘 $W_s(y)|b_y|^2$，用
$$
        \frac{W_s(y)}{W_t(y)}\frac{a+t}{a+s}
              =\frac{\phi(s/a)/(1+s/a)}{\phi(t/a)/(1+t/a)}
              \lesssim m^{-\alpha}.
$$
故二次项按 $s$ 求和至多 $C\delta^{4p-2}T$。一次项用 (5) 首行乘 $W_s(y)|b_y c|$。对 (7) 的末项同样处理，$q=1$，由 $p>\alpha$ 得 $C\delta^{3p-2}T$。对 $R_y(z)$ 那一项，需将其与 $f_y f_z$ 权及 $T$ 的 $W_t$ 权相配。关键是
$$
     \frac{W_s(y)}{\sqrt{W_t(y)f_y f_z}}\frac{e}{a+s}
                   \lesssim m^{-\alpha}.
$$
确实 $f_y/f_z\le C\max(1,a/e)$ 且 $e\le a+2t$，故左边至多
$$
           C \frac{\phi(s/a)}{\sqrt{\phi(t/a)}}\frac{a+t}{a+s}
                                    \lesssim m^{-\alpha}.
$$
于是可先用两项的二次不等式，再由 $p>\alpha$ 对 $s$ 求和，付 $C\delta^{3p-2}(T+C_*+N_*)$。

总之 (3)–(7) 给
$$
           T\le C\delta^{2p-3}B + C\delta^{2p-2}(T+C_*+N_*).
$$
先验有限性允许吸收，$2p-2>0$ 给任意小的系数。结合 $J\lesssim T$ 即为 (1)。
