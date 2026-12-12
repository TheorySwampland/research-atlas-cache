# 改变场单位时的双路径角度公式

取有限零场铁磁图上一站磁化 $Q=m_o$ 或其非负组合。写
$$
   H(z)=Q(z)-DQ(z)[z],\qquad
   z=e^{\mathrm i\theta}f_++e^{-\mathrm i\theta}f_-,
   \qquad f=f_++f_-,\quad f_\pm\ge0 .
$$
用 01 端[双端路径恒等式 (1)–(3)](../../../20261211-c4-01-dilation-order/phase/path.md)和实场 GHS。以下为有限图候选推导。

[后续双曲线证明 (1)–(2)](monotone.md)已达到临界角并保留五阶余量。本页保留另一种精确表示和只用一次范数比较的限制。

## 结论

令 $a=\sin^2\theta$，$c=\cos\theta$。有
$$
 \boxed{\quad
       \Re H(z)\ge c\frac{(1-2a)^2}{(1-a)^2}(1-6a+a^2)H(f)
       \qquad \left(0\le\sin\theta\le\sqrt2-1,\quad
                      0\le\theta<\pi/2\right).
       \quad}                                                       \tag{1}
$$
故在这一角域，
$$
             \Re Q(z)\ge
             \Re\frac{Q(t z)}{t}\qquad(t\ge1).
$$
只须沿实 $t$ 积分，导数是 $-\Re H(tz)/t^2$。以下 (5) 是整个 $0\le\theta<\pi/2$ 的精确式。(1) 尚未到达 $\theta=\pi/6$。

## 由路径构造两枚对合

取 $Q=m_o$。先令两种标签分别占用不同站，$f_i>0$。记 $J$ 为乘标签符号 $\pm1$ 的算子，与图上键无关。为避免记号混淆，以下不显式写出各条耦合。对复场 $w$ 记 $Z(w)=E e^{w\cdot\sigma}$，并写 $W=\operatorname{diag}(w_i/f_i)$。

对每个终点 $i$，取上述双端路径从 $o$ 到 $i$ 的未归一测度，乘以 $f_i$，只保留路径和沿路区间变量，记为 $\omega_i$。将有限多个 $L^2(\omega_i)$ 作正交直和 $\mathcal H$，先取实 Hilbert 空间，再复化。定义
$$
          r_i(w)=\frac{E[e^{w\cdot A}\mid\text{路径及沿路变量}]}{Z(w)},
           \qquad r=r(f).
$$
这里 $A$ 为第一份路径表，分母只用原图。取 $Z(w)\ne0$。所有变量在有限立方内，故这些向量存在并在分母非零处全纯。令 $\Theta$ 将全部沿路变量同时翻号，保持路径及终点不变。它保持测度，是正交对合，$r(-w)=\Theta r(w)$。记 $P=(I-\Theta)/2$。$P,\Theta$ 均与所有终点乘子交换。

以下圆括号对实内积作双线性延拓。给定沿路资料后两份路径表独立同律，故双端路径式给
$$
              Q(w)+Q(y)=\big((W+Y)r(w),r(y)\big).                  \tag{2}
$$
令 $y=w$ 得 $Q(w)=(W r(w),r(w))$。改在 $y=-w$ 对 $y$ 沿 $w$ 微分，用 $Q$ 奇性得 $DQ(w)[w]=(W r(w),\Theta r(w))$。于是
$$
                   H(w)=2\big(W P r(w),P r(w)\big),
                     \qquad H(f)=2\|P r\|^2 .                     \tag{3}
$$

令 $u(w)=(I+W)r(w)/2$。有 $u(f)=r$，$u(-f)=0$。由 (2)，
$$
     Q(w)+Q(y)=2(u(w),u(y))-2(u(-w),u(-y)),
     \qquad (u(w)-r,u(y)-r)=(u(-w),u(-y)).
$$
故在全部这些向量的闭线性张成上有正交对合 $C$，满足 $C u(w)=u(-w)-r$，$C r=-r$。确实 Gram 相同给等距性，复参数取共轭即可换成 Hermitian 内积，且与实结构相容。再应用一次得到恒等。在正交补上取恒等。记 $N=(I-C)/2$，于是 $N r=r$。

## 实部的精确式

