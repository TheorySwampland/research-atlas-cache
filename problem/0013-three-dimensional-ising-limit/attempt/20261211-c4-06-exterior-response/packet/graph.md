# 任意两速的质量图交换和能量位置

Lacia，ising-06。采用[可比情形的图论证](band.md#图范数)、[逐切线位置尾 (1)](../limit/rate.md)、02 [逐切线换轴式 (2)](../../20261211-ising-c4-02-entropy/balance/vector.md)及其候选输入。以下在任意单条实际切线上成立。与同组[原子质量的普通范数交换 (1)](../packetcheck/unit.md)共用全轴 Taylor 方法，补上质量图并直接计算接触项。**两种符号都不用同号复零点**。未用伸缩不变概率。

## 结论

用[两个大动量稿](band.md)的 $G,\nu,Z_r,\mathscr R(v),j,M$ 及 $A=2j/M$。任取 $g\in C_c^\infty(\mathbb R^\times)$，允许复值。记
$$
       W_{p,r}(g)=r^2G(e^{ipx}g)Z_r,\quad
       V_{p,r}(g)=\frac{M}{pr} W_{p,r}(g),\quad
       \|u\|_{p,r}^2=\|u\|^2+\left\|\frac{M}{pr}u\right\|^2.
$$
$m=\min(|p|,|r|)\ge2,\ d=\max(|p|,|r|),\ v=p+r$。有
$$
 \boxed{\begin{aligned}
        \|W_{p,r}(g)\|_{p,r}&\le C_g,\\
        \left\|W_{p,r}(g)-
              \left(\frac{v-iM}{v+iM}\right)^j W_{-r,-p}(g)
                                    \right\|_{p,r}
                 &\le C_g\frac{\log(2+m)}m .
 \end{aligned}}                                                     \tag{1}
$$
对固定 Schwartz 函数 $f$ 有
$$
 \boxed{\quad
        \|V_{p,r}(fg)- f(A)V_{p,r}(g)\|
                  \le C_{g,f}\frac{\log(2+m)}m .
       \quad}                                                       \tag{2}
$$
常数对切线和两动量的比值一致。式 (2) 在谱窗随质量和自旋任意变化时仍可乘模至多一的联合谱乘子。它直接作用在 $M/(pr)$ 加权向量上，包括 $M\gg|pr|$ 的部分。对固定 $g$ 取 $f=1$ 于其支撑并在给定开邻域外为零，即得开邻域以外的能量上盖。式 (1) 的完整相位在 $d$ 远大于 $m^2$ 时一般不可换成 $(-1)^j e^{ivA}$。

## 慢参数导数与全轴积分

第一行上盖直接由[图范数段](band.md#图范数)的固定大窗及实虚拆分，$\langle Z_r,\mu(K) Z_r\rangle=O_K(|r|^{-2})$ 对每个离零紧段成立。对固定整数 $n\ge0$，
$$
     \|\partial_r^n W_{p,r}(g)\|_{p,r}
          \le C_{g,n}\left(\frac{\log(2+|r|)}{|r|}\right)^n .         \tag{3}
$$
导数只作用于 $W$，不作用于图权。事实上令 $|z-r|\le c|r|$，在同一半平面作解析延拓，$\Re z^2\gtrsim r^2$。紧窗 $h=e^{ipx}g$ 有 $|G(h)|\le C_g\Lambda^2$，其实虚两份的 $\Gamma$ 均不超过 $C_g(1+p^2)\Lambda^2$，因为导数也支在固定离零紧段。用[复参数的调和源估计](band.md#图范数)得
$$
    \|z^2G(h)Z_z\|\le C_g\sqrt{|r|},\qquad
    \|M z^2G(h)Z_z\|\le C_g(1+|p|)|r|^{3/2}.
$$
因此整盘的 $\|\cdot\|_{p,r}$ 只付 $C_g\sqrt{|r|}$。实直径的同一图权与变动图权等价。按[两常数与 Cauchy](exchange.md#保留完整相位)即得 (3)，无 $p$ 的正幂或对数。

写 $g(x)=\int\varphi(h)e^{ihx}dh$，按[普通交换](../packetcheck/unit.md#任意速的交换)令
$$
  S(q,t)=t^2\nu(q) Z_t=t^2N_q-\nu(q)D(t),\qquad
  N_q=\nu(q)Z,\quad D(t)=t^2 v_t,\qquad
  I=-\int_{\mathbb R}\varphi(h)S(p+h,r-h)\,dh .
$$
对任意 $q$，$t\ne0$，有
$$
 \begin{aligned}
    \|\nu(q) D^{(n)}(t)\|&\le C_n |t|^{5/2-n},\\
    \|M\nu(q) D^{(n)}(t)\|&\le C_n(|q|+|t|)|t|^{5/2-n}.
 \end{aligned}                                                      \tag{4}
$$
第一行用 $\|v_t\|\le C\sqrt{|t|}$ 及小复盘上的同一界。第二行对 $v_t=J_t[t^2/(M^2+t^2)]-t J_w[M/(M^2+t^2)]$ 分两项处理。第一项的质量图半范数为 $O(|t|^{3/2})$，这是剪切质量测度线性上盖的二幂求和。在质量图通过 $\nu(q)$ 费用至多 $C|q|$ 乘原普通范数加原质量图半范数。对第二项记 $u_z=J_w[M/(M^2+z^2)]$，取 $|z-t|<c|t|$。有 $\|u_z\|\le C|t|^{-1/2}$ 及
$$
              \|M\nu(q)u_z\|\le C |q|\,|t|^{-1/2}.
$$
具体地，用 [02 短长度截断](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)将分子换为 $M H_0(\epsilon M)$。$(M^2+z^2)u_{z,\epsilon}$ 支在 $\Lambda\le C\epsilon$，范数为 $O(\epsilon^{-3/2})$。对 $\nu(q)$ 的实虚两部用质量型，平方乘子的短源代价至多 $C q^4\epsilon^{5/2}|t|^{-1/2}$，余项由 $\Gamma\le Cq^2$ 及 $\Re z^2>0$ 支付。去掉截断即得估计。局部有界与底空间全纯给图全纯，Cauchy 便给 (4)。

固定 $q=p+h$，第二参数在 $r$ 点展开至四阶。含 $N_q$ 的项完全没有余项，这是任意速度下避免 $|p|^{1/2}$ 损失的关键。在 $|h|\le|r|/2$，(4) 给图余项
$$
      C|h|^5 |r|^{-5/2}
             \left(1+\frac{|p|+|h|+|r|}{|pr|}\right).
$$
其余部分用 (4) 的零阶及 $t=r$ 的四阶以内各项分别估计，$|r-h|^{5/2}$ 在穿零时有界，$|p+h|/|pr|\le(1+|h|)/|r|$。由 $\varphi$ 迅降得
$$
       I=\sum_{n=0}^{4}\frac{(-1)^n}{i^n n!}\,
                     \partial_r^n W_{p,r}(g^{(n)})
                                   +O_{p,r;g}(|r|^{-5/2})
        = W_{p,r}(g)+ O_{p,r;g}\left(\frac{\log(2+|r|)}{|r|}\right).
                                                                    \tag{5}
$$
这里 $O_{p,r;g}$ 表 $\|\cdot\|_{p,r}$ 中的误差，常数只依赖测试。每个固定 $p,r$ 上 $N_q$ 项可按[调和能量 (2)](../../20261211-ising-c4-02-entropy/harmonic.md)的单切线版本作图积分，$\Re\langle Z,\nu(q)Z\rangle\le C|q|$ 由长度尾和 $|\nu(q)|\le \min(2,q^2\Lambda^2/2)$ 得出。

## 两个接触极点

按 02 [逐切线换轴 (2)](../../20261211-ising-c4-02-entropy/balance/vector.md)，$q=p+h,\ t=r-h=v-q,\ z=iM$。乘回 $q^2 t^2$ 后，正行接触项作为 $q$ 的有理函数等于
$$
 \begin{split}
      \frac{q^2(v-q)^2 v z}{(v+z)^2(q-z)(v-q+z)}
          =P_{v,z}(q)+ z^3\left[
            \left(\frac{v-z}{v+z}\right)^2\frac1{q-z}
                                           -\frac1{q-v-z}\right] .
 \end{split}                                                       \tag{6}
$$
$P_{v,z}$ 是次数至多二的多项式。只须核对两个留数，在 $v=0$ 时两项相消。负行将 $z$ 换成 $-z$。先在正质量紧带计算，多项式严格消失，因为 $\varphi$ 的所有矩均为零。任一实 $u$，
$$
       \int_{\mathbb R}\frac{\varphi(h)}{h+u-iM}\,dh
                        = i\int_0^\infty e^{-Mt-iut}g(-t)\,dt .
$$
横窗支撑离零，故两极点在 $u=p,-r$ 的读数均由 $C_{g,N}m^{-N}e^{-c_g M}$ 控制，负行相同。$M^3$ 因子及质量图权由指数和剪切测度线性上盖支付。于是完整接触向量为任意 $m$ 逆幂，与 $v$ 大小无关。把 (5) 同时用于两侧，交换后用 $h\mapsto-h$ 和横反射，得 (1)。这一步无需先删去任何静止自旋。

## 能量所在的角位置

记 $R(v)=((v-iM)/(v+iM))^j$。对 $|h|\le m/2$ 将 (1) 先用于 $p+h,r$，再用于 $p,r$。在换轴的一侧只移动第二个参数，由 (3) 得
$$
 \big\|V_{p+h,r}(g)-R(v+h)R(v)^*V_{p,r}(g)\big\|
        \le C_g (1+|h|)\frac{\log(2+m)}m .                          \tag{7}
$$
分母 $(p+h)r$ 改成 $pr$ 也只花 $C_g |h|/m$。用 $f(x)=\int \psi(h)e^{ihx}dh$，在 (7) 中乘 $\psi(h)(1+h/p)$ 积分。左边第一向量恢复 $V_{p,r}(fg)$，右边相位项可去掉 $h/p$。尾部对前一向量直接用 $|M W_{p+h,r}|/|pr|$ 的范数上盖 $C_g(1+|h|)$，对后一向量用酉性即可。只需证明
$$
      \left\|\frac{M}{pr}
          \left(\int \psi(h) R(v+h)R(v)^*dh-f(A)\right)\right\|_{\rm op}
                                \le C_f/m .                          \tag{8}
$$
当 $M\le d$，括号一致有界。当 $M>d$，相位为 $A s(h)$，其中
$$
                s(h)=\int_0^h\frac{M^2}{M^2+(v+t)^2}\,dt .
$$
在 $|h|\le M/2$ 上 $s'$ 有绝对正下界，$|s'-1|\le C(d^2+h^2)/M^2$，$|s-h|\le C |h|(d^2+h^2)/M^2$。因此按 $s$ 换元，所得密度与 $\psi(s)$ 的一次范数差为 $O_f(d^2/M^2)$。这是对 $\psi$ 用一次中值估计及迅降，两端余尾按 $M$ 的任意逆幂控制。于是乘 $M/|pr|$ 后至多 $C_f/m$，对任意整数 $j$ 一致。式 (8) 与 (1) 的普通范数上盖给 (2)。

**范围。** 本页不假设两动量可比，$p+r=0$ 亦可使用。对 $V_{p,r}$ 给出的角测量允许单独取任一调制符号。两种符号的质量能量极限是否相等仍须另证。
