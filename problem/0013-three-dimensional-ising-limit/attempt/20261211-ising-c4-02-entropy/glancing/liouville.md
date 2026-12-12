# 短长度与低质量两端的唯一方向

Lacia，ising-max-02。接 2442d899 [统一首项 (1)](uniform.md)及其候选前提。每次固定任一题定实际磁切线，省去 $X$，全奇正质量内部空间。记
$$
   E_u=\mathbf1_{M\le u},\qquad L_s=\mathbf1_{\Lambda\le s},\qquad
   H=M^2,\quad Q=\Lambda^2,\quad h(u)=\sqrt{K_X(1/u)/u}.
$$
$\Phi=J_X1$ 是磁质量常数点，$z_s=L_s Z$ 是真实长度上磁首项的相容代表。$\Phi,Z$ 都按局部普通向量读，分别在有限质量和有限长度窗取值。以下内积右线性。$0<\eta<\min(\eta_{06},1/4-\delta_+)$，$\eta$ 也是统一稿的余幂。$c(v)=\langle Z,v\rangle$ 起初在有限长度波上定义。

## 一个估计的两种用法

若 $L_s v=v$，对每枚在正轴有界、在无穷端快降的 Borel 函数 $f$，有
$$
   \big\|f(M/u)(v-c(v)\Phi)\big\|
     \le C (su)^\eta \frac{h(u)}{h(1/s)}\|v\|,\qquad su\le1 .          \tag{1}
$$
还有对偶式。若 $E_u v=v$，则
$$
   \big\|f(\Lambda/s)(v-\langle\Phi,v\rangle Z)\big\|
      \le C(su)^\eta\frac{h(u)}{h(1/s)}\|v\|,\qquad su\le1 .           \tag{2}
$$
用统一稿及其伴随，在低带和其外二幂段求和。超过 $su=1$ 后，单用普通项和首项的范数仍满足同一界（增加共同常数）。故两式也对 $su>1$ 成立。这里只要 $|f(x)|\le C_f(1+x)^{-N}$，$N>\delta_++\eta$ 即可。若对输入再乘一枚同样快降的互补变量窗，按同法在输入端求和就有算子范数版本。

常数方向间有不依赖尺度的归一
$$
       c(J_X\chi)=\chi(0),\quad
       c(\cos(tM)v)=c(v)\quad(L_s v=v).
                                                                    \tag{3}
$$
第一式先取偶 Schwartz 函数 $\chi$，Fourier 原像紧支，故为有限长度。两式均由低质量定义，第二式用余弦传播。一般偶 Schwartz 窗可切成一列紧时间窗再求和，因为各片在任意多项式长度图中的范数快降。这里先用紧支光滑分割，质量函数任意阶快降上盖由时间分部，在长度上只需支撑宽度。$c$ 连续作用于 $(1+\Lambda)^{-N}\mathcal K$，$N>\delta_+$，因为 $\|L_s Z\|\lesssim 1/h(1/s)$。

## 低质量端的 Liouville 命题

设 $A$ 是长度各短带上相容的普通向量，满足对有限长度 $v$ 和实 $t$，
$$
    \langle A,\cos(tM)v\rangle=\langle A,v\rangle .
$$
如果
$$
     \liminf_{R\to\infty} R^{-\eta} h(1/R)\|L_R A\|=0 ,
$$
则
$$
                  \boxed{\qquad A\in\mathbb C Z .\qquad}             \tag{4}
$$
确实取 $\chi(0)=1$ 的上述偶窗，余弦时间支撑在 $[-1/2,1/2]$。对 $c(v)=0,\ L_s v=v$，当 $R>2s$ 时
$$
 |\langle A,v\rangle|
       =|\langle L_R A,\chi(RM)v\rangle|
       \le C\,\|L_R A\|(s/R)^\eta h(1/R)\|v\|/h(1/s).
$$
取给定的下极限即为零。所有有限长度波上的核包含及 (3) 给 (4)。如果只知某个固定 $\chi$ 的 $\chi(RM)$ 再生式在上述趋于无穷的列上成立，论证不变。对 t16v [调和初值 (2)][dini]之类的输入另需此处的增长门槛，单由 $(1+\Lambda)^{-1} A$ 有限未给出。

## 零长度点源

设 $B$ 为质量各有限带相容的普通向量，具有某阶多项式增长，且对一枚固定偶 Schwartz 窗 $\chi$，$\chi(0)=1$，以及 $s_i\downarrow0$ 满足
$$
      L_{s_i}\chi(s_i M)B=\chi(s_i M)B ,\qquad
      \liminf_i\frac{s_i^\eta}{h(1/s_i)}\|\chi(s_i M)B\|=0 .
$$
则
$$
                   \boxed{\qquad B\in\mathbb C\Phi .\qquad}         \tag{5}
$$
对任一 $u>0$ 固定，$E_u\chi(s_i M)B$ 强趋向 $E_u B$。沿同一条取下极限的列，统一首项给其到 $\mathbb C E_u\Phi$ 的距离趋零。相容性和 $E_u\Phi\ne0$ 给统一系数。尤其对本端[点源条件](../front/source.md#两个结论)下的 $B$，若 $\|E_u B\|\lesssim u^{\eta'}h(u)$ 于 $u\ge1$，$0\le\eta'<\eta$，则可直接使用 (5)。原像宽度一的偶 Schwartz 窗有该支撑，由点源对偶与余弦传播，增长用二幂求和。此处没有静止角截断。

## 局部结论

取任意 $u>0$，偶 Schwartz 窗 $\psi$，再取 $t\le u$。有
$$
       \|E_t(\psi(u\Lambda)Z-
                    \langle Z,\psi(u\Lambda) Z\rangle\Phi)\|
          \le C(t/u)^\eta h(t)/h(u)^2 .                            \tag{6}
$$
在 $\Lambda\le 1/u$ 与其外二幂段应用 (1)，$\|\mathbf1_{\Lambda\le R}Z\|\lesssim 1/h(1/R)$，系数按常数方向的配对求和。反向也有
$$
       \|L_s(J_X[\psi(m/u)]-
                       \textstyle\int\psi(m/u)d\rho_X(m)\,Z)\|
          \le C(su)^\eta h(u)^2/h(1/s)
                          \quad(su\le1).
                                                                    \tag{7}
$$
由 (2) 的分频求和。特别对 Gaussian 都是跨切线一致的相对幂次误差。没有将两端的首项在 $su=1$ 当成相等。

[dini]: ../../20261211-tangent-uniqueness/harnack/rotation/dini.md
