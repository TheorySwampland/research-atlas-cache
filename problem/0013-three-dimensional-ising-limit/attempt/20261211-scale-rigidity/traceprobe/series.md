# 未加热磁点的完整角级数

采用[两岸强极限 (1)–(5)](join.md)、02 [相邻角 (1)–(4)][angle]、[切口 (1)–(7)][slit]、t16v [四支反向 (1)–(4)][return]的实际切线、输出空间与全部候选输入。$z=x+iy$ 在上半面。$M$ 是输入质量，$a=\sqrt{2M}$。$\Phi$ 仍为单磁内部常数列，测度 $d\nu=2\pi d\rho_X$。输入放在普通角行 $\ell$，静止自旋零。分开 $\ell\ge0$ 和 $\ell\le0$ 两侧，下面用第一侧，另一侧将 $D_+$ 换成 $D_-$。记
$$
   G=1-|D|^2,\quad U_l=U_l(z),\quad
   J_l=U_l^*U_l,\qquad W_l=D_+U_l-U_{l+1}\quad(l=0,1,\ldots).
$$
$U_l$ 是 02 的逐行等距边值的上半面延拓，限单磁输入，$D_+$ 是对应移行的速度。这里 $W_l$ 专指移行差。

## 精确总量

对任意整数 $N\ge0$，有
$$
 \boxed{\begin{aligned}
  \mathfrak d_N(z)&:=
      \lim_{s\downarrow0}
          \big\|\sqrt{1-J_N}\,e^{-s M}\Phi\big\|^2\\
    &=2y\sum_{l=N}^\infty\int_0^\infty
          \left(\|W_l e^{-t a}\Phi\|^2+
               \|\sqrt G\,U_l e^{-t a}\Phi\|^2\right)dt,\\
  \mathfrak d_0(z)&=\mathfrak d(z)
            =\int_{\mathbb R}P_z(r)\|W_+(r)-W(z)\|^2dr .
 \end{aligned}}                                                      \tag{1}
$$
末行 $W(z)$ 为[裸磁点稿的 Cauchy 积分 (4)](column.md)。两侧角级数从中心起的总量相同，无须假设 $D$ 的联合谱在单位圆上。还有
$$
 \boxed{\qquad
   \mathfrak d_N(z)\le C h\big(|z|^2/(N+1)^2\big)^2,
                         \qquad h(L)=\sqrt{K_X(1/L)/L}.
          \qquad}                                                   \tag{2}
$$
对切线单独取 $N\to\infty$，该量趋零。

先对质量在正紧段的普通单磁输入 $f$。用[相邻角 (1)][angle]的算子式，置 $Z_l=J_{l+1}-J_l$，则
$$
       -\frac{d}{dt}\langle e^{-t a} f,Z_l e^{-t a} f\rangle
           =2y\left(\|W_l e^{-t a} f\|^2+
                         \|\sqrt G\,U_l e^{-t a}f\|^2\right).
