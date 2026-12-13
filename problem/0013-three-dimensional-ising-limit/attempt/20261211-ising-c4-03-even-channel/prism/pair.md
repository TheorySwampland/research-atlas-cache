# 以真实的一次取样界改善带号远尾

ising-max-03，Lacia。沿用[切口 (1)–(6)](cut.md)（`554b9b38`）及各自的候选上游。另用 t16w [远位置 (1)–(2)][far]、[远环 (3)][ring]（所读 Git blob `441b50850c4e`、`c99e04e83b45`），本端[磁预解局部逼近 (4)](../cone/threshold.md)（`75a26de3ae5f`）及其输入。不用整面平方平均，也不用单个预解在远环上的普通范数小量。

## 结论

记 $U_u=J_X[(m^2+u)^{-1}]$，$u$ 为正预解参数。$Z$ 在本页为低质量**奇磁**首项在有限长度上的相容代表，$m_{X,u}(dx)=\langle Z,\mu(dx)U_u\rangle$。取局部逼近允许的任一余幂 $\eta>0$，$\delta_+=\beta-1/2$，记
$$
                 p_*=\frac52+\frac{\eta}{2(3/2+\delta_++\eta)} .
$$
任意 $0<p<p_*$，有一个 $\theta_p>0$，对每个固定非负整数 $i,j$，
$$
 \boxed{\qquad
       |\partial_x^i\partial_u^j m_{X,u}(x)|
                       \le C |x|^{-1-p-i},\qquad
            |x|\ge1,\quad |\arg x|\le\theta_p .
         \qquad}                                                   \tag{1}
$$
$u$ 在任意正紧段，常数及角度对实际切线一致。角度可依固定参数段，下面也可先取稍大的 $p$ 再用 Cauchy。特别实轴有严格超过 $7/2$ 的密度尾幂。这里不宣称 (1) 具有[切口 (3)](cut.md)的任意内扇区范围。

## 用两个真空预解

给定实光滑紧支离零的 $g$，记 $P_R=\mu(g(x/R))$。取非负固定较宽平台 $G$，在支撑上为一。对 $R\ge2$ 和 $0<s\le1,\ sR\ge1$，令
$$
                 V_s=\frac{U_{s^2}}{N_s},\qquad
                 N_s=\int\frac{d\rho_X(m)}{m^2+s^2}
                                     \asymp h_X(s)^2/s^2 .
$$
两份真空预解的远环正读数给
$$
 \begin{aligned}
      \|\mu(G(x/R))^{1/2} U_u\| &\le C R^{-3/2},\\
      \|\mu(G(x/R))^{1/2} V_s\|
            &\le C (sR)^{-3/2}/h_X(s).
 \end{aligned}
$$
后式只按 $s$ 换质量单位，未在变化的参数窗中索取固定常数。由概率乘子的正性和 $h_X(s)\gtrsim s^{\delta_+}$，
$$
             |\langle V_s,P_R U_u\rangle|
                  \le C\|g\|_\infty R^{-3}s^{-3/2-\delta_+}.         \tag{2}
$$
对局部逼近的余项，长度上限 $K$ 给
$$
          \|\mathbf1_{\Lambda\le K}(V_s-Z)\|
                       \le C K^{\delta_++\eta}s^\eta,\quad K\ge1 .
$$
由远环稿 (3)，$\|P_R U_u\|\le C_g R^{-5/2}$。取 $K=C_0\log R$，在其外用预解余弦时间的指数尾，以及上面差的多项式长度增长，对二幂片求和。故
$$
             |\langle V_s-Z,P_R U_u\rangle|
                 \le C_g R^{-5/2}(\log R)^{\delta_++\eta}s^\eta
                         + O_g(R^{-10}) .                           \tag{3}
$$
用于 (2) 的是正读数开平方，用于 (3) 的是整份乘子像的普通范数，两者幂不同。令 $s=R^{-1/(3+2\delta_++2\eta)}$ 得
$$
       |m_{X,u}(g(x/R))|
            \le C_g R^{-p_*}(1+\log R)^{\delta_++\eta} .           \tag{4}
$$
在一枚固定支撑上只需 $g$ 的有限阶半范数。远环稿 (3) 已有这个代价，或用该族线性泛函逐测试的共同界与一致有界原理。

## 取回密度

[切口 (3)](cut.md)在 $x/R$ 的正紧带给出 $R\,m_{X,u}(R v)$ 关于 $v$ 的任意阶导数共同粗上盖，幂次与阶数无关。将 (4) 用于宽 $R^{-\epsilon}$ 的平滑高阶近似单位，乘其固定有限阶半范数只损失 $C\epsilon$ 的幂，消矩数可后取到使粗界误差为 $O(R^{-10})$。由实轴上稍大于 $p$ 的幂与切口稿在扇区内的上盖，取 $\log(x/R)$ 的固定半圆用两常数定理，给出一枚小公共扇区上仍严格优于 $p$ 的幂。同理在 $u$ 的实正紧段周围，以切口稿末节的粗复上盖再换小邻域。两次均只需把工作段取得稍宽，圆弧的调和测度可取任意小。Cauchy 即得 (1)。

对 $0<p-2<1$ 的情形，另有实横频零端
$$
    \mathcal N_X(k)[R_u]
         =1/u-\tfrac12 k^2 c_X(\Lambda^2U_u)+O(|k|^p),
                         \qquad k\to0 .                            \tag{5}
$$
实际 (1) 在实轴取稍大的幂给 $p$ 阶绝对矩，加上零附近总变差上盖，直接用余弦余项即可。这里的二次项可由预解长度二次矩在余弦时间分片内取出。没有断言三阶绝对矩。

[far]: ../../20261211-conformal-locality/escape/far/analytic.md
[ring]: ../../20261211-conformal-locality/beam/shear.md

