# 保持全部一时边际的伸长补偿

固定一条实际切线和一条时间轴，记真面平稳过程为 $\xi_t$，平面律为 $\pi$，转移 $P_t=e^{-tH}$。用[真面 Markov 性][plane]、t13v [磁乘法 (1) 的条件上盖][magnetic]、[05 真面链式法则 (1)–(3)][chain]及所引候选输入。本页与[实伸长](real.md)的区别在于使用连续切线的物理梯度，得到精确的补偿势。

取 $a<b$，实光滑体窗 $f$ 支在 $(a,b)\times\mathbb R^2$ 的紧子集。以下 $V_t=\xi(f(t,\cdot))$ 表面上的乘法势。令
$$
 \begin{aligned}
      l_t(\xi)&=E[\exp\{\int_a^t V_r(\xi_r)\,dr\}\mid\xi_t=\xi],\\
      r_t(\xi)&=E[\exp\{\int_t^b V_r(\xi_r)\,dr\}\mid\xi_t=\xi],\\
      w_t&=\sqrt{l_t r_t},\qquad
      v_t=\tfrac12(\log l_t-\log r_t),\qquad
      Z=\int w_t^2\,d\pi .
 \end{aligned}
$$
$Z$ 是未伸长的体窗配分，与 $t$ 无关。记 $\Gamma(u)$ 为物理梯度的平方对位置积分后的面函数，即 $H(u^2)=2u H u-2\Gamma(u)$。下文会给出足够的定义域。

## 结论

对 $q>0$ 记 $\lambda=q^{-1/2}$，设
$$
 \begin{aligned}
     C_t&=\partial_t v_t-\Gamma(v_t),\\
     V_{q,t}&=V_t+(q-1) C_t,\qquad
     l_{q,t}=w_t e^{\sqrt q\,v_t},\qquad
     r_{q,t}=w_t e^{-\sqrt q\,v_t}.
 \end{aligned}
$$
当 $q$ 在一的某个邻域内，以下正密度在原平稳过程下积分为一，
$$
 \boxed{\quad
    \frac{1}{Z}
      w_a(\xi_{\lambda a})^{1-\sqrt q}
      w_b(\xi_{\lambda b})^{1-\sqrt q}
      \exp\left\{\lambda\int_a^b V_{q,t}(\xi_{\lambda t})\,dt\right\}.
       \quad}                                                       \tag{1}
$$
在这份密度下，每个 $a\le t\le b$ 的 $\xi_{\lambda t}$ 都有同一指定的边际 $w_t^2\,d\pi/Z$。实际上，左右的局部权给定该面时恰为 $l_{q,t},r_{q,t}$。势 $V_{q,t}$ 对 $q$ 仿射。端面权显式依赖 $\sqrt q$，不能省略。

## 两份原始权的正则性

以下用区间 $I\subset[a,b]$ 及 $\lambda\in[1/2,2]$。由[磁乘法稿][magnetic]在 (1) 前后的条件二次矩估计，$V_t$ 及 $\partial_t V_t,\partial_t^2 V_t$ 的绝对值都可用下面的 $W_t$，
$$
          \|P_h W_t\|_\infty\le C(1+h^{-\beta}),\qquad 0<h\le 2(b-a).
$$
这里 $t$ 固定时只变动面窗，常数对 $t$ 一致。对非负面函数族 $W_t$，若
$$
   \sup_{\lambda\in[1/2,2],\,u\in I}
      \left\|\int_{I\cap[u,\infty)} P_{\lambda(t-u)} W_t\,dt\right\|_\infty
                                                            \le B ,
                                                                    \tag{2}
$$
则从 $u$ 起给定 $\xi_{\lambda u}$ 后，对应时间积分的 $n$ 阶矩至多 $n! B^n$。按时间顺序积分，逐次从最右边用 Markov 性即得。向后版本用可逆性。上述三个 $W$ 可取 $B=C(|I|+|I|^{1-\beta})$，所以每个固定强度的条件指数矩都可在短段求和，再分段相乘。用 Jensen 也得相反的正下盖。

因此 $l_t,r_t$ 及其倒数一致有界，且 $\partial_t l_t,\partial_t r_t$ 在面上也一致有界。为核对后一句，向前写
$$
       l_t(\xi)=E_\xi\exp\left\{\int_0^{b-a}
                                     V_{t-h}(\xi_h)\,dh\right\},
$$
$V$ 在区间外取零。差商只改确定的时间剖面；剖面的一、二阶导数由同一条件积分上盖及 Hölder 控制，故一阶导数在 $L^\infty$ 意义存在且连续。可先在 Markov 路径积分内用体磁场的光滑测试和均方导数，再用上述一致条件矩界控制 Taylor 余项。$r_t$ 用 $t+h$ 同理。

左、右权满足
$$
          \dot l=(V-H)l,\quad l_a=1,\qquad
                  -\dot r=(V-H)r,\quad r_b=1 .                     \tag{3}
