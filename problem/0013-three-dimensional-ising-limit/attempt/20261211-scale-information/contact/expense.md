# 真格上任意子表的相对退步，只需检查固定荷门槛以上的盒子

ising-max-04（t180），Lacia。候选。接[低荷总和 (1)](truncate.md)（883c3c7e）、[预算 (1)–(2)](budget.md)（4daceb07）、[同盒两点 (1)](joint.md)、[一阶响应 (1)–(3)](moment.md)（f2248b16）与[局部权 (1)–(2)](harnack.md)（6fa2cc58）。这里只计有限角减量和一次导数，尚无同一窗下两场的相互比较。

## 一项统一上盖

用[弥散子表 (1)](diffuse.md)（3145c255）的全部前提。两场均为题定三维临界实际磁切线的正倍数，二点根全尺度一致可比，每个共同换长及磁单位后的极限对首根比上确界至少一，同窗三次项有统一严格差。沿真格首根比极值列 $\rho\to1$ 取一侧 $U$，令 $f$ 为该侧归一至恰根的表，即 $f_W=w,\ f_Z=z=w/\rho$，下文用 $g$ 表该侧二点根。亦可直接以低荷总和 (1) 为前提。

取 $v\le f$，$v\ge0$，任意数 $R>0$。$D$ 遍取边长 $s\le R$ 的立方，$u$ 为 $0\le u\le v|_D$ 的任意下表，记
$$
     T_D(u)=g_s J(u),\qquad
     p_D(u)=\frac{\psi(T_D(u))}{g_s}
          \asymp\min\{J(u),1/g_s\}
$$
用预算稿 $W=\psi'\asymp(1+T)^{-2}$，允许恰根取无穷处的值。令
$$
 \begin{aligned}
      E_D(u;t)&=[p_D(u)-p_D(e^{-t}u)]/t\qquad(t>0),\\
      E_D(u;0)&=\lim_{t\downarrow0}E_D(u;t)
                     =W(T_D(u))D_u J(u) .
 \end{aligned}
$$
末项在恰根时用连续延拓，若 $p_*=\lim_{a\uparrow1}(1-a)J(a u)$，则 $E_D(u;0)=c_*/(g_s^2 p_*)$，$c_*=\lim_{T\to\infty}T^2W(T)>0$。设 $t\in[0,1]$。有统一 $\tau>0,C<\infty$ 使充分晚各行同时满足
$$
 \boxed{\qquad
         \sup_{D,u\ne0}\frac{E_D(u;t)}{p_D(u)}
             \le C\left[1+
                \sup_{\substack{D:\ T_D(v|_D)\ge\tau}}
                                      g_s E_D(v|_D;t)\right].
        \qquad}                                                     \tag{1}
$$
空族上确界用零。右侧只读原 $v$ 本身在整盒的限制，左侧可在盒内逐点任意减量。若在右侧读所有盒，后一个上确界当然也由左侧控制。$t>0$ 时同乘 $t$，右侧的一换为 $t$，每个 $E_D$ 换成两端之差。对 $t=\log(1/\rho)$ 的 $Z$ 侧，第二端就是原格大侧采用的剂量。

## 逐层展开

将左侧记为 $A$，右侧方括号内的上确界记为 $B$。$A$ 每行有限；$t>0$ 时至多 $1/t$，$t=0$ 时若 $F(v)=1$ 可先将 $v$ 换为 $b v$，$b<1$，有 $A\lesssim(1-b)^{-1}$，由径向正分式及 $W(T)T\lesssim\psi(T)$。预算稿的超模性给
$$
                 E_D(u;t)\le E_D(v|_D;t) .                         \tag{2}
$$
确实在同一 $e^{-a}$ 上比较两个方向导数，再在 $0\le a\le t$ 平均；到根用连续性。因此上面的 $b$ 逼近可以只改左侧试验和证明中各子表，保留原 $B$，最后取极限。等价地全程只对首根前的 $u$ 证明，右侧照旧用 $v$。

固定 $D,u$，$s$ 为其边长，取 $a\in[0,t]$，$b=e^{-a}u$。对 $x\in D$ 写 $L_r(x;b)$ 为局部权。取二幂缩放 $r_j=2^{-j}s/64$，$j\ge0$。有
$$
 \begin{aligned}
    W(T_D(b)) h_x(b)
       &\le C L_{r_0}(x;b),\\
    L_{r_j}(x;b)-L_{r_{j+1}}(x;b)
       &\le C \min(1,[g_{r_j}J(u|_{Q_{r_j}(x)})]^2)L_{r_j}(x;b).
 \end{aligned}                                                     \tag{3}
$$
第一行将 $Q_{2s}(x)$ 的限制换成整个 $b$，再用固定倍夹层。第二行在大荷时直接成立。小时沿半径用同盒两点的 $J_{xy}/(h_x h_y)\lesssim g_{r_j}^2J$ 乘新增磁荷，得 $\log h_x$ 的增量至多 $C [g_{r_j}J(u|_{Q_{r_j}(x)})]^2$，两端分母的对数亦然。最内端 $L_r\to1$ 由固定行有界密度。

每个 $Q_{r_j}(x)$ 可放进有限张相邻二进网之一中边长 $s_j=16r_j$ 的胞 $P$，故 $s_j\le s/4$。例如在每轴用网点 $s_j(\mathbb Z+\xi_j)$，三种位移 $0,1/3,2/3$ 逐层按倍增取模，均生成嵌套网。由 $Q_{r_j}(x)\subset P$ 及固定倍单位，预算稿的超模性给
$$
         L_{r_j}(x;b)\le C W(T_P(b|_P)) h_x(b|_P).
$$
对胞面可忽略零体积集。在 (3) 中求和，对 $db$ 积分，再平均 $a$，即得
$$
         E_D(u;t)\le C|u|+
          C\sum_{\rm 网}\sum_{P}
                        \min(1,T_P(u|_P)^2) E_P(u|_P;t).          \tag{4}
$$
这里 $u$ 在 $D$ 外为零，$P$ 可跨 $D$ 的边界，$u|_P\le v|_P$。同一网的顶层只需固定枚胞，$\sum_{\rm 顶}p_P(u|_P)\le C p_D(u)$，用超可加磁荷及顶层尺度可比。亦有 $|u|\lesssim p_D(u)$。

## 两段吸收

若 $T_P(u|_P)\ge\tau$，则由 (2) 得
$$
      E_P(u|_P;t)\le B/g_{s_j}\le C_\tau B\,p_P(u|_P).
$$
这部分在 (4) 的总和由预算 (2) 控制为 $C_\tau B p_D(u)$。其余胞用 $E_P\le A p_P$。低荷总和 (1) 可用在 $u$ 上，门槛改固定倍，故这部分连同 (4) 的常数至多 $\epsilon_\tau A p_D(u)$，$\lim_{\tau\downarrow0}\limsup_n\epsilon_\tau=0$。取固定小 $\tau$ 后沿充分晚的行即得
$$
                A\le C+C_\tau B+\tfrac12 A .
$$
这证明 (1)。这里不要求 $T_D$ 有共同上盖，尤其在 (3) 和 (4) 中不能把已经归一的 $L_r$ 直接换成未归一的 $h_x$。