$$
积分及角求和后，左边为 $\langle f,(1-J_N)f\rangle$，这里用了[切口稿 (1)][slit]在单磁上的精确高角极限。因而右侧带 $\sqrt{2y}$ 系数的整组向量定义从普通输入空间到二次直和的收缩。取质量截断逼近 $e^{-sM}\Phi$，再令 $s\downarrow0$，由[强极限稿末段](join.md#任意角行的同一热列)，右侧整组在直和强收敛。每个固定 $t>0$ 时 $e^{-t a-sM}\Phi\to e^{-t a}\Phi$ 普通强收敛，故极限如 (1)。最后一行由[强极限 (3)](join.md)和[损失 (5)](deficit.md)。

## 同一枚负支压缩

沿用[切口稿 (3)][slit]的负支 $V_l(r)$。对几乎处处实 $r$，在 $a<|r|$ 的单磁行上存在 $0\le p(r,M)\le1$，与普通角行无关，使
$$
             \|V_l(r)f\|^2=\int_{a<|r|}p(r,M)|f(M)|^2d\nu(M).
                                                                    \tag{3}
$$
这里按该稿把未用的质量段置零。确实[四支稿 (1)][return]给出与 $H_0(r),\mathbf H(r)$ 的交织。故负支的范数平方算子压到单磁角的直和后，与全部质量、动量角乘子对易。除零测的端点外，$E=r^2-M$ 和 $\mathbf p$ 唯一给出这些变量。单磁在每个质量动量上重数一，故该有界压缩是乘子。普通转动保持移动带且与 $S_u$ 对易，因而这一乘子与动量角无关。也可直接用 $(p_1+i p_2)/|\mathbf p|$ 的移行等距验证各行相同。逐 $r$ 说法可先在直积分中与全部 $r$ 乘子联合分解，得到可测代表。没有给出 $p=1$。

令
$$
     Y_N(r)=V_N(r)\left[
         \mathbf1_{a<|r|}\left(\frac{|r|-a}{|r|+a}\right)^{N/2}
                     \Phi\right].
$$
则
$$
  \boxed{\qquad
      \mathfrak d_N(z)\le
            \int P_z(r)\|Y_N(r)\|^2\,dr
       =\int\!\!\int_{a<|r|}P_z(r)\,p(r,M)
                      \left(\frac{|r|-a}{|r|+a}\right)^N d\nu\,dr .
           \qquad}                                                  \tag{4}
$$
取[切口稿](../../20261211-ising-c4-02-entropy/border/slit.md)的正质量测试 $f$ 及两岸 $f_\pm$。记其上边为 $U_N(r) f$，下边为 $k^-_{N,f}(r)$。两者之差记为 $Y_{N,f}$，取下减上。它在 $U_N(r)$ 的像的正交补中。下边是有界下半面全纯函数的边值，由非正频率及一致模上盖。和[损失 (5)](deficit.md)同样，同除 $r-z$，$U_N(r)f-U_N(z) f$ 与 $k^-_{N,f}(r)-U_N(z)f$ 在 Poisson 权下正交。因此
$$
       \|\sqrt{1-J_N}f\|^2
           \le\int P_z(r)\|Y_{N,f}(r)\|^2\,dr .
$$
要送到裸磁点，不能在普通输入中令 $f\to\Phi$。下面说明该不等式的正确极限。

## 去掉切口窗

设 $f_\epsilon(q)=\exp(-\epsilon q^{1/4}-\epsilon q^{-1/4})$，$\epsilon>0$，则两岸模均不超过一，逐质量趋一。$Y_{N,f_\epsilon}\to Y_N$ 在 Poisson 权下强收敛，由 $\|Y_{N,f_\epsilon}\|\le C h(r^2)$ 及 $4\delta_+<1$。故 $\sqrt{1-J_N}f_\epsilon$ 普通强 Cauchy。如 (1) 令 $f=f_\epsilon$，相应角级数也在直和中强收敛。对固定 $t>0$，$e^{-t a} f_\epsilon\to e^{-t a}\Phi$ 在输入空间，所以级数的极限与热列完全相同。由两组平方范数的等式，得到 (4)。对混合列也可作同一比较，因为角级数等距正是依据 $\sqrt{1-J_N}$ 半范数，不要求输入本身有界。

最后，在 $a<|r|$ 上幂因子至多 $e^{-2N a/|r|}$。由 $h$ 的滑动上幂，分开 $a\le |r|/(N+1)$ 及其余二幂段，得
$$
          \|Y_N(r)\|^2\le C h(r^2/(N+1)^2)^2 .
$$
在 $|r|\le2|z|$ 上直接应用，尾部对 $r$ 作二幂和，仍用 $4\delta_+<1$，得到 (2)。这些式子只控制了磁点发出的角级数，不推出 $G$ 在普通移动带上恒零。

[angle]: ../../20261211-ising-c4-02-entropy/border/angle.md
[slit]: ../../20261211-ising-c4-02-entropy/border/slit.md
[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
