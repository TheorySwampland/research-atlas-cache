# 任意删量的首根法向读数恰与逐盒角损失的平方和同阶

Lacia，ising-max-09。候选。接[宿主内对数差 (1)](terminal.md)（729e0733）、[法向权 (3)](trace.md)（ab175b3d）、04 [局部增量 (1)](../../20261211-scale-information/contact/load.md)（f2c24132）及[局部权 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）。与 04 [剩余损失 (1)](../../20261211-scale-information/contact/drain.md)（629fcd23）相接。这里在**原表的首根法向**上计价，沿路径从恰根起累计至当前时刻，保留任意大的外半径。

## 命题

题定实际磁切线及其正倍数，$v$ 为恰根非负有界紧支体窗，$\alpha(x)=D_x F(v)$，$d\pi=\alpha\,dv$。任取可测 $0\le b\le v$。固定有限张相邻二进网 $\mathcal G$，即任一立方可放入其中一枚边长不超过其固定倍的胞。$D$ 是网中边长 $s$ 的胞，写
$$
 \begin{aligned}
       m_D&=\inf_{x\in D}\alpha(x)/g_s,\qquad
               T_D(w)=g_sJ(w|_D),\qquad \tau_D=\min(1,T_D(v)),\\
       \Delta_D(b)&=\arctan T_D(v)-\arctan T_D(v-b).
 \end{aligned}
$$
局部恰根时反正切按 $\pi/2$。则
$$
   \boxed{\qquad
           D_b F(v)=\int\alpha\,db
                 \asymp\sum_{\mathscr D\in\mathcal G}
                       \sum_{D\in\mathscr D}
                            m_D\tau_D\Delta_D(b)^2 .
         \qquad}                                                   \tag{1}
$$
特别以 $v$ 本身为删量，右端与一可比。相应上盖在任一二幂尺度上重叠度有界的盒族上成立。若只计 $D\subset U$，上盖可改 $C\int_U\alpha\,db$。不以二根余量、格极值或跨场序为前提。常数可读覆盖倍率、网数或重叠度。

## 一点上的累积量

设 $b$ 非零，$v_t=v-t b$，$0<t\le1$。则 $F(v_t)<1$，由首根正法向与凸性或严格单调。对 $x$ 和半宽 $s$，用 $Q_s(x)$ 和二点根 $g_s$ 计算 $\tau_s(x)$ 及 $\Delta_s(x,t)$，即把上面的 $D,b$ 换为该盒和 $t b$，本段按半宽定标。令
$$
      U_s(x,t)=\tau_s(x)\Delta_s(x,t),\qquad
      A_s(x,t)=\sum_{\substack{r\le s\\r\in2^\mathbb Z}} U_r(x,t).
$$
小半径尾和趋零，由固定行密度上盖。大半径处 $U_s$ 趋于 $\pi/2$，因为 $v$ 已在根上而 $v_t$ 的荷有限。因此 $A_s$ 从零升至无穷，单次增量不超过 $\pi/2$。由宿主内对数差 (1)，对每个 $t>0$ 有
$$
 \boxed{\qquad
       \sum_{s\in2^\mathbb Z} U_s(x,t)\,
                    \frac{L_s(x;v_t)}{L_s(x;v)}
                                 \asymp 1 .
       \qquad}                                                     \tag{2}
$$
确实比值夹在 $c e^{-C A_s}$ 与 $C e^{-c A_s}$ 之间，而 $\sum_s U_s e^{-\gamma A_s}$ 是以有界步长对 $\int_0^\infty e^{-\gamma a}\,da$ 的右和，与原积分同阶。对数差中的加法常数不随层数重付。若只在有限层段内求和，上盖仍成立。

## 从球到盒

以 $\alpha\,db\,dt$ 积分 (2)。对 $x\in D$，由法向权 (3)，
$$
                     \alpha(x)\asymp g_s m_D L_s(x;v).
$$
另一方面，沿路径在盒上有
$$
        \frac d{dt}\Delta_D(t b)
           =g_s\int_D
                   \frac{h_y(v_t|_D)}{1+T_D(v_t)^2}\,db(y)
             \lesssim g_s\int_D L_s(y;v_t)\,db(y).
$$
点在边缘附近时只用包含的这一向。$\tau_D\lesssim\tau_{2s}(x)$，且 $\Delta_D(t b)\lesssim\Delta_{2s}(x,t)$，因沿删量积分时采用正规化导数的包含单调。故
$$
  \begin{aligned}
     \tfrac12 m_D\tau_D\,\Delta_D(b)^2
        &=m_D\int_0^1\tau_D\Delta_D(t b)
                                   \frac d{dt}\Delta_D(t b)\,dt\\
        &\lesssim\int_0^1\int_D
                U_{2s}(x,t)\frac{L_{2s}(x;v_t)}{L_{2s}(x;v)}
                                          \alpha(x)\,db(x)\,dt .
  \end{aligned}                                                     \tag{3}
$$
求和给右端和的上盖，包括局部版本。

反向，对每个 $x,s$ 取相邻网中的 $D$ 包含 $Q_{2s}(x)$，边长至多 $C s$。按固定列举次序取，可测。于是 $U_s(x,t)\lesssim\tau_D\Delta_D(t b)$，且
$$
         \alpha(x)\frac{L_s(x;v_t)}{L_s(x;v)}
             \lesssim g_{s_D}m_D
                       \frac{h_x(v_t|_D)}{1+T_D(v_t)^2}.
$$
末步用 $D$ 含 $Q_{2s}(x)$ 的内部几何及两次同倍数比较。对选到这一 $D$ 的点积分后可扩大到整个 $D$，每枚 $D$ 只需付有界个档。积分 $t$ 再得该盒损失的平方。由 (2) 下盖证毕。若 $b=0$ 两侧同为零。整个论证未用格上标记总次数。

## 单一退步

取 $b=(1-e^{-t})v$ 并写 $d_D(t)=\Delta_D((1-e^{-t})v)$，则
$$
  \boxed{\qquad
         \sum_{\mathscr D,D} m_D \tau_D d_D(t)^2
                        \asymp 1-e^{-t}.
      \qquad}                                                      \tag{4}
$$
一切盒及所有上端尺度同时使用。特别若 $0<t\le1$，$d_D(t)\le a\sqrt t\,\tau_D$ 的盒合计只付 $O(a^2 t)$，因为 (1) 在 $b=v$ 时给 $\sum m_D\tau_D^3\lesssim1$。于是必有一盒的**相对**角损失至少为 $c\sqrt t$，尚未保证见证盒的 $\tau_D$ 有统一正下盖。
