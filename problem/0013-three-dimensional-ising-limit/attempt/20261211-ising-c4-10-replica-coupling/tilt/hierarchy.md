# 任意强度的消去余项也有多项式速度上盖

ising-c4-10 内部 tilt。采用[零场高阶系数 (5)](degree.md#远端与一次导数)及 t13s [固定阶数 (3)–(4)、(7)–(9)](../../20261211-tangent-uniqueness/field/wedge/hierarchy.md)的候选输入，另用[混合支撑 (2)](tail.md#尾与势)。这一页不假设切线已有尺度律。记号沿用上述两份阶数稿。对任一实际切线任一正单位的非负光滑紧支面窗 $f$，写
$$
   q_f(t)=Q(\sqrt t f)/\sqrt t=\int\frac{d\rho_f(x)}{1+t x},
   \qquad |\rho_f|=|f|=\int f,\qquad a_j(f)=\int x^j d\rho_f(x).
$$
采用正整数 $n$，令
$$
 \begin{aligned}
       T_n(f)&=\int\left[1-\left(\frac{x}{1+x}\right)^n\right] d\rho_f(x),\\
        H_{2n+1}(f)&=T_n(f)-DT_n(f)[f]
                       =2n\int\frac{x^n}{(1+x)^{n+1}}d\rho_f(x).
 \end{aligned}
$$
则对从恒等开始的光滑流、初速度 $v$ 和面源的质量推前 $f_s$，
$$
 \boxed{\qquad
        |\mathscr D T_n(f_s)|
             \le C n^{26}\log^5(2+n)\operatorname{Lip}(v)\, H_{2n+1}(f).
      \qquad}                                                       \tag{1}
$$
常数不依赖源的形状、剂量、支撑或阶数。这里的增长幂很粗。仍不足以直接送 $n\to\infty$ 得到逐分位的统一速度上盖。

## 强弱分区的尺度

写 $h=f/\sqrt n$，$\widetilde T_n(h)=T_n(f)/\sqrt n$，$\widetilde H_n(h)=H_{2n+1}(f)/\sqrt n$，$s_h=DQ(h)$ 按位置密度理解。置 $\delta=1/(8e)$。按固定阶数稿的连续性论证，可分为两份光滑非负窗 $h=A+B$，在 $A$ 上 $s_h\ge\delta$，在 $B$ 上 $s_h\le 2\delta$。有
$$
      Q(B)\le C\widetilde H_n(h),\qquad
      \sup_{t\ge0}\sup\operatorname{supp}\rho_{((1+t)\cdot)_\# A}
                      \le C.                                        \tag{2}
$$
第二式在 $A=0$ 时无需使用。由 t13s [强源增添稿](../../20261211-tangent-uniqueness/field/wedge/exposure.md#用一份磁荷分配积分)的 $V_A$ 上盖，任意 $A$ 的子源的三次能量都不超过其质量乘 $C_\delta$，其中 $V_A(x)$ 是[阶数稿](degree.md)定义 $E_3$ 的内层积分。放大所有距离后，按滑动幂该上盖仍只损失固定倍数，故混合支撑上盖给第二式。

证第一式。由 $(1+1/(nx))^n\ge1+1/x$ 有 $\widetilde T_n(g)\ge Q(g)$。由[射线变分 (2)](ray.md#对实窗的变分)，对于 $w\ge0$，
$$
   D\widetilde T_n(h)[w]
      =\int e^{-n u}\sum_{j=0}^{n-1}\frac{(n u)^j}{j!}\,d\Gamma_h[w](u)
      \le e DQ(h)[w].
$$
事实上对 $n\ge2$，将和中每项乘以 $(1-1/n)^{j-(n-1)}\ge1$ 再扩到无穷，得到 $e\exp(-u)$ 上盖，$n=1$ 直接成立。由逐坐标 GHS，对任意 $0\le g\le h$，
$$
              \widetilde H_n(h)\ge
                  \widetilde T_n(g)-D\widetilde T_n(h)[g].
$$
按[实源容量](envelope.md)取 $0\le\nu\le B$ 使 $|\nu|\ge c Q(B)$，$E_3(\nu)\le |\nu|$。置 $g=\epsilon\nu$，则 $D\widetilde T_n(h)[g]\le |g|/4$，而 $\widetilde T_n(g)\ge Q(g)\ge(\epsilon-C\epsilon^3)|\nu|$。固定小 $\epsilon$ 得 (2)。同一 GHS 也给 $H_{2n+1}$ 逐坐标非减，因为 $DH_{2n+1}(f)[w]=-D^2 T_n(f)[w,f]\ge0$。

## 强部的代价

只需考虑真实伸缩 $v(x)=x$，因 t13s 固定阶数稿 (7) 的三标非负性使任意 $v$ 下的绝对值由该伸缩导数乘 $\operatorname{Lip}(v)$ 上盖。写 $\mathscr D q_{h_s}(t)=t R_h(t)$，$\lambda_j F=(-1)^j F^{(j)}(1)/j!$，则
$$
    \mathscr D T_n(f_s)= n^{3/2}\lambda_{n-1}\big[t\mapsto R_h(nt)\big].
$$
在 $h$ 和 $A$ 两份源上用固定阶数稿 (9) 及其[增添强源输入](../../20261211-tangent-uniqueness/field/wedge/exposure.md#强度平方下的完全单调余项)，有
$$
          R_h(t)-R_A(t)=U(t)-t W(t),\quad
                     U(1)+W(1)\le C Q(B),
$$
$U,W$ 完全单调，常数可依赖固定的 $\delta$。这里 (9) 中的参数可取一，直接用该稿所引的端点、第三标和强源增添上盖。若 $F$ 完全单调且 $0\le j<n$，按上节的指数和界，$\lambda_j[t\mapsto F(nt)]\le e F(1)$。又 $\lambda_j(tF)=\lambda_j F-\lambda_{j-1}F$，$\lambda_{-1}=0$。故
$$
      |\mathscr D T_n(f_s)-\mathscr D T_n(\sqrt n A_s)|
           \le C n^{5/2}Q(B)\le C' n^2 H_{2n+1}(f).                 \tag{3}
$$
此步保留固定阶数稿末节的 Poisson 单项界还可减少代价。

## 弱部的正多项式逼近

令 $a=\sqrt n A$，$a(t)=((1+t)\cdot)_\#a$，$H=H_{2n+1}(a)$。以下 $0\le t\le1/4$。由 (2) 可取 $L=C n\ge n$ 使 $\rho_{a(t)}$ 支在 $[0,L]$。按伸缩导数非负，
$$
         J(t)=|a|-T_n(a(t))
             \le J(0)\le\frac{1+L}{2n} H\le C H .
$$
在 $[0,L]$ 使用正项展开
$$
    \left(\frac{x}{1+x}\right)^n
       =\sum_{k\ge0}P_k(x),\qquad
    P_k(x)=\frac{x^n}{(1+L)^n}
                \binom{n+k-1}{k}\left(\frac{L-x}{1+L}\right)^k .
$$
令 $M_0=\lceil C_0 n^2\rceil$，把 $0\le k<M_0$ 作为第一段，其余按 $M\le k<2M$、$M=2^j M_0,\ j\ge0$ 分段。第一段或后续任一段的多项式和记为 $P$，相应记 $m=M_0$ 或 $m=M$。令
$$
                     J_P(t)=\int P(x)\,d\rho_{a(t)}(x).
$$
若 $\omega=1$ 用于第一段，$\omega=\exp(-c M/n)$ 用于后续段，则
$$
  0\le J_P(t)\le C\omega H,\qquad
   \sum_{j=n}^{n+2m}|[x^j]P|\,a_j(a)\le C^{n+2m}H .                \tag{4}
$$
第一式只需估计后续段的余尾。对 $x>0$，将 $P_k(x)$ 除以左侧被展开的函数，得到负二项分布，生成函数为 $[(1-y)/(1-y z)]^n$，$y=(L-x)/(1+L)$。取 $z=1+1/(2L)$，有 $y(z-1)\le(1-y)/2$，故 $k\ge M$ 的质量至多 $2^n z^{-M}\le e^{-c M/n}$，取 $C_0$ 足够大。$x=0$ 时多项式全为零。第二式把二项展开取绝对值，相当于用 $L+x$ 代替 $L-x$。因 $x\le L$，每个 $k$ 的代价至多
$$
            \binom{n+k-1}{k}2^k(1+L)^{-n}a_n(a)
                   \le C^{n+k}H .
$$
最后不等式仍用支撑上盖和 $H$ 的积分式。于是 (4) 成立。

## 对每段使用实轴插值

由[零场稿 (5)](degree.md#远端与一次导数)、三点树下盖 $E_{2j+1}(a)\le C^j (2j+1)j! a_j(a)$ 及 (4) 第二式，每一段有
$$
      |J_P^{(l)}(t)|
           \le (C m)^{C m}(C m^8)^l(l!)^4 H
              \qquad(l\ge0,\ 0\le t\le1/4).
$$
取 $l=\lceil C_1 m\log(2+m)\rceil$，$r=c_2 m^{-8}l^{-3}$。从任一 $t\in[0,1/8]$ 向右作 $l-1$ 阶 Taylor 展开。取足够小的 $c_2$、足够大的 $C_1$ 后，半径 $r$ 内的余项至多 $e^{-C_3 m}H\le\omega H$。由 (4) 第一式和端点 Markov 多项式导数不等式，
$$
         |J_P'(t)|\le C\omega H\, l^2/r
                   \le C'\omega H\, m^{13}\log^5(2+m).
$$
对后续所有二幂段求和连同第一段，导数级数在 $[0,1/8]$ 一致收敛，总和上盖为 $C H M_0^{13}\log^5(2+M_0)$。正项展开的函数和就是 $J(t)$，故 $|J'(0)|$ 满足同一上盖。用 $H\le H_{2n+1}(f)$，再加 (3)，得到 (1)。

这个论证在强部按 $h=f/\sqrt n$ 分区，在弱部对各段的值作正项比较。若只把实轴上交替的零场系数逐项取绝对值，或先对所有多项式系数求导再求和，都没有这里的多项式总上盖。
