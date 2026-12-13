# 首根前的归一协方差只用整张表的一阶响应即可定价

Lacia，ising-max-09。候选。接[任意两点 (1)–(2)](kernel.md)、04 [共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）和[探针矩 (1)](../../20261211-scale-information/contact/test.md)（f2feb2f7）。各比较均为两面常数，不声称恢复数值恒等式。

## 同一表

沿用两点稿的 $v,h_x,p_{xy},g_s$，$d=|x-y|_\infty>0$。置
$$
        b_s(x;v)=\frac1{|Q_s|}\int_{Q_s(x)}\frac{dz}{h_z(v)} .
$$
无须分块重算任何内表，即有
$$
     \boxed{\qquad
       p_{xy}(v)\asymp\sum_{m\ge0}g_{2^m d}\, b_{2^m d}(x;v)
           \asymp \int_d^\infty g_s b_s(x;v)\frac{ds}{s}.
           \qquad}                                                \tag{1}
$$
特别地，任意 $0\le w\le v$，
$$
           \boxed{\quad
                  p_{xy}(v)\le C\, p_{xy}(w) .
              \quad}                                             \tag{2}
$$
并且若 $h_z(v)\le A h_z(w)$ 几乎处处，则 $p_{xy}(v)\ge c A^{-1}p_{xy}(w)$。对最后一个比较无须 $w\le v$，也允许换实际切线，只须二点根全尺度可比。一般式 (2) 没有说常数可取一。

令 $L_s(x)=h_x(v_s)/(1+T_s^2)$。对每个 $z\in Q_s(x)$，
$$
                 \frac{h_z(v)}{h_x(v)}
                         \asymp \frac{L_s(z)}{L_s(x)} .
$$
确实对全表和包含 $Q_s(x),Q_s(z)$ 的 $Q_{3s}(x)$ 限制分别用 04 共同外标 (3)，比值均可在 $|z-x|$ 处读。对后一份限制，再用同一分母 $1+g_s^2 J(v|_{Q_{3s}(x)})^2$ 去除两端一阶响应的共同放大，由该稿 (2) 得式子。$z=x$ 时直接成立。$L_s(z)\gtrsim1$ 且
$$
               \frac1{|Q_s|}\int_{Q_s(x)}L_s(z)^\eta dz\le C.
$$
取 $Q_s(x)$ 的均匀概率乘 $c/g_s$ 作 04 探针矩 (1) 中的测试表，其首根倒数至多一，由真空二点型。用 $Q_{3s}(x)$ 上的共同底表，按固定倍比较即得。故固定体积分数上 $L_s(z)\lesssim1$，于是
$$
       \boxed{\quad
         b_s(x;v)\asymp
              \sup_{z\in Q_s(x)}h_z(v)^{-1}
                    \asymp L_s(x)/h_x(v) .
          \quad}                                                  \tag{3}
$$
同倍数内各项可比。用两点稿 (1) 得 (1)，再用 $h_z$ 的正系数得 (2)。

## 正测度上的能量

任意无原子有限紧支正测度 $\mu$ 满足
$$
 \begin{aligned}
     \iint p_{xy}(v)\,d\mu(x)d\mu(y)
         &\asymp \int_0^\infty\frac{g_s}{|Q_s|}
                      \int\frac{\mu(Q_s(z))^2}{h_z(v)}\,dz\frac{ds}{s},\\
     \iint p_{xy}(v)^2\,d\mu(x)d\mu(y)
         &\asymp \int_0^\infty\frac{g_s}{|Q_s|}
                      \int\frac{\mu(Q_s(z))^2}{h_z(v)}
                             P_s(z;v)\,dz\frac{ds}{s},\\
          P_s(z;v)&=\int_s^\infty g_u b_u(z;v)\frac{du}u .
 \end{aligned}                                                     \tag{4}
$$
允许两侧同为无穷。首行把 (1) 中 $s>d$ 与 $z\in Q_s(x)$ 两个限制换成 $x,y\in Q_s(z)$，变换前后按放大两倍相互包含。$g_s/|Q_s|$ 比值有界。次行先将 $P_d(x;v)^2$ 写为 $2\int_d^\infty g_s b_s(x;v) P_s(x;v)\,ds/s$，再作同一交换。$|z-x|\le2s$ 时 $P_s(z;v)\asymp P_s(x;v)$，因为 (3) 以放大固定倍给 $b_u$ 两向比较，$P_s$ 在固定倍尺度内也可比。由 Tonelli 得式。对 $d\mu=h_x(v)\,da(x)$ 的正体窗，次行的左侧就是 $\Gamma_{aa}(v)$。