置
$$
     B=\Theta J,\qquad T=C B,\qquad
     L=(T+T^*)/2,\qquad D=(T-T^*)/2,\qquad R=D^*D=I-L^2.
$$
$B$ 是正交对合，$T$ 正交，$R$ 为正收缩且与 $C$ 交换。下式中的 $D$ 是算子，区别于 $DQ$ 的微分。置 $s=\sin\theta$，$\tau=\tan(\theta/2)$，$Z_0=cI+\mathrm i s J$ 为 $z_i/f_i$ 乘子。因 $u(-z)=-\mathrm i\tau B u(z)$，有
$$
      u(z)=(I+\mathrm i\tau T)^{-1}r ,\qquad
                r(z)=(I-\mathrm i\tau J)u(z).
$$
由 $B T B=T^*$、$B r=-T^*r$ 及 $P J=-P B$，
$$
 \begin{aligned}
 P r(z)&=P\left[(I+\mathrm i\tau T)^{-1}
                    +(I+\mathrm i\tau T^*)^{-1}-I\right]r\\
       &=P(c I+\mathrm i s L)^{-1}r
         =P(c I-\mathrm i s L)x,\qquad x=(I-a R)^{-1}r .
 \end{aligned}                                                       \tag{4}
$$
$x$ 为实向量且 $N x=x$。因此 $Lx=-N B x$，$D x=(I-N)B x$。特别地
$$
         \Re P r(z)=c P x,\qquad
         \Im Z_0 P r(z)=c s P(J-L)x=-c s P D x .
$$
代入 (3)，用恒等式
$c\,\Re(Z_0 v,v)=\|\Re v\|^2-\|\Im Z_0 v\|^2$，得到
$$
 \boxed{\quad
       \frac{\Re H(z)}{2c}=\|P x\|^2-a\|P D x\|^2,\qquad
       \frac{\Re Q(z)}c=(r,x).
       \quad}                                                       \tag{5}
$$
后一式可从 $Q(z)=2(u(z),r)-\|r\|^2$ 计算。将 $2(I+\tau^2 T^2)^{-1}-I$ 按转置对称化，得到
$(1-\tau^4)[(I+\tau^2 T^2)(I+\tau^2 T^{*2})]^{-1}=c(I-aR)^{-1}$。故这里的 $R$ 正好实现了[角度插值 (3)](../sector/curve.md)的谱参数。

## 初值与角度

把 (5) 次式在 $\theta=0$ 求两次导数，得到
$$
   2\|D r\|^2
      = H(f)-D^2Q(f)[Jf,Jf]
      \le H(f)-D^2Q(f)[f,f]
      = 8\|(I-N)P r\|^2.                                          \tag{6}
$$
中间用 GHS 的逐项符号，最后改用 $J=I$，此时 $D r=(I-N)\Theta r=-2(I-N)P r$。两个初值使用同一组 $P,N,r$。

由于 $P,N$ 为正交投影，
$\|(I-N)P N\|\le1/2$，只需将 $P$ 替换为 $(2P-I)/2$ 再用对合的范数。由 $r=x-aRx$，$N R x=R x$ 和 $\|R x\|\le\|D x\|$，
$$
 \begin{aligned}
      (1-a)\|D x\|&\le\|D r\|\le 2\|(I-N)P r\|
                            \le 2\|P x\|+a\|D x\|,\\
      \|P r\|&\le\|P x\|+a\|D x\| .
 \end{aligned}
$$
于是 $a<1/2$ 时 $(1-2a)\|D x\|\le2\|P x\|$，$\|P x\|\ge(1-2a)\|P r\|$。
为进一步提高角度，记 $d=D x$，$u=R x$。暂设 $\|d\|\ne0$，把 $r,x,d,u$ 同除以 $\|d\|$。令 $p=\|P x\|$，$q=\|P d\|$，$\rho=\|u\|^2\le1$。由 $u=N B d$、$B$ 与 $P$ 交换，
$$
 \|(I-P)u\|\le\|(I-P) B d\|+\|(I-N)B d\|
                     =\sqrt{1-q^2}+\sqrt{1-\rho}.
$$
另一方面 $\|D r\|\ge(d,D r)=1-a\rho$。对 (6) 右端配方，得到
$$
 \frac{(1-a\rho)^2}{4}\le \|(I-N)P r\|^2
  =p^2+a^2\|(I-P)u\|^2-\|N P r+a u\|^2 .
