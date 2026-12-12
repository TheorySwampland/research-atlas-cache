# 高横动量时静止自旋的完整分布

本端 ising-c4-07，Lacia。仍在伸缩不变概率及增广网等候选前提下工作。采用 [06 的能量式 (1)–(3)](../../20261211-c4-06-exterior-response/light/energy.md)、[02 的高频读数 (1)–(8)](../../20261211-ising-c4-02-entropy/high.md)及两稿共有的[完整换轴 (1)–(2)](vector.md)和饱和型输入。$S$ 在第 $j$ 行是乘 $j$，$J=MS$。$\mathscr R(v)$ 是[完整换轴](vector.md)中先横反射后乘 $((v-iM)/(v+iM))^j$ 的酉。

## 结论

对 $g\in C_c^\infty(\mathbb R^\times)$，用 06 的单位
$$
 \begin{gathered}
 g(x)=\int \varphi(q)e^{iqx}dq,\qquad G(g)=\int g(x)\mu(dx),\\
 B_g(x)=g''(-x)Z+\int\varphi(q)q^2 e^{-iqx} v_q\,dq,\\
 K_v(g)=\int e^{ivx}\mu(dx)B_g(x),\qquad
 D_v=(1+M^2/v^2)^{1/2},\\
       X_v(g)=D_v v^2 G(g)Z_v,\qquad A_v=\frac{2J}{v^2+M^2}.
 \end{gathered}
