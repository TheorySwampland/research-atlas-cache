# 两岸的高次矩与逐个大角的速度误差

Lacia，t16v。沿用[平面输入的零频率 (1)–(5)](arrival-zero.md)、[零点的磁导数 (1)–(6)](arrival-angle.md)、02 [切口 (1)–(7)][slit]、[相邻角 (1)–(4)][angle]和[双参数 (1)–(3)][kernel]及其候选输入。不假设 $G$ 支在移动带内保范数。$m$ 是普通角，$j_{\rm spin}=0$，取从 $m=0$ 沿任一侧的第 $l=|m|$ 行，以 $U_l$ 表这份磁列。$H_0=H_0(0)$，$\mathcal V=\operatorname{Dom}\sqrt{H_0}$。以下 $j$ 只表示非负整数导数阶。

## 输入及结论

磁质量变量为 $M$，$a=\sqrt{2M}$。用切口稿的两端平坦有界解析测试
$$
       f(q)=\exp(-c q^{1/4}-d q^{-1/4}),\qquad c,d>0,
$$
及这类函数乘任意固定复幂 $q^\eta$ 后的有限和。负实轴取上下岸 $f_\pm(M)=f(-M\pm i0)$。$M,a$ 倍仍属此类，所有乘幂后在两条边都属于 $L^2(d\nu)$，$d\nu=2\pi d\rho_X$。切口证明中对任意固定复幂只需将辅助频率的 Schwartz 上盖和参数导数同时增加有限阶，零端和无穷端仍有严格快降。

在上半面 $z\to0$ 的固定非切锥内，$U_l(z)f$ 有任意固定阶 $\mathcal V$ 值渐近展开，记其 $z^j$ 系数为 $F_{l,j} f$。实边使用均方展开同前稿。$F_{l,0}=U_{0,m}$。有
$$
 \boxed{\begin{aligned}
     \|F_{l,j} f\|+\|\sqrt{H_0}F_{l,j} f\|
                         &\le C_{f,j}(1+l)^{-j},\\
     \|\sqrt{1-\tau_0}\,F_{l,j}f\|
       +\|\sqrt{1-|D|^2}\,F_{l,j} f\|
                         &\le C_{f,j}(1+l)^{-j-1},\\
     \|(D_{\rm out}F_{l,j}-F_{l+1,j})f\|
                         &\le C_{f,j}(1+l)^{-j-1}.
 \end{aligned}}                                                      \tag{1}
$$
这里 $D_{\rm out}=D_1+iD_2$ 在 $m=-l$ 的半轴，另一半轴取 $D_1-iD_2$。末行反向亦可用 $D_{\rm in}F_{l+1,j}-F_{l,j}$。特别在 $j=0$，每一角而不只相邻角求和，有速度平方缺口 $O_f((1+l)^{-2})$。

## 只用下半面与上半面的分开

按 02 切口 (3)，有下半面有界全纯 $k^-_{l,f}$，令
$$
  J_l(r)= k^-_{l,f}(r)-U_l(r)f
      =V_l(r)\left[\mathbf1_{a<|r|}
                    \left(\frac{|r|-a}{|r|+a}\right)^{l/2}
                                      f_{\operatorname{sgn}r}\right]