$$
故当 $0\le a\le1/5$ 时，
$$
 \begin{aligned}
 p^2
    &\ge\frac{(1-a)^2}4
         +\left(\frac{a(1-a)}2-2a^2\right)(1-\rho)-2a^2(1-q^2)
     \ge\frac{(1-a)^2}4 q^2 .
 \end{aligned}
$$
末步用 $(1-a)^2\ge8a^2$。还原归一化后，
$$
     \|P x\|^2-a\|P D x\|^2
        \ge\frac{1-6a+a^2}{(1-a)^2}\|P x\|^2 .
$$
这也适用于 $D x=0$。在 $a\le3-2\sqrt2$ 时结合上一段的 $\|P x\|$ 下盖及 (5) 得 (1)。单用上一段、舍弃配方中的两项信息，所得较弱的阈值为 $\sin\theta\le(\sqrt3-1)/2$。

## 同站与极限

若同站有两种标签，先把每站拆成两站，原有边接其中一站，每对拆站之间接同一大正键。两份源分别加到对应站，取正键趋于无穷。有限自旋和的归一极限强制两站相等，故恢复原图。零源位置可事先加趋零的同色正源。分母在 (1) 范围由[钟模型式 (4)](README.md)处理，在其余严格小于直角的范围由 Lee–Yang 及非负实部的连通分量处理。上述算子只用于有限图上不同站正源的证明，(1) 可直接取极限。若要在同站情形保留 (5)，也可不拆站而将每个终点的 $\omega_i$ 复制两份，权分别乘 $f_{+,i}/f_i$ 与 $f_{-,i}/f_i$。只须将 $u(w)$ 的 $W$ 允许使用分配给两种终点的不同数，按各自权相加后恢复实际输入 $w_i$。此时 (2) 对每种分配仍成立。

按[远端响应](../../transport/charge.md)和前文同一传递，(1) 也适用于原格和实际切线的磁荷。这里只在这一较小角域证明增大场单位时的保序，未证整个临界角域的保序。

## 只保留一次 GHS 的限制

仅有上述对合结构及 (6) 这一条范数约束，不能推出 $a=1/4$ 时 (5) 第一式非负。给出实四维反例。按 $N$ 与 $I-N$ 分成两个二维空间，取
$$
   S=\operatorname{diag}(11/61,3/5),\qquad
   B_0=\operatorname{diag}(60/61,4/5),\qquad E=S^2,
$$
$$
 U=\begin{pmatrix}B_0&-S\\S&B_0\end{pmatrix},\quad
 C=\operatorname{diag}(-I,I),\quad
 \Theta=U^{\mathsf T}\operatorname{diag}(I,-I)U,\quad
 J=U^{\mathsf T}\operatorname{diag}(A_1,A_2)U,
$$
$$
 A_1=\frac1{17}\begin{pmatrix}-15&8\\8&15\end{pmatrix},\qquad
 A_2=\frac1{13}\begin{pmatrix}-12&-5\\-5&12\end{pmatrix}.
$$
这些都是要求的正交对合，$\Theta J=J\Theta$。记 $T_0=S A_1 B_0+B_0 A_2 S$，则 $B=\Theta J$ 的左下块为 $-T_0$。$R$ 限在 $N$ 空间上是 $R_0=T_0^{\mathsf T}T_0$。取 $x=(e_1,0)$，$r=(I-R/4)x$。于是
$$
 \begin{aligned}
   4\|P x\|^2-\|P D x\|^2
      &=e_1^{\mathsf T}(4E-T_0^{\mathsf T}(I-E)T_0)e_1
                 =-\frac{2778984364188}{3700450888478825}<0,\\
   4\|(I-N)P r\|^2-\|D r\|^2
      &=e_1^{\mathsf T}(I-R_0/4)(4E-4E^2-R_0)(I-R_0/4)e_1
                             \in(0.00491,0.00492).
 \end{aligned}
$$
第二行可直接按所列有理数相乘。此组矩阵没有给出 Ising 图，故不能作为原问题的反例。全体角度问题仍可用不同实源处的 GHS、路径的额外结构或[四份电流计数](../sector/colour.md)继续处理。