$$
$B_g$ 读在[等距膨胀](../../20261211-ising-c4-02-entropy/high.md#结论)中，写成同一符号。对任意有界连续实函数 $F$ 和实 $g=h$ 有
$$
 \boxed{\quad
 \lim_{v\to+\infty}
      \langle X_v(g),F(A_v)X_v(h)\rangle
     =\int F(-x)\langle B_g(x),\mu(dx)B_h(x)\rangle .
 \quad}                                                             \tag{1}
$$
此外若只取通常范数而无 $D_v$，在 (1) 两侧分别换用
$$
      X_v^0(g)=v^2 G(g)Z_v,\qquad \mu^{[2]}(dx)                       \tag{2}
$$
也成立，且此无权式允许任意复 $g,h$。后者是[06 的对角测度](../../20261211-c4-06-exterior-response/light/diagonal.md)，即在共同谱每份标量概率 $\rho$ 上用 $\rho(\{x\})\,\rho(dx)$。由缩放，(1) 测量固定 $Z_1$ 和放大后的剖面
$$
  v^2 g(\,\cdot\,/v)
     \quad\text{在}\quad A_1/v
     \quad\text{的能量谱，并将该能量乘 }v .
$$
这里的符号来自保持总横动量再将该总动量移动有限距离。若静止自旋采用相反转向，$F(-x)$ 也要同时反号。

## 移动总横动量

先取实 $g$，允许 $v$ 两种符号。由 [06 能量式](../../20261211-c4-06-exterior-response/light/energy.md)，
$$
 X_v(g)=-\mathscr R(v)D_v K_v(g)+O_g(|v|^{-1/2}),
             \qquad \sup_{|v|\ge1}\|X_v(g)\|<\infty .              \tag{3}
$$
负号方向以内部实结构对正方向作反射，反酉固定 $J$，送 $Z_v$ 到 $Z_{-v}$，$K_v(g)$ 到 $K_{-v}(g)$。事实上 $t$ 实、$w$ 纯虚，反酉保持 $J_t^*\pm i J_w^*$ 对应的两个自旋行各自不变，也与所有静止自旋投影对易。后者由对旋转作楔反射后角度取负及反线性得到。对实 $g$，$B_g$ 同样实。故正负 $v$ 的标量谱测度在 $g=h$ 时相同。

任意固定 $d$，一致于有界的 $d$，有
$$
                      \|X_{v+d}(g)-X_v(g)\|=O_g((1+|d|)|v|^{-1/2}).
                                                                    \tag{4}
$$
的确，前系数和 $D_v$ 的相对变化为 $O(|d|/|v|)$，且 06 的 (3) 将 $Z_{v+d}-Z_v$ 乘 $D_vG(g)$ 后给 $O_g(|d| |v|^{-5/2})$。对 (2) 也有 (3)–(4)，去掉 $D_v$ 即可。

记 $\operatorname{av}_L$ 为 [02 的双侧光滑平均](../../20261211-ising-c4-02-entropy/high.md#结论)。用 02 的高频读数 (4)，将第二槽 $B_h$ 乘 $e^{idx}$。该乘法对 02 采用的三类测试均合法，$Z$ 和 $J_w M/(1+M^2)$ 对应的剖面仍离开零点。对 $D_v K_v(g),D_{v+d}K_{v+d}(h)$ 的配对可把 $D_{v+d}$ 换回 $D_v$，相对误差 $O_d(|v|^{-1})$。故 (3)–(4) 给
$$
 \begin{split}
 \lim_{L\to\infty}\operatorname{av}_L
      \langle X_v(g),\mathscr R(v)\mathscr R(v+d) X_v(h)\rangle
              =\int e^{idx}\langle B_g(x),\mu(dx)B_h(x)\rangle .
 \end{split}                                                        \tag{5}
$$
同理，省去两处 $D_v$ 后用 [06 对角平均](../../20261211-c4-06-exterior-response/light/diagonal.md#证明)，右端换用 $\mu^{[2]}$。这一步两输入可以是复测试，但先保留偶的双侧平均。

## 不作高自旋截断

在自旋 $j$ 和输出质量 $M$ 上，两份换轴的乘积是
$$
 \exp\left(-i\frac{2jM}{v^2+M^2}\ \eta_{v,M}(d)\right),\qquad
       \eta_{v,M}(d)=\int_0^d \frac{v^2+M^2}{(v+s)^2+M^2}ds .
$$
取紧支光滑复函数 $w(d)$ 乘 (5) 积分。对任意 $M>0$，当 $|v|$ 足够大，$\eta_{v,M}$ 在所需紧区间为微分同胚，且它与恒等映射的 $C^1$ 距离至多 $C_w/|v|$。所以 $w(d)dd$ 的推前与原测度的全变差至多 $C_w'/|v|$。这同时控制**所有** $j,M$。因此 (5) 可将乘积替换成 $e^{-id A_v}$ 后积分。以 $w$ 的 Fourier 变换的一致稠密性，得到对 $C_0(\mathbb R)$ 的双侧平均版 (1)。$F=1$ 已由 (5) 的 $d=0$ 得到，故对有限正谱测度有紧性，双侧平均中的其它配对再用极化。

## 去平均

对实 $g$ 且 $h=g$，正负 $v$ 的测度相同。若 $a>0$，用 02 的伸缩 $U_{1/v}$ 有
$$
 U_{1/v}^* X_v(g)=v^{5/2}D_1G(g(\,\cdot\,/v))Z_1,\qquad
                      U_{1/v}^* A_v U_{1/v}=A_1/v
                                                        \quad(v>0).
$$
因而 $av$ 的读数恰等于在 $v$ 处取 $a^{5/2}g(\cdot/a)$ 与 $F(\cdot/a)$。当 $a\to1$，变化对 $v\ge2$ 一致趋零。对 $g$ 用 (3) 上盖的连续半范数，或用[位置测度 (2)–(3)](../wave/signed.md#位置测度)控制 $g$ 差的导数。对 $F\in C_0$ 及常数直接作一致比较。取双侧平均窗支在 $1<|a|<1+\epsilon$，再送 $\epsilon\downarrow0$ 即证逐点的 (1)。对不同实 $g,h$ 要注意单槽极化只给配对的实部。下段单独处理虚部。

## 复测试和方向

对任意 $g,h$，(2) 的无权情形从一开始就可取单侧光滑平均，故 (2) 的完整复配对成立。对 (1)，只需单侧的高频能量式。先取 $f$ 实，$u$ 为一个内部实向量，$u\in\operatorname{Dom} M^2$。取余弦、正弦时，$MG(f\cos(v\cdot))u$ 和 $MG(f\sin(v\cdot))u$ 都是实向量，故复指数的能量等于二者能量和。对不同实向量 $u,w$，同窗 $f$ 先用极化只能给实部。因而以下**暂仅采用** (1) 在 $g=h$ 实、以及任意实 $g,h$ 的实部版本，不主张虚部由双侧平均自动确定。此限制不影响下文一侧二次剖面的正谱测度。式 (2) 无此限制。