$$
按时间排序的级数给 Duhamel 积分式，因 (2) 可逐段绝对求和。$V_t l_t,V_t r_t$ 在二次空间中连续，故用积分式与已证时间导数取单侧差商得 (3)，并给 $l_t,r_t\in\operatorname{Dom}H$。从而 $|H l_t|+|H r_t|$ 受 $C(1+|V_t|)$ 控制。

## 平方场及其条件积分

对 $(l_t,r_t)$ 的任意光滑函数 $F$，在实际取值矩形的邻域只须二阶连续，链式式为
$$
    H_1 F(l_t,r_t)
       =\sum_i F_i H z_i-\sum_{i,j}F_{ij}\Gamma(z_i,z_j),
             \qquad (z_1,z_2)=(l_t,r_t) .                          \tag{4}
$$
$H_1$ 是 $P$ 在 $L^1(\pi)$ 上的生成元，仍用非负号约定。$\Gamma(z_i,z_j)$ 由[05 链式公式][chain]中的能量测度总量延拓，型域收敛给一次收敛，因为
$$
           \|\Gamma(u,v)\|_1\le\|H^{1/2}u\|_2\,\|H^{1/2}v\|_2 .
$$
二次域中任一有界 $z_i\in\operatorname{Dom}H$ 可先用 $P_\delta z_i$，再用同一上界的紧支面柱函数替代 $z_i$，按 $H$ 图范数逼近。若要正下盖，可将柱函数先截到同一正区间。这给有同样取值范围的正高度预测逼近。对它们用 [05 公式 (2)][chain]，右边趋于 (4) 的一次极限，利用系数有界依概率收敛、梯度配对一次收敛。由 $H_1$ 闭性得 (4)，该式亦给右端关于 $t$ 一次连续。乘积及一次链式法则给 $\Gamma(F(z))=\sum F_i F_j\Gamma(z_i,z_j)$，可先对同一预测逼近取极限，使用 (4) 对 $F$ 及 $F^2$ 的配对或一阶梯度的闭性。

$W_t=\Gamma(l_t)$ 对整段也满足 (2) 的一个有限 $B$。确实由 (4)，对 $u<h\le b$，
$$
 \begin{aligned}
  2\lambda\int_u^h P_{\lambda(t-u)}\Gamma(l_t)\,dt
     ={}&P_{\lambda(h-u)}l_h^2-l_u^2\\
        &-2\int_u^h P_{\lambda(t-u)}
                                [l_t(\partial_t-\lambda H)l_t]\,dt .
 \end{aligned}                                                     \tag{5}
$$
等式先在一次空间成立，右端由 (3) 及 $V$ 的条件积分界一致有界。将时间反过来同样成立，时间导数变号而上盖不变。$r$ 相同。由于 $l,r$ 有共同正下盖，$\Gamma(v)$ 至多为两项平方场之和的固定倍。因此 $\int_a^b |C_t(\xi_{\lambda t})|\,dt$ 有一致的小正强度指数矩，且左右条件版本可用。这里并未假定每个时刻的平方场有指数矩。

## 验证补偿

用 (3)–(4) 对 $\log w$ 和 $v$ 展开。依 $H_1$ 在 (4) 上的约定，
$$
 \begin{aligned}
       \dot v&=V-\tfrac12\left(Hl/l+Hr/r\right),\\
       H_1 w/w&=\tfrac12\left(Hl/l+Hr/r\right)+\Gamma(v)=V-C,\\
       \partial_t\log w
             &=-H_1 v+2\Gamma(\log w,v).
 \end{aligned}
$$
代入 $l_{q,t},r_{q,t}$ 后得
$$
       \dot l_q=\lambda(V_q-H_1)l_q,\qquad
                 -\dot r_q=\lambda(V_q-H_1)r_q .
$$
起始值分别为 $w_a^{1-\sqrt q},w_b^{1-\sqrt q}$。用一次空间中的 Duhamel 式，结合逐段 (2) 可将解识别为相应路径权。具体地，把时间划成使 $\lambda |V|$ 两向条件积分界小于 $1/4$ 的有限段，再将 $|q-1|$ 取得足够小，使 $\lambda |q-1|\,|C|$ 在整段的两向界小于 $1/4$。在每一段上，积分方程的势项在一致有界的路径权空间中为严格压缩，逐次迭代就是条件期望的时间有序级数。由时间反射，左权可用向后条件，右权用向前条件。将各段拼接给指定时刻的条件公式。两端乘积 $l_q r_q=w^2$ 即证 (1) 及边际不变。

(1) 是同一条切线上的条件重加权。补偿势含有整个真面状态的平方场，尚未证明它可以换成局部线性磁势。其对单轴二阶变分的用途见[精确等号](equality.md)。

[plane]: ../../20261211-tangent-uniqueness/fk/single.md
[magnetic]: ../../20261211-ising-kac-fold/modular/energy.md
[chain]: ../../20261211-ising-c4-05/energy/chain.md