$$
于实轴几乎处处。$V_l$ 是收缩。两边在零附近的 $\mathcal V$ 图有界且差比任意固定正幂小。上半面由前稿的复参数图，实边差用 $G$ 支的 $H_0(r)\le r^2$。说明下半面的图。实轴的 $k^-$ 范数和能量平方根范数分别至多 $C_f$、$C_f(1+|r|)$，后一项由主端[实轴 (1)、(2)][return]的谱交织及共同图比较。除以 $(r-i)^2$ 后为 $\mathcal V$ 二次函数，普通向量的 Fourier 支在非正半轴，故图中也有相同支撑。按 Poisson 在紧实段附近恢复图值全纯，得所述局部上盖。由[零频率稿 (4) 的 Cauchy 展开](arrival-zero.md#两边共同的-taylor-系数)，两边有全部有限阶相同的图值系数。取任一更高阶时就能把前一阶余项按整次幂估计。

在普通向量范数，$j\ge1$ 时有
$$
  \boxed{\qquad F_{l,j} f=
           -\frac{1}{2\pi i}\int_{\mathbb R}
                               J_l(r)\,\frac{dr}{r^{j+1}} .\qquad}    \tag{2}
$$
确实令 $\Delta(z)=z^{-1}(U_l(z)f-F_{l,0}f)$，在实边由均方展开及远端有界性得二次可积。其傅里叶支在非负半轴，因乘回 $r$ 后有此支撑，负半轴上只能是常数而二次可积排除非零常数。负半面同理。故 $\Delta$ 的边值等于 $-J_l(r)/r$ 的非负频率部分；其 Cauchy 延拓确为原商。后一句也可由相同边值的局部全纯唯一性，或先在原式以 $z+i\epsilon$ 作分母再由实边二次收敛取极限。展开延拓的 Cauchy 核就给 (2)，低端以平坦性支配，高端至少有 $r^{-2}$。更一般，令 $P_{j-1}(r)=\sum_{p<j} r^p F_{l,p} f$，有
$$
 \boxed{\begin{aligned}
   \int_{\mathbb R}
      \frac{\|U_l(r)f-P_{j-1}(r)\|^2+
                  \|k^-_{l,f}(r)-P_{j-1}(r)\|^2}{r^{2j}} dr
       &=\int_{\mathbb R}\frac{\|J_l(r)\|^2}{r^{2j}}dr\\
       &\le C_j(1+l)^{1-2j}
                       \sum_{\sigma=\pm1}\|a^{1/2-j}f_\sigma\|^2 .
 \end{aligned}}                                                       \tag{3}
$$
两边所减的同一个多项式由共同 Taylor 系数确定。两商普通二次可积，频率支撑同样由乘回 $r^j$ 确认，故正交。最后一行逐质量用
$$
      \int_a^\infty
        \left(\frac{r-a}{r+a}\right)^l\frac{dr}{r^{2j}}
             \le C_j a^{1-2j}(1+l)^{1-2j}
$$
即可，换元 $u=a/r$ 后用 $((1-u)/(1+u))^l\le e^{-2lu}$。将 (2) 在 $|r|\le1+l$ 和余段分别用 (3) 的 $j+1$ 次和 $j$ 次 Cauchy 上盖，得 (1) 首项的普通范数。更具体，右侧可取
$$
     C_j(1+l)^{-j}\sum_{\sigma=\pm1}
         (\|a^{-j-1/2} f_\sigma\|+\|a^{-j+1/2}f_\sigma\|).
$$

## 两个参数的系数一起用

写 $X_j=F_{l,j}$。令 $w,z$ 独立在上半面，$I_{w,z}(A)=U_l(w)^*A U_l(z)$，$K(w,z)=I_{w,z}(1)$。02 双参数稿 (1) 给
$$
    (z-\bar w)\big[I_{w,z}(H_0)+\bar w z I_{w,z}(1-\tau_0)\big]
                     = z M K(w,z)-\bar w K(w,z)M .
$$
该式先限质量正紧段，按上述复参数图及 $f,Mf$ 的普通范数撤截断。两侧在上述测试之间取系数，令
$$
       Y_{ij}=X_i^* H_0 X_j
                 +\mathbf1_{i j>0} X_{i-1}^*(1-\tau_0)X_{j-1}
$$
按型配对。比较 $\bar w^i z^{j+1}$，得
$$
         Y_{ij}= M X_i^* X_j+
                \mathbf1_{i>0}\big(Y_{i-1,j+1}-X_{i-1}^*X_{j+1}M\big).
$$
由于两个参数的图展开可独立取，不需要穿过 $z=\bar w$ 的边界除法。亦可同时取 $z=i t,\ w=i u t$，在每一总次数上比较 $u>0$ 的多项式。取 $i=j$ 后用递推，
$$
 \boxed{\begin{aligned}
  &\|\sqrt{H_0}X_j f\|^2+\|\sqrt{1-\tau_0}\,X_{j-1} f\|^2\\
   &\qquad =
     \sum_{k=0}^j \langle X_{j-k} M f,X_{j+k} f\rangle
       -\sum_{k=1}^j\langle X_{j-k}f,X_{j+k} M f\rangle
                         \le C_{f,j}(1+l)^{-2j}.
 \end{aligned}}                                                      \tag{4}
$$
$j=0$ 时略去第二项。末个上盖只用 (2)–(3) 所得的普通范数和 $X_0$ 等距，且 $Mf$ 亦是允许的平坦输入。由主端[多项式 (3)][pencil]有 $2(\tau_0-D\cdot\boldsymbol\tau)\le1-|D|^2$、$|\boldsymbol\tau|\le\tau_0$。在 $|D|<1$ 给 $\tau_0\le(1+|D|)/2$，从而 $1-|D|^2\le4(1-\tau_0)$ 处处。故 (4) 也给 (1) 第二行。最后由
$$
      (D_{\rm out} X_j-F_{l+1,j}) f
          =-C_{\rm out}(0) X_{j+1} f-i F_{l+1,j+1} a f
$$
及 $|C(0)|^2\le2H_0$ 得 (1) 末行。此式仅取 $C_{\rm out}(z)U_l(z)=U_{l+1}(z)(z-ia)$ 的一次后继系数。反向的常数项换号，证明相同。

## 高角端的零点延迟

对任何有 (1) 的输入，(3) 的 $j=1$ 项及[主端延迟 (3)][delay]的 Poisson 证明给
$$
     0\le\langle f,T_l f\rangle
                 \le C (1+l)^{-1}
                             \sum_\sigma\|a^{-1/2}f_\sigma\|^2 .
$$
对任意离零光滑紧支径向 $f$，仍有
$$
                      \lim_{l\to\infty}\langle f,T_l f\rangle=0 .    \tag{5}
$$
说明如何跨测试类。取实数 $\gamma>0$，先用 $f(a)$ 的对数坐标版本，记
$h_0(M)=\exp(-M^{1/4}-M^{-1/4})$。$f/h_0$ 在 $\log M$ 中光滑紧支。用 Fourier 逆积分将 $f$ 表成 $h_0(M)M^{i\xi}$ 的叠加。这些输入逐个两岸平坦，但不以 $e^{\pi|\xi|}$ 的增长对全部 $\xi$ 积分。

所需的是 $T_0$ 的型逼近。取
$$
                h_*(M)=\exp(-(M^{1/4}+M^{-1/4})/2)
$$
作零行母窗。对 $c\in\mathbb R^2$，按[零频率稿 (5)](arrival-zero.md#闭包角行和联合谱)，$U(iy)e^{ic\cdot Q}h_*$ 的一次差商至多 $C(1+|c|)$ 于 $0<y\le1$。具体当 $|c|y\le1$ 时，把 $e^{ic\cdot Q}$ 换成 $e^{ic\cdot A(iy)}$ 的费用至多 $e |c|y$，用交织后将 $e^{ic\cdot C(iy)}$ 换成 $e^{ic\cdot C(0)}$ 的费用也至多 $e |c|y$。母窗的强差商由本页 (2) 有界。所有差商各自都有强极限，输入侧指数在零处的导数用 $U(iy)\to U_0$ 在全部磁列上强收敛。$|c|y>1$ 时直接用平凡上盖。故对任意平面 Schwartz 的 $g$，可在平面 Fourier 积分里对 $U(iy)g(Q)h_*$ 取一次强导数，费用至多
$$
                  C\int(1+|c|)|\widehat g(c)|dc .
$$

对 $f/h_0$ 的对数 Fourier 逆积分截到 $|\xi|\le B$ 给 $f_B$，得到
$g_B(q)=(f_B-f)/h_*$ 在平面 Schwartz 空间趋零，因为 $h_0/h_*$ 在 $\log M$ 的两端均快于通常指数，且 $a^2=2M$。故 $f_B-f$ 在零行 $T_0$ 的型范数趋零。对固定 $B$，$f_B$ 的解析代表为两端平坦窗的紧参数叠加，(3) 按该参数段的一致上盖仍成立。$T_l$ 在两类输入有限和上的单调性由 02 [相邻角 (1)][angle]的 $y\downarrow0$ 同一证明。先对固定 $B$ 用 (3)，再以 $T_0$ 统一控制误差并送 $B\to\infty$，即证 (5)。因此[零点角求和 (5)](arrival-angle.md#在相邻角求和)的极限余项在磁列确为零。

**范围。** (1) 对每个固定的两端平坦解析测试，(5) 对全部离零紧支光滑磁窗。未使用两端估计的一致 $j$ 指数控制。尚缺排除有限角行上的速度损失或把大角误差代入实际原场等号。

[return]: ../arrival/return.md
[pencil]: ../arrival/pencil.md
[slit]: ../../../20261211-ising-c4-02-entropy/border/slit.md
[angle]: ../../../20261211-ising-c4-02-entropy/border/angle.md
[kernel]: ../../../20261211-ising-c4-02-entropy/border/kernel.md
[delay]: ../arrival/delay.md
