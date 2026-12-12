# 从单纤维对角确定远横位置测度

Lacia，ising-c4-06。沿用[任意切线的等距极限 (1)–(2)](fiber.md)的条件，另用 [02 单纤维有理和式 (4)](../../20261211-ising-c4-02-entropy/balance/rational.md)以及 [02 的 $u_X=0$](../../20261211-ising-c4-02-entropy/balance/vector.md)。本页推广 [02 概率版配对 (1)](../../20261211-ising-c4-02-entropy/pairing.md)，无须实际剪切质量 $D_X$ 有密度。

同期 [02 单切线稿 (1)–(6)](../../20261211-ising-c4-02-entropy/balance/high.md)也得到下述核与平滑平均下的测度极限。本页用一阶常微分方程作交叉核验，[本端的小窗步骤](fiber.md#消去动量平均)额外得到对 $X$ 一致的逐动量极限。

## 结论

对每枚实际切线 $X$，在 $\mathbb R^\times$ 上有
$$
 \boxed{\quad
    \lim_{v\to+\infty} v^2\langle Z_v,\mu_X(dx)Z_v\rangle
         = T_X(dx)=\frac18\int_0^\infty M^3 e^{-M|x|}\,dD_X(M)\,dx .
 \quad}                                                            \tag{1}
$$
极限为模糊收敛，对每个固定测试关于 $X$ 一致。若 $q,r$ 为非零实数，$k=q-r$，则
$$
 \boxed{\quad
    \langle Z_q,\nu(k) Z_r\rangle
       =\frac14\int_0^\infty
          \frac{k^2 M^2(M^2+qr-k^2)}
               {(M^2+q^2)(M^2+r^2)(M^2+k^2)}
                             \,dD_X(M).
 \quad}                                                            \tag{2}
$$
配对先在正长度紧带读，按二阶矩上盖解除截断。$D_X=D\,dM$ 时，(1) 给 $3D/(4|x|^4)$，(2) 同号时为 $\pi D b(a-b)^2/(4a(a+b))$，异号为零，其中 $a=\max(|q|,|r|), b=\min(|q|,|r|)$。一般单纤维上不预设异号为零。

## 二阶余项窗

令 $\iota$ 为 $\mu_X$ 的等距膨胀，$P$ 为膨胀空间上的位置乘法算子，仅本页使用此 $P$。沿用 [02 高频稿 (1)](../../20261211-ising-c4-02-entropy/high.md)的向量
$$
          A_q=q^2\left((e^{-iqP}-1)\iota Z-e^{-iqP}\iota v_q\right).
$$
第一项括号内的范数平方为 $2\Re\langle Z,\nu(q)Z\rangle\le C|q|$，用 $\min(2,q^2\Lambda^2/2)$ 和 $Z$ 的 $O(R^{-1/2})$ 长度尾逐段求和。故 $\|A_q\|\le C|q|^{5/2}$，且在 $q$ 上连续。若 $g(x)=\int\varphi(s)e^{isx}ds$ 光滑紧支于离零开集，[等距式](fiber.md)给
$$
               \left\|\int\varphi(s) A_s\,ds\right\|^2
                            =\int |g'(x)|^2\,T_X(dx).
$$
左端是 $B_g$ 的膨胀范数，因为 $\int s^2\varphi(s)\,ds=0$。

对 $g_q(x)=e^{iqx}-1-iqx+q^2 x^2/2$，将其乘以 $\chi(x/R)(1-\chi(x/\delta))$，$\chi$ 光滑紧支，在 $[-1,1]$ 上为一。取 $R\to\infty,\ \delta\to0$，右端的导数按 $L^2(T_X)$ 收敛。由[环带上盖 (2)](fiber.md)，小端误差平方 $O_q(\delta)$，大端 $O_q(R^{-1})$。左端向量趋于 $A_q$。指数项用 Fourier 近似单位，大端的 $x^j\chi(x/R)$ 项由 $A_s$ 的上盖给 $O(R^{j-5/2})$，$j=0,1,2$。小端 $g_q(\delta x)\chi(x)$ 的固定阶半范数为 $O_q(\delta^3)$，还原尺度只花 $\delta^{-5/2}$。极化可得 $\langle A_q,A_r\rangle$ 等于右端的对应配对。

定义偶实函数
$$
        L(q)=\int \left(\cos(qx)-1+q^2x^2/2\right)\,T_X(dx).
$$
由环带上盖，$L(q)=O(|q|^3)$，且可连续求两阶导数。乘开导数配对时保留零点处的整体余项，利用 $T_X$ 偶得
$$
 \frac{\langle A_q,A_r\rangle}{qr}
      = L(q-r)-L(q)-L(r)+rL'(q)+qL'(r).                            \tag{3}
$$
另一方面直接展开膨胀配对，
$$
 \frac{\langle A_q,A_r\rangle}{q^2r^2}
      =\langle v_q,v_r\rangle-\langle Z_q,\nu(k)Z_r\rangle
                +h(q)+h(r),\qquad h(q)=\langle Z_q,\nu(q)Z\rangle . \tag{4}
$$
这里 $h$ 是实数，由结合横向反射的楔实结构即得。$\Lambda=0$ 处 $v_q$ 无分量，用 [02 完整稿 (1)](../../20261211-ising-c4-02-entropy/balance/vector.md)与该处 $\mu_X=\delta_0$。其余含 $\nu$ 的配对皆在小长度有二次上盖。

## 积分变换

在 (4)，真实的两个剪切列正交且等距，故
$$
   \langle v_q,v_r\rangle
              =\int\frac{qr(qr+M^2)}{(q^2+M^2)(r^2+M^2)}\,dD_X(M).
$$
由 [02 单纤维和式 (4)](../../20261211-ising-c4-02-entropy/balance/rational.md)第二行，$u_X=0$ 后 $2h(1)=-D_X[(1-M^2)/(2(1+M^2)^2)]$。将 $Y=\sigma_{-\log |q|}X$ 的该式搬回 $X$，由 $h_Y(1)=|q|^{-1}h_X(|q|)$、$D_Y=|q|^{-1}(M\mapsto M/|q|)_*D_X$ 及横反射，得
$$
             h(q)=-\frac14\int
                    \frac{q^2(q^2-M^2)}{(q^2+M^2)^2}\,dD_X(M).
$$
于是取 $q=r$，(3)–(4) 给
$$
     qL'(q)-L(q)=\frac14\int
                          \frac{q^4(q^2+3M^2)}{(q^2+M^2)^2}\,dD_X(M).
$$
齐次方程在正半轴的解只可能为常数乘 $q$，由 $L(q)=O(|q|^3)$ 消去。因此
$$
                     L(q)=\frac14\int
                              \frac{q^4}{q^2+M^2}\,dD_X(M).         \tag{5}
$$
显式积分可在正紧段求导，且同样有零点三次上盖，均用 $D_X([0,L])\le CL$。

对 $M>0$，
$$
        \int_\mathbb R (\cos(qx)-1+q^2x^2/2)
                          \frac{M^3 e^{-M|x|}}8\,dx
                         =\frac{q^4}{4(q^2+M^2)} .
$$
被积余项非负，故可先按 (1) 右端算出 (5)。为了唯一性，关于 $q$ 对 $L$ 取分布四阶导数，恰为 $x^4 T_X$ 的 Fourier 变换。环带上盖保证这是温和测度，先截断再按测试支配即可作分布运算。右侧候选测度也满足环带上盖。故两者在 $\mathbb R^\times$ 相等，证 (1)。

## 核的化简

令 $A(s)=s^2/(s^2+M^2)$，仅作本段积分内的标量记号。将 (5) 代回 (3)–(4)，在积分内乘四后得
$$
 \begin{aligned}
  &\frac{4qr(qr+M^2)}{(q^2+M^2)(r^2+M^2)}
      -3(A(q)+A(r))+\frac qr A(q)+\frac rq A(r)
                                      -\frac{k^2}{qr}A(k)\\
  &\hspace{20mm}
     =\frac{k^2 M^2(M^2+qr-k^2)}
              {(M^2+q^2)(M^2+r^2)(M^2+k^2)} .
 \end{aligned}
$$
例如用 $p=qr,\ (M^2+q^2)(M^2+r^2)=(M^2+p)^2+M^2k^2$ 通分即得 (2)。常密度时也可直接将 $L(q)=\pi D |q|^3/8$ 和 $h(q)=0$ 代入 (3)–(4)，与 [02 概率版](../../20261211-ising-c4-02-entropy/pairing.md)一致。

**范围。** 这里分别对每枚切线取极限，故可应用于 $\sigma$ 有限不变测度中任意有界可积的中心权。没有将正量 $T_X$ 在无限测度上作无权积分。对一枚切线，(1) 的密度决定其全部剪切质量谱，(2) 只给 $k=q-r$ 的特定配对。
